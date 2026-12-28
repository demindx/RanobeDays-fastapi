<script setup>
import { onMounted, ref } from 'vue'
import HomeHero from '../components/home/HomeHero.vue'
import MobileHomeCarousel from '../components/home/MobileHomeCarousel.vue'
import ContinueReadingSection from '../components/home/ContinueReadingSection.vue'
import LatestUpdatesSection from '../components/home/LatestUpdatesSection.vue'
import PopularNovelsPanel from '../components/home/PopularNovelsPanel.vue'
import PopularGenresPanel from '../components/home/PopularGenresPanel.vue'
import SectionTitle from '../components/ui/SectionTitle.vue'
import NovelGridCard from '../components/cards/NovelGridCard.vue'
import AppLoading from '../components/shared/AppLoading.vue'
import { fetchNovels } from '../api/novels'
import { fetchChapters } from '../api/chapters'
import { mapChaptersList, mapNovelsList } from '../api/mapper'
import { useAsyncState } from '../composables/useAsyncState'
import { getNovelById } from '../mocks/novelPageData'
import {
  featuredNovels as fallbackFeaturedNovels,
  latestUpdates as fallbackLatestUpdates,
  continueReading as fallbackContinueReading,
  youMayLike as fallbackYouMayLike,
} from '../mocks/homePageData'

const POPULAR_GENRES = [
  'Фэнтези',
  'Уся',
  'Боевик',
  'Романтика',
  'Мистика',
  'Приключения',
  'Драма',
  'Фантастика',
  'Триллер',
]

const normalizeNovel = (novel) => {
  const detail = novel.synopsis ? null : getNovelById(novel.id)
  const genres = novel.genres?.length
    ? novel.genres
    : detail?.genres?.length
      ? detail.genres
      : novel.genre
        ? [novel.genre]
        : []
  return {
    ...novel,
    genres,
    genre: novel.genre || genres[0] || 'Новелла',
    synopsis: novel.synopsis || novel.description || detail?.description || '',
    subtitle:
      novel.subtitle ||
      (String(novel.id) === '1' ? 'The Legend of the Ashen Throne · Куанг Ли' : ''),
    href: novel.href && novel.href !== '#' ? novel.href : `/novel/${novel.id}`,
  }
}

const normalizeUpdate = (update) => {
  const raw = String(update.chapterLabel || update.chapter || '')
  const [label, ...rest] = raw.split(':')
  return {
    ...update,
    chapterLabel: update.chapterLabel || label.trim(),
    subtitle: update.subtitle || rest.join(':').trim() || update.timeAgo || '',
    coverStyle: update.coverStyle || 'from-lime-300 to-emerald-500',
    href:
      update.href && update.href !== '#' ? update.href : `/novel/${update.novelId || update.id}`,
  }
}

const coverStyles = [
  'from-lime-300 to-emerald-500',
  'from-emerald-300 to-teal-600',
  'from-amber-300 to-orange-500',
  'from-sky-300 to-indigo-500',
  'from-rose-300 to-pink-600',
  'from-fuchsia-400 to-purple-700',
]

const featuredNovels = ref(fallbackFeaturedNovels.map(normalizeNovel))
const latestUpdates = ref(fallbackLatestUpdates.map(normalizeUpdate))
const continueReading = ref(fallbackContinueReading)
const mayLike = ref(
  fallbackYouMayLike.map((item, index) => ({
    ...item,
    coverStyle: item.coverStyle || coverStyles[index % coverStyles.length],
  })),
)
const { loading, run } = useAsyncState()

const relativeTime = (dateValue) => {
  if (!dateValue) return 'недавно'
  const minutes = Math.max(0, Math.floor((Date.now() - new Date(dateValue)) / 60000))
  if (minutes < 60) return `${Math.max(1, minutes)} мин. назад`
  if (minutes < 1440) return `${Math.floor(minutes / 60)} ч. назад`
  return `${Math.floor(minutes / 1440)} дн. назад`
}

onMounted(async () => {
  const result = await run(() => Promise.all([fetchNovels(), fetchChapters()]))
  if (!result) return
  const [novelsData, chaptersData] = result
  const novels = mapNovelsList(novelsData)
  const chapters = mapChaptersList(chaptersData)
  if (!novels.length) return

  const byId = new Map(novels.map((novel) => [String(novel.id), novel]))
  const counts = new Map()
  chapters.forEach((chapter) => {
    const key = String(chapter.novel_id)
    counts.set(key, (counts.get(key) || 0) + 1)
  })
  featuredNovels.value = novels
    .slice(0, 8)
    .map((novel) => normalizeNovel({ ...novel, chapters: counts.get(String(novel.id)) || 0 }))

  latestUpdates.value = chapters
    .slice()
    .sort((a, b) => new Date(b.publishedAt || 0) - new Date(a.publishedAt || 0))
    .slice(0, 15)
    .map((chapter) => {
      const novel = byId.get(String(chapter.novel_id))
      return normalizeUpdate({
        id: chapter.id,
        novelId: chapter.novel_id,
        novelTitle: novel?.title || 'Неизвестная новелла',
        chapter: `Глава ${chapter.number}: ${chapter.title}`,
        chapterLabel: `Глава ${chapter.number}`,
        subtitle: chapter.title || novel?.synopsis || '',
        timeAgo: relativeTime(chapter.publishedAt),
        href: `/novel/${chapter.novel_id}/chapter/${chapter.id}`,
        coverUrl: novel?.coverUrl || '',
        coverStyle: novel?.coverStyle || 'from-lime-300 to-emerald-500',
      })
    })
})
</script>

<template>
  <div class="flex flex-col gap-7 md:gap-8">
    <AppLoading v-if="loading" label="Загрузка новелл..." />
    <div v-if="featuredNovels.length" class="hidden md:block">
      <HomeHero :novels="featuredNovels" />
    </div>
    <MobileHomeCarousel v-if="featuredNovels.length" :novels="featuredNovels" />
    <ContinueReadingSection :items="continueReading" />
    <div class="grid items-start gap-7 xl:grid-cols-[minmax(0,1fr)_504px] xl:gap-10">
      <LatestUpdatesSection :updates="latestUpdates" />
      <aside class="hidden flex-col gap-7 md:flex">
        <PopularNovelsPanel :novels="featuredNovels" />
        <PopularGenresPanel :genres="POPULAR_GENRES" />
      </aside>
    </div>
    <section class="space-y-4 md:hidden">
      <SectionTitle title="Вам может понравится" />
      <div class="novel-grid">
        <NovelGridCard v-for="item in mayLike" :key="item.id" :novel="item" />
      </div>
    </section>
  </div>
</template>
