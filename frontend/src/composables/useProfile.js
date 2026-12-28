import { computed, ref } from 'vue'
import { useAuth } from './useAuth'
import { updateUserProfile } from '../api/users'
import { fetchTeams, fetchTeamUsers } from '../api/teams'
import { profileUser, calendarData, userBookmarks, userComments } from '../mocks/profileData'

const calendar = ref(calendarData)
const bookmarks = ref(userBookmarks)
const comments = ref(userComments)
const isSettingsOpen = ref(false)
const teams = ref([])
const teamsLoading = ref(false)

export function useProfile() {
  const { user: authUser, updateUser } = useAuth()

  const user = computed(() => {
    const auth = authUser.value
    if (!auth) return null
    return {
      ...auth,
      joinDate: profileUser.joinDate,
      stats: {
        ...profileUser.stats,
        chaptersRead: auth.readedChapters ?? profileUser.stats.chaptersRead,
      },
      teams: teams.value,
    }
  })

  const loadTeams = async () => {
    const auth = authUser.value
    if (!auth?.email) {
      teams.value = []
      return
    }
    teamsLoading.value = true
    try {
      const list = await fetchTeams()
      const withUsers = await Promise.all(
        list.map(async (team) => {
          const members = await fetchTeamUsers(team.id)
          return { ...team, members }
        }),
      )
      teams.value = withUsers
        .filter((team) =>
          team.members.some(
            (member) =>
              String(member?.user?.email || member?.email || '').toLowerCase() ===
              String(auth.email).toLowerCase(),
          ),
        )
        .map((team) => ({
          id: team.id,
          name: team.name,
          memberCount: team.members.length,
        }))
    } catch {
      teams.value = []
    } finally {
      teamsLoading.value = false
    }
  }

  const updateNickname = async (nextName) => {
    const trimmed = nextName.trim()
    if (!trimmed) return { ok: false, error: 'Никнейм не может быть пустым.' }
    if (trimmed.length < 2) return { ok: false, error: 'Никнейм должен быть не короче 2 символов.' }
    if (trimmed.length > 24)
      return { ok: false, error: 'Никнейм должен быть не длиннее 24 символов.' }
    const id = authUser.value?.id
    if (!id) {
      return { ok: false, error: 'Не удалось определить ID пользователя.' }
    }
    try {
      const profile = await updateUserProfile(id, { nickname: trimmed })
      updateUser({ login: profile?.nickname || trimmed })
      return { ok: true }
    } catch (err) {
      return { ok: false, error: err?.message || 'Не удалось сохранить никнейм.' }
    }
  }

  const downscaleAvatar = (file) =>
    new Promise((resolve, reject) => {
      const maxSide = 256
      const objectUrl = URL.createObjectURL(file)
      const image = new Image()
      image.onload = () => {
        URL.revokeObjectURL(objectUrl)
        const scale = Math.min(1, maxSide / Math.max(image.width || 1, image.height || 1))
        const width = Math.max(1, Math.round(image.width * scale))
        const height = Math.max(1, Math.round(image.height * scale))
        const canvas = document.createElement('canvas')
        canvas.width = width
        canvas.height = height
        canvas.getContext('2d').drawImage(image, 0, 0, width, height)
        const mime = file.type === 'image/png' ? 'image/png' : 'image/jpeg'
        resolve(canvas.toDataURL(mime, 0.85))
      }
      image.onerror = () => {
        URL.revokeObjectURL(objectUrl)
        reject(new Error('Не удалось обработать изображение.'))
      }
      image.src = objectUrl
    })

  const updateAvatar = async (file) => {
    if (!file) {
      updateUser({ avatarUrl: null })
      return
    }
    try {
      updateUser({ avatarUrl: await downscaleAvatar(file) })
    } catch {
      const reader = new FileReader()
      reader.onload = () => updateUser({ avatarUrl: reader.result })
      reader.readAsDataURL(file)
    }
  }

  const updateEmail = (newEmail) => {
    const trimmed = newEmail.trim()
    if (!trimmed) return { ok: false, error: 'Email не может быть пустым.' }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(trimmed))
      return { ok: false, error: 'Некорректный формат email.' }
    return { ok: false, error: 'Смена email пока недоступна на сервере.' }
  }

  const updatePassword = (currentPassword, newPassword) => {
    if (!currentPassword) return { ok: false, error: 'Введите текущий пароль.' }
    if (!newPassword || newPassword.length < 8)
      return { ok: false, error: 'Новый пароль должен быть не короче 8 символов.' }
    return { ok: false, error: 'Смена пароля пока недоступна на сервере.' }
  }

  const toggleGenreBlacklist = (genre) => {
    const settings = authUser.value.settings
    const list = settings.blacklistedGenres
    const idx = list.indexOf(genre)
    const next = idx === -1 ? [...list, genre] : list.filter((g) => g !== genre)
    updateUser({ settings: { ...settings, blacklistedGenres: next } })
  }

  const toggleTagBlacklist = (tag) => {
    const settings = authUser.value.settings
    const list = settings.blacklistedTags
    const idx = list.indexOf(tag)
    const next = idx === -1 ? [...list, tag] : list.filter((t) => t !== tag)
    updateUser({ settings: { ...settings, blacklistedTags: next } })
  }

  const toggleAdultContent = () => {
    const settings = authUser.value.settings
    updateUser({ settings: { ...settings, hideAdultContent: !settings.hideAdultContent } })
  }

  const openSettings = () => {
    isSettingsOpen.value = true
  }

  const closeSettings = () => {
    isSettingsOpen.value = false
  }

  return {
    user,
    calendar,
    bookmarks,
    comments,
    teams,
    teamsLoading,
    loadTeams,
    isSettingsOpen,
    updateNickname,
    updateAvatar,
    updateEmail,
    updatePassword,
    toggleGenreBlacklist,
    toggleTagBlacklist,
    toggleAdultContent,
    openSettings,
    closeSettings,
  }
}
