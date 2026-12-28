<script setup>
import { computed, reactive, ref } from 'vue'
import { RouterLink } from 'vue-router'
import { useProfile } from '../../composables/useProfile'
import { useClickOutside } from '../../composables/useClickOutside'
import { catalogFilterOptions } from '../../mocks/catalogData'
import AppButton from '../shared/AppButton.vue'
import AppInput from '../shared/AppInput.vue'

const emit = defineEmits(['close'])

const {
  user,
  updateNickname,
  updateAvatar,
  updatePassword,
  toggleGenreBlacklist,
  toggleTagBlacklist,
  toggleAdultContent,
} = useProfile()

const activeTab = ref('profile')
const nickname = ref(user.value?.login || '')
const email = ref(user.value?.email || '')
const currentPassword = ref('')
const newPassword = ref('')
const profileMessage = ref({ type: '', text: '' })
const passwordMessage = ref({ type: '', text: '' })
const accountMessage = ref({ type: '', text: '' })
const fileInput = ref(null)

const profileSection = ref(null)
const contentSection = ref(null)
const accountSection = ref(null)

const tabs = [
  { key: 'profile', label: 'Профиль' },
  { key: 'content', label: 'Контент' },
  { key: 'account', label: 'Аккаунт' },
]

const joinDateShort = computed(() => {
  if (!user.value?.joinDate) return ''
  const date = new Date(user.value.joinDate)
  if (Number.isNaN(date.getTime())) return ''
  const day = String(date.getDate()).padStart(2, '0')
  const month = String(date.getMonth() + 1).padStart(2, '0')
  return `${day}.${month}.${date.getFullYear()}`
})

const blacklistedTags = computed(() => user.value?.settings?.blacklistedTags || [])
const blacklistedGenres = computed(() => user.value?.settings?.blacklistedGenres || [])
const availableTags = computed(() =>
  catalogFilterOptions.tags.filter((tag) => !blacklistedTags.value.includes(tag)),
)
const availableGenres = computed(() =>
  catalogFilterOptions.genres.filter((genre) => !blacklistedGenres.value.includes(genre)),
)

const tagPickerOpen = ref(false)
const tagPickerRef = ref(null)
const genrePickerOpen = ref(false)
const genrePickerRef = ref(null)
useClickOutside(tagPickerRef, tagPickerOpen, () => (tagPickerOpen.value = false))
useClickOutside(genrePickerRef, genrePickerOpen, () => (genrePickerOpen.value = false))

const scrollToSection = (key) => {
  activeTab.value = key
  const target =
    key === 'profile'
      ? profileSection.value
      : key === 'content'
        ? contentSection.value
        : accountSection.value
  target?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

const handleAvatarUpload = (event) => {
  const file = event.target.files?.[0]
  if (!file) return
  if (!file.type.startsWith('image/')) {
    profileMessage.value = { type: 'error', text: 'Можно загружать только изображения.' }
    return
  }
  if (file.size > 5 * 1024 * 1024) {
    profileMessage.value = { type: 'error', text: 'Размер файла не должен превышать 5 МБ.' }
    return
  }
  profileMessage.value = { type: '', text: '' }
  updateAvatar(file)
  event.target.value = ''
}

const handleRemoveAvatar = () => {
  updateAvatar(null)
}

const handleSaveProfile = async () => {
  profileMessage.value = { type: '', text: '' }
  const nextNick = nickname.value.trim()
  const nextEmail = email.value.trim()
  if (!nextNick) {
    profileMessage.value = { type: 'error', text: 'Никнейм не может быть пустым.' }
    return
  }
  if (nextNick.length < 2) {
    profileMessage.value = { type: 'error', text: 'Никнейм должен быть не короче 2 символов.' }
    return
  }
  if (nextNick.length > 24) {
    profileMessage.value = { type: 'error', text: 'Никнейм должен быть не длиннее 24 символов.' }
    return
  }
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(nextEmail)) {
    profileMessage.value = { type: 'error', text: 'Некорректный формат email.' }
    return
  }
  if (nextEmail !== (user.value?.email || '')) {
    profileMessage.value = { type: 'error', text: 'Смена email пока недоступна на сервере.' }
    return
  }
  if (nextNick !== (user.value?.login || '')) {
    const result = await updateNickname(nextNick)
    if (!result.ok) {
      profileMessage.value = { type: 'error', text: result.error }
      return
    }
  }
  profileMessage.value = { type: 'success', text: 'Изменения сохранены.' }
}

const handleCancelProfile = () => {
  nickname.value = user.value?.login || ''
  email.value = user.value?.email || ''
  profileMessage.value = { type: '', text: '' }
}

const handleSavePassword = () => {
  passwordMessage.value = { type: '', text: '' }
  const result = updatePassword(currentPassword.value, newPassword.value)
  if (!result.ok) {
    passwordMessage.value = { type: 'error', text: result.error }
    return
  }
  currentPassword.value = ''
  newPassword.value = ''
  passwordMessage.value = { type: 'success', text: 'Пароль обновлён.' }
}

const selectTag = (tag) => {
  toggleTagBlacklist(tag)
  tagPickerOpen.value = false
}
const selectGenre = (genre) => {
  toggleGenreBlacklist(genre)
  genrePickerOpen.value = false
}

const handleDeleteAccount = () => {
  accountMessage.value = {
    type: 'error',
    text: 'Удаление аккаунта пока недоступно на сервере.',
  }
}

const quickLinks = reactive([
  { label: 'Мои закладки', to: '/bookmarks' },
  { label: 'История чтения', to: '/catalog' },
  { label: 'Уведомления', to: '/notifications' },
  { label: 'Помощь и поддержка', to: '/' },
])
</script>

<template>
  <div class="space-y-5">
    <div class="flex items-center gap-4 lg:hidden">
      <button
        type="button"
        aria-label="Назад к профилю"
        class="rg-icon-button h-10 w-10 shrink-0 rounded-xl"
        @click="emit('close')"
      >
        <span class="text-xl leading-none">‹</span>
      </button>
      <h1 class="text-[22px] font-semibold leading-tight text-[var(--rg-text)]">Настройки</h1>
    </div>

    <div class="carousel-track flex gap-2 overflow-x-auto pb-0.5 lg:hidden">
      <button
        v-for="tab in tabs"
        :key="tab.key"
        type="button"
        :class="[
          'inline-flex h-10 flex-1 shrink-0 cursor-pointer items-center justify-center rounded-xl border px-4 text-[12px] leading-none backdrop-blur-md transition',
          activeTab === tab.key
            ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] font-medium text-accent'
            : 'border-[var(--rg-border)] bg-[var(--rg-surface)] text-muted',
        ]"
        @click="scrollToSection(tab.key)"
      >
        {{ tab.label }}
      </button>
    </div>

    <div class="grid items-start gap-6 lg:grid-cols-[320px_minmax(0,1fr)]">
      <aside class="hidden space-y-6 lg:block">
        <div class="glass-panel p-5">
          <h2 class="text-lg font-medium leading-tight text-[var(--rg-text)]">Настройки</h2>
          <p class="mt-1 text-[11px] text-hint">Управление профилем</p>
          <nav class="mt-4 space-y-2">
            <button
              v-for="tab in tabs"
              :key="tab.key"
              type="button"
              :class="[
                'flex h-11 w-full cursor-pointer items-center gap-2.5 rounded-xl border px-3 text-left text-[13px] transition',
                activeTab === tab.key
                  ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-accent'
                  : 'border-transparent text-soft hover:bg-[var(--rg-surface-2)] hover:text-[var(--rg-text)]',
              ]"
              @click="scrollToSection(tab.key)"
            >
              <span
                :class="[
                  'h-1.5 w-1.5 rounded-full',
                  activeTab === tab.key ? 'bg-[var(--rg-lime)]' : 'bg-[var(--rg-hint)]',
                ]"
              />
              {{ tab.label }}
            </button>
          </nav>
          <div class="mt-4 border-t border-[var(--rg-border)] pt-3 text-[11px] text-hint">
            ID {{ user?.id || '2048' }} · с {{ joinDateShort }}
          </div>
        </div>

        <div class="glass-panel p-5">
          <h3 class="text-sm font-medium text-[var(--rg-text)]">Быстрые ссылки</h3>
          <div class="mt-3 space-y-2">
            <RouterLink
              v-for="link in quickLinks"
              :key="link.label"
              :to="link.to"
              class="flex h-10 items-center justify-between rounded-xl px-3 text-[13px] text-soft transition hover:bg-[var(--rg-surface-2)] hover:text-[var(--rg-text)]"
            >
              <span>{{ link.label }}</span>
              <span class="text-lg leading-none text-hint">›</span>
            </RouterLink>
          </div>
        </div>
      </aside>

      <div class="min-w-0 space-y-6">
        <section ref="profileSection" class="glass-panel p-5 sm:p-6 lg:p-7">
          <h2 class="text-lg font-medium text-[var(--rg-text)]">Основные данные</h2>
          <p class="mt-1 text-xs text-hint">Публичная информация профиля</p>
          <div class="mt-4 border-t border-[var(--rg-border)] pt-4">
            <p class="text-xs text-muted">Аватар</p>
            <div class="mt-2.5 flex flex-wrap items-center gap-2.5">
              <div
                class="flex h-[52px] w-[52px] items-center justify-center overflow-hidden rounded-full border border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-xl font-medium text-accent lg:h-[72px] lg:w-[72px] lg:text-[28px]"
              >
                <img
                  v-if="user?.avatarUrl"
                  :src="user.avatarUrl"
                  alt="Аватар"
                  class="h-full w-full object-cover"
                />
                <span v-else>{{ (user?.login || 'U').slice(0, 1).toUpperCase() }}</span>
              </div>
              <div class="flex flex-wrap gap-2">
                <input
                  ref="fileInput"
                  type="file"
                  accept="image/*"
                  class="hidden"
                  @change="handleAvatarUpload"
                />
                <AppButton
                  variant="neutral"
                  size="sm"
                  class="h-8 px-4 text-[11px] lg:h-10 lg:px-6 lg:text-[13px]"
                  @click="fileInput?.click()"
                >
                  Загрузить фото
                </AppButton>
                <AppButton
                  variant="neutral"
                  size="sm"
                  class="h-8 px-4 text-[11px] lg:h-10 lg:w-[100px] lg:px-0 lg:text-[13px]"
                  @click="handleRemoveAvatar"
                >
                  Удалить
                </AppButton>
              </div>
            </div>

            <div class="mt-1 grid gap-4 md:grid-cols-2 lg:mt-2">
              <div>
                <label class="mb-2 block text-xs text-muted" for="profile-nickname">Никнейм</label>
                <AppInput id="profile-nickname" v-model="nickname" type="text" />
              </div>
              <div>
                <label class="mb-2 block text-xs text-muted" for="profile-email">Email</label>
                <AppInput id="profile-email" v-model="email" type="email" />
              </div>
            </div>

            <div class="mt-4 flex flex-wrap items-center justify-end gap-2.5">
              <p
                v-if="profileMessage.text"
                :class="[
                  'mr-auto text-[11px]',
                  profileMessage.type === 'error' ? 'text-[#ff9e9e]' : 'text-accent',
                ]"
              >
                {{ profileMessage.text }}
              </p>
              <AppButton
                variant="neutral"
                class="h-10 w-[96px] px-0 text-[12px] lg:h-11 lg:w-[108px] lg:text-[13px]"
                @click="handleCancelProfile"
              >
                Отмена
              </AppButton>
              <AppButton
                variant="primary"
                class="h-10 w-[120px] px-0 text-[12px] lg:h-11 lg:w-[200px] lg:text-[13px]"
                @click="handleSaveProfile"
              >
                Сохранить<span class="hidden lg:inline"> изменения</span>
              </AppButton>
            </div>
          </div>
        </section>

        <section ref="contentSection" class="glass-panel p-5 sm:p-6 lg:p-7">
          <h2 class="text-lg font-medium text-[var(--rg-text)]">Контент и фильтры</h2>
          <p class="mt-1 text-xs text-hint">Что скрывать в каталоге и ленте</p>
          <div
            class="mt-4 flex items-center justify-between gap-4 border-t border-[var(--rg-border)] pt-4"
          >
            <div>
              <p class="text-[13px] font-medium text-[var(--rg-text)] sm:text-[14px]">
                Скрывать 18+ контент
              </p>
              <p class="mt-1 text-[10px] text-hint sm:text-[11px]">
                Новеллы с возрастным рейтингом 18+ не будут отображаться
              </p>
            </div>
            <button
              type="button"
              role="switch"
              :aria-checked="user?.settings?.hideAdultContent"
              :class="[
                'relative inline-flex h-7 w-[52px] shrink-0 cursor-pointer rounded-full border transition-colors',
                user?.settings?.hideAdultContent
                  ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)]'
                  : 'border-[var(--rg-border)] bg-[var(--rg-surface-2)]',
              ]"
              @click="toggleAdultContent"
            >
              <span
                :class="[
                  'pointer-events-none inline-block h-6 w-6 translate-y-0.5 rounded-full shadow transition-transform',
                  user?.settings?.hideAdultContent
                    ? 'translate-x-[22px] bg-[var(--rg-lime)]'
                    : 'translate-x-0.5 bg-[#e4e4e7]',
                ]"
              />
            </button>
          </div>

          <div class="mt-4 space-y-4 border-t border-[var(--rg-border)] pt-4">
            <div>
              <p class="mb-2.5 text-xs text-muted">Скрывать теги</p>
              <div class="flex flex-wrap items-center gap-2">
                <button
                  v-for="tag in blacklistedTags"
                  :key="tag"
                  type="button"
                  class="inline-flex h-7 items-center gap-1.5 rounded-full border border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] px-3 text-[11px] text-accent transition hover:brightness-110 lg:h-8 lg:text-[12px]"
                  @click="toggleTagBlacklist(tag)"
                >
                  {{ tag }} <span aria-hidden="true">×</span>
                </button>
                <div ref="tagPickerRef" class="relative">
                  <button
                    type="button"
                    class="inline-flex h-7 items-center rounded-full border border-[var(--rg-border)] bg-[var(--rg-surface)] px-3 text-[11px] text-soft transition hover:border-[var(--rg-border-2)] hover:bg-[var(--rg-surface-2)] lg:h-8 lg:text-[12px]"
                    @click="tagPickerOpen = !tagPickerOpen"
                  >
                    + Добавить тег
                  </button>
                  <div
                    v-if="tagPickerOpen"
                    class="glass-menu absolute left-0 top-full z-30 mt-1.5 max-h-56 w-52 overflow-y-auto p-1.5"
                  >
                    <p v-if="!availableTags.length" class="px-3 py-2 text-[11px] text-hint">
                      Все теги уже добавлены
                    </p>
                    <button
                      v-for="tag in availableTags"
                      :key="tag"
                      type="button"
                      class="flex w-full cursor-pointer items-center rounded-xl px-3 py-2 text-left text-[12px] text-soft transition hover:bg-[var(--rg-surface-2)] hover:text-[var(--rg-text)]"
                      @click="selectTag(tag)"
                    >
                      {{ tag }}
                    </button>
                  </div>
                </div>
              </div>
            </div>

            <div>
              <p class="mb-2.5 text-xs text-muted">Скрывать жанры</p>
              <div class="flex flex-wrap items-center gap-2">
                <button
                  v-for="genre in blacklistedGenres"
                  :key="genre"
                  type="button"
                  class="inline-flex h-7 items-center gap-1.5 rounded-full border border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] px-3 text-[11px] text-accent transition hover:brightness-110 lg:h-8 lg:text-[12px]"
                  @click="toggleGenreBlacklist(genre)"
                >
                  {{ genre }} <span aria-hidden="true">×</span>
                </button>
                <div ref="genrePickerRef" class="relative">
                  <button
                    type="button"
                    class="inline-flex h-7 items-center rounded-full border border-[var(--rg-border)] bg-[var(--rg-surface)] px-3 text-[11px] text-soft transition hover:border-[var(--rg-border-2)] hover:bg-[var(--rg-surface-2)] lg:h-8 lg:text-[12px]"
                    @click="genrePickerOpen = !genrePickerOpen"
                  >
                    + Добавить жанр
                  </button>
                  <div
                    v-if="genrePickerOpen"
                    class="glass-menu absolute left-0 top-full z-30 mt-1.5 max-h-56 w-52 overflow-y-auto p-1.5"
                  >
                    <p v-if="!availableGenres.length" class="px-3 py-2 text-[11px] text-hint">
                      Все жанры уже добавлены
                    </p>
                    <button
                      v-for="genre in availableGenres"
                      :key="genre"
                      type="button"
                      class="flex w-full cursor-pointer items-center rounded-xl px-3 py-2 text-left text-[12px] text-soft transition hover:bg-[var(--rg-surface-2)] hover:text-[var(--rg-text)]"
                      @click="selectGenre(genre)"
                    >
                      {{ genre }}
                    </button>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </section>

        <section ref="accountSection" class="glass-panel p-5 sm:p-6 lg:p-7">
          <h2 class="text-lg font-medium text-[var(--rg-text)]">Безопасность</h2>
          <p class="mt-1 text-xs text-hint">Смена пароля и управление аккаунтом</p>
          <div class="mt-4 border-t border-[var(--rg-border)] pt-4">
            <div class="grid gap-4 md:grid-cols-2">
              <div>
                <label class="mb-2 block text-xs text-muted" for="profile-current-password">
                  Текущий пароль
                </label>
                <AppInput
                  id="profile-current-password"
                  v-model="currentPassword"
                  type="password"
                  placeholder="••••••••"
                />
              </div>
              <div>
                <label class="mb-2 block text-xs text-muted" for="profile-new-password">
                  Новый пароль
                </label>
                <AppInput
                  id="profile-new-password"
                  v-model="newPassword"
                  type="password"
                  placeholder="Минимум 8 символов"
                />
              </div>
            </div>
            <div class="mt-4 flex flex-wrap items-center justify-end gap-2.5">
              <p
                v-if="passwordMessage.text"
                :class="[
                  'mr-auto text-[11px]',
                  passwordMessage.type === 'error' ? 'text-[#ff9e9e]' : 'text-accent',
                ]"
              >
                {{ passwordMessage.text }}
              </p>
              <AppButton
                variant="neutral"
                class="h-10 w-[140px] px-0 text-[12px] lg:h-10 lg:w-[170px] lg:text-[13px]"
                @click="handleSavePassword"
              >
                Сменить пароль
              </AppButton>
            </div>

            <div class="mt-5 border-t border-[var(--rg-border)] pt-5">
              <div class="flex flex-wrap items-center justify-between gap-4">
                <div>
                  <p class="text-[13px] font-medium text-[#ff9e9e] sm:text-[14px]">
                    Удалить аккаунт
                  </p>
                  <p class="mt-1 text-[11px] text-hint">Это действие нельзя отменить</p>
                </div>
                <AppButton
                  variant="danger"
                  class="h-10 w-[140px] px-0 text-[12px] lg:w-[180px] lg:text-[13px]"
                  @click="handleDeleteAccount"
                >
                  Удалить аккаунт
                </AppButton>
              </div>
              <p v-if="accountMessage.text" class="mt-2 text-[11px] text-[#ff9e9e]">
                {{ accountMessage.text }}
              </p>
            </div>
          </div>
        </section>
      </div>
    </div>
  </div>
</template>
