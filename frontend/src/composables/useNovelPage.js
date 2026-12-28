import { computed, ref, watch } from 'vue'
import { useBookmarks } from './useBookmarks'
import { fetchNovelById, fetchNovels } from '../api/novels'
import { fetchChapters } from '../api/chapters'
import { fetchTeams, fetchTeamNovels } from '../api/teams'
import { mapNovel, mapNovelsList, mapChaptersList } from '../api/mapper'
import { useAsyncState } from './useAsyncState'
import { catalogNovels } from '../mocks/catalogData'

const RATING_KEY = 'ranobe-ratings'

const loadRatings = () => {
  if (typeof window === 'undefined') return {}
  try {
    return JSON.parse(window.localStorage.getItem(RATING_KEY) || '{}')
  } catch {
    return {}
  }
}

const saveRatings = (ratings) => {
  if (typeof window === 'undefined') return
  window.localStorage.setItem(RATING_KEY, JSON.stringify(ratings))
}

const userRatings = ref(loadRatings())

const loadNovelTranslators = async (novelId) => {
  try {
    const allTeams = await fetchTeams()
    const teamResults = await Promise.allSettled(
      allTeams.map(async (team) => {
        const novels = await fetchTeamNovels(team.id)
        return { team, novels }
      }),
    )
    return teamResults
      .map((item) => {
        if (item.status !== 'fulfilled') return null
        const { team, novels } = item.value
        const belongs = (novels || []).some((itemNovel) => String(itemNovel.id) === String(novelId))
        if (!belongs) return null
        return {
          id: team.id,
          name: team.name,
          subtitle: 'Перевод на русский',
          chapterRange: '',
        }
      })
      .filter(Boolean)
  } catch {
    return []
  }
}

const normalizeTranslators = (translators = []) =>
  translators.map((item, index) =>
    typeof item === 'string'
      ? {
          id: `team-${index + 1}`,
          name: item,
          subtitle: 'Перевод на русский',
          chapterRange: '',
        }
      : {
          id: item.id || '',
          name: item.name || 'Команда перевода',
          subtitle: item.subtitle || 'Перевод на русский',
          chapterRange: item.chapterRange || '',
        },
  )

export const useNovelPage = (novelIdRef) => {
  const selectedBookmarkId = ref('')
  const isBookmarkManuallyCleared = ref(false)
  const { bookmarks } = useBookmarks()

  const novel = ref(null)
  const chapters = ref([])
  const allNovels = ref([])
  const { loading, error, run } = useAsyncState()

  watch(
    novelIdRef,
    async (id) => {
      novel.value = null
      chapters.value = []
      allNovels.value = []
      if (!id) return
      const result = await run(() =>
        Promise.all([fetchNovelById(id), fetchChapters(), fetchNovels()]),
      )
      if (!result) return
      const [novelData, chaptersData, novelsData] = result
      const mapped = mapNovel(novelData)
      if (!mapped) return
      chapters.value = mapChaptersList(chaptersData).filter(
        (c) => String(c.novel_id) === String(id),
      )
      allNovels.value = mapNovelsList(novelsData)
      const totalChapters = Math.max(
        chapters.value.length,
        mapped.totalChapters || 0,
        Math.max(0, ...chapters.value.map((chapter) => Number(chapter.number) || 0)),
      )
      const latest = [...chapters.value].sort((a, b) => Number(b.number) - Number(a.number))[0]

      const translators = await loadNovelTranslators(id)

      mapped.chapters = chapters.value
      mapped.subtitle = [mapped.author, mapped.originalLanguage].filter(Boolean).join(' · ')
      mapped.typeLabel = mapped.type === 'original' ? 'Оригинал' : 'Перевод'
      mapped.isHit = mapped.isHit ?? Number(mapped.rating || 0) >= 4.7
      mapped.votes = mapped.votes ?? 0
      mapped.totalChapters = totalChapters
      mapped.currentChapter = mapped.currentChapter || latest?.number || totalChapters
      mapped.commentsCount = mapped.commentsCount ?? mapped.comments?.length ?? 0
      mapped.translators = translators.length
        ? translators
        : normalizeTranslators(mapped.translators)
      novel.value = mapped
    },
    { immediate: true },
  )

  const bookmarkOptions = computed(() =>
    bookmarks.value.map((bookmark) => ({
      value: bookmark.id,
      label: bookmark.name,
    })),
  )

  const readingCtaLabel = computed(() => {
    if (!novel.value) return 'Читать'
    return (novel.value.readingProgress || 0) > 0 ? 'Продолжить чтение' : 'Читать'
  })

  const selectBookmark = (bookmarkId) => {
    selectedBookmarkId.value = String(bookmarkId || '')
    isBookmarkManuallyCleared.value = false
  }

  const removeFromBookmarks = () => {
    selectedBookmarkId.value = ''
    isBookmarkManuallyCleared.value = true
  }

  const toggleBookmark = () => {
    if (selectedBookmarkId.value) removeFromBookmarks()
    else selectBookmark(bookmarkOptions.value[0]?.value || '')
  }

  watch(
    bookmarkOptions,
    (options) => {
      if (!options.length) {
        selectedBookmarkId.value = ''
        return
      }
      if (!selectedBookmarkId.value) {
        if (!isBookmarkManuallyCleared.value) {
          selectedBookmarkId.value = String(options[0].value)
        }
        return
      }
      if (options.some((option) => String(option.value) === selectedBookmarkId.value)) return
      selectedBookmarkId.value = String(options[0].value)
    },
    { immediate: true },
  )

  const userRating = computed(() => userRatings.value[novelIdRef.value] || 0)

  const setUserRating = (rating) => {
    const val = Math.max(0, Math.min(5, Math.round(rating)))
    userRatings.value = { ...userRatings.value, [novelIdRef.value]: val }
    saveRatings(userRatings.value)
  }

  const similarNovels = computed(() => {
    const currentId = String(novelIdRef.value || '')
    const currentGenres = new Set(novel.value?.genres || [])
    const source = allNovels.value.length ? allNovels.value : catalogNovels
    return source
      .filter((item) => String(item.id) !== currentId)
      .map((item) => ({
        ...item,
        matched: (item.genres || []).filter((genre) => currentGenres.has(genre)).length,
      }))
      .sort((a, b) => b.matched - a.matched || Number(b.rating) - Number(a.rating))
      .slice(0, 3)
  })

  const ratingBreakdown = computed(() => {
    const rating = Number(novel.value?.rating || 0)
    if (!rating) return [0, 0, 0, 0, 0]
    const five = Math.round((rating / 5) * 70 + 22)
    const four = Math.max(4, Math.round((100 - five) * 0.62))
    const three = Math.max(2, Math.round((100 - five - four) * 0.5))
    const two = Math.max(1, Math.round((100 - five - four - three) * 0.45))
    const one = Math.max(1, 100 - five - four - three - two)
    return [five, four, three, two, one].map((value) => Math.min(100, Math.max(0, value)))
  })

  const chaptersTotal = computed(() => novel.value?.totalChapters || chapters.value.length)
  const currentChapterNumber = computed(
    () => novel.value?.currentChapter || chapters.value[chapters.value.length - 1]?.number || 0,
  )

  return {
    novel,
    chapters,
    loading,
    error,
    bookmarkOptions,
    selectedBookmarkId,
    readingCtaLabel,
    userRating,
    similarNovels,
    ratingBreakdown,
    chaptersTotal,
    currentChapterNumber,
    selectBookmark,
    removeFromBookmarks,
    toggleBookmark,
    setUserRating,
  }
}
