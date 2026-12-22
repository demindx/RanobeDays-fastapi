<script setup>
import { ref, watch } from 'vue'
import { useProfile } from '../../composables/useProfile'
import { catalogFilterOptions } from '../../mocks/catalogData'
import AppButton from '../shared/AppButton.vue'
import AppChip from '../shared/AppChip.vue'
import AppInput from '../shared/AppInput.vue'
import AppModal from '../shared/AppModal.vue'
import AppTabs from '../shared/AppTabs.vue'

const props = defineProps({ open: { type: Boolean, default: false } })
const emit = defineEmits(['close'])

const {
  user,
  updateNickname,
  updateAvatar,
  updateEmail,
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
const error = ref('')
const success = ref('')
const fileInput = ref(null)
const tabs = [
  { key: 'profile', label: 'Профиль' },
  { key: 'content', label: 'Контент' },
  { key: 'account', label: 'Аккаунт' },
]

watch(
  () => props.open,
  (next) => {
    if (!next) return
    nickname.value = user.value?.login || ''
    email.value = user.value?.email || ''
  },
)

const clearMessages = () => {
  error.value = ''
  success.value = ''
}

const handleAvatarUpload = (event) => {
  const file = event.target.files?.[0]
  if (!file) return
  if (!file.type.startsWith('image/')) {
    error.value = 'Можно загружать только изображения.'
    return
  }
  if (file.size > 5 * 1024 * 1024) {
    error.value = 'Размер файла не должен превышать 5 МБ.'
    return
  }
  success.value = ''
  updateAvatar(file)
}

const handleSaveNickname = () => {
  clearMessages()
  const result = updateNickname(nickname.value)
  if (!result.ok) error.value = result.error
  else success.value = 'Никнейм обновлён.'
}
const handleSaveEmail = () => {
  clearMessages()
  const result = updateEmail(email.value)
  if (!result.ok) error.value = result.error
  else success.value = 'Email обновлён.'
}
const handleSavePassword = () => {
  clearMessages()
  const result = updatePassword(currentPassword.value, newPassword.value)
  if (!result.ok) {
    error.value = result.error
    return
  }
  success.value = 'Пароль обновлён.'
  currentPassword.value = ''
  newPassword.value = ''
}
const handleClose = () => {
  clearMessages()
  emit('close')
}
</script>

<template>
  <AppModal :open="props.open" @close="handleClose">
    <div class="mb-4 flex items-center justify-between gap-3">
      <div>
        <h3 class="text-lg font-medium text-[var(--rg-text)]">Настройки профиля</h3>
        <p class="mt-1 text-xs text-hint">Публичная информация и параметры аккаунта</p>
      </div>
      <AppButton variant="neutral" size="sm" @click="handleClose">Закрыть</AppButton>
    </div>

    <AppTabs v-model="activeTab" :tabs="tabs" />
    <p v-if="error" class="mt-4 text-xs text-[#ff9e9e]">{{ error }}</p>
    <p v-if="success" class="mt-4 text-xs text-accent">{{ success }}</p>

    <div v-if="activeTab === 'profile'" class="mt-5 space-y-5">
      <div>
        <label class="mb-2 block text-xs text-muted">Аватар</label>
        <div class="flex items-center gap-4">
          <div
            class="flex h-16 w-16 shrink-0 items-center justify-center overflow-hidden rounded-full border border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-xl font-medium text-accent"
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
            <AppButton variant="neutral" size="sm" @click="fileInput?.click()"
              >Загрузить фото</AppButton
            >
            <AppButton
              v-if="user?.avatarUrl"
              variant="neutral"
              size="sm"
              @click="updateAvatar(null)"
              >Удалить</AppButton
            >
          </div>
        </div>
      </div>
      <div>
        <label class="mb-2 block text-xs text-muted">Никнейм</label>
        <AppInput v-model="nickname" type="text" />
      </div>
      <div class="flex justify-end">
        <AppButton variant="primary" @click="handleSaveNickname">Сохранить</AppButton>
      </div>
    </div>

    <div v-if="activeTab === 'content'" class="mt-5 space-y-6">
      <div class="glass-row flex items-center justify-between gap-4 p-4">
        <div>
          <p class="text-[13px] font-medium text-[var(--rg-text)]">Скрывать 18+ контент</p>
          <p class="mt-1 text-[11px] text-hint">
            Новеллы с возрастным рейтингом 18+ не будут отображаться
          </p>
        </div>
        <button
          type="button"
          role="switch"
          :aria-checked="user?.settings?.hideAdultContent"
          :class="[
            'relative inline-flex h-7 w-12 shrink-0 cursor-pointer rounded-full border transition-colors',
            user?.settings?.hideAdultContent
              ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)]'
              : 'border-[var(--rg-border)] bg-[var(--rg-surface-2)]',
          ]"
          @click="toggleAdultContent"
        >
          <span
            :class="[
              'pointer-events-none inline-block h-5 w-5 translate-y-0.5 rounded-full shadow transition-transform',
              user?.settings?.hideAdultContent
                ? 'translate-x-[22px] bg-[var(--rg-lime)]'
                : 'translate-x-0.5 bg-[var(--rg-text-3)]',
            ]"
          />
        </button>
      </div>
      <div>
        <label class="mb-2 block text-xs text-muted">Чёрный список жанров</label>
        <p class="mb-2.5 text-[11px] text-hint">Выбранные жанры будут скрыты из каталога</p>
        <div class="flex flex-wrap gap-2">
          <AppChip
            v-for="genre in catalogFilterOptions.genres"
            :key="genre"
            as="button"
            :label="genre"
            :active="user?.settings?.blacklistedGenres?.includes(genre)"
            @click="toggleGenreBlacklist(genre)"
          />
        </div>
      </div>
      <div>
        <label class="mb-2 block text-xs text-muted">Чёрный список тегов</label>
        <p class="mb-2.5 text-[11px] text-hint">Выбранные теги будут скрыты из каталога</p>
        <div class="flex flex-wrap gap-2">
          <AppChip
            v-for="tag in catalogFilterOptions.tags"
            :key="tag"
            as="button"
            :label="tag"
            :active="user?.settings?.blacklistedTags?.includes(tag)"
            @click="toggleTagBlacklist(tag)"
          />
        </div>
      </div>
    </div>

    <div v-if="activeTab === 'account'" class="mt-5 space-y-6">
      <div>
        <label class="mb-2 block text-xs text-muted">Email</label>
        <AppInput v-model="email" type="email" placeholder="email@example.com" />
        <div class="mt-3 flex justify-end">
          <AppButton variant="primary" @click="handleSaveEmail">Сменить email</AppButton>
        </div>
      </div>
      <div class="border-t border-[var(--rg-border)] pt-5">
        <label class="mb-3 block text-xs text-muted">Сменить пароль</label>
        <div class="space-y-3">
          <div>
            <label class="mb-1.5 block text-[11px] text-hint">Текущий пароль</label>
            <AppInput v-model="currentPassword" type="password" placeholder="••••••" />
          </div>
          <div>
            <label class="mb-1.5 block text-[11px] text-hint">Новый пароль</label>
            <AppInput v-model="newPassword" type="password" placeholder="Минимум 6 символов" />
          </div>
        </div>
        <div class="mt-3 flex justify-end">
          <AppButton variant="primary" @click="handleSavePassword">Сменить пароль</AppButton>
        </div>
      </div>
    </div>
  </AppModal>
</template>
