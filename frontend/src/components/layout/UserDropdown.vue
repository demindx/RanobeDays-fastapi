<script setup>
import { ref } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import NavHomeIcon from '../icons/NavHomeIcon.vue'
import NavBookmarkIcon from '../icons/NavBookmarkIcon.vue'
import SettingsIcon from '../icons/SettingsIcon.vue'
import LogoutIcon from '../icons/LogoutIcon.vue'
import { useTheme } from '../../composables/useTheme'
import { useAuth } from '../../composables/useAuth'
import { useProfile } from '../../composables/useProfile'
import { useClickOutside } from '../../composables/useClickOutside'

defineProps({ user: { type: Object, default: null } })

const router = useRouter()
const isOpen = ref(false)
const rootRef = ref(null)
const { isDark, toggleTheme } = useTheme()
const { logout } = useAuth()
const { openSettings } = useProfile()

const close = () => {
  isOpen.value = false
}
useClickOutside(rootRef, isOpen, close)

const handleSettings = () => {
  close()
  router.push('/profile')
  openSettings()
}
const handleLogout = () => {
  logout()
  close()
}

const itemClass =
  'flex w-full items-center gap-3 rounded-xl px-3 py-2.5 text-[13px] text-soft transition hover:bg-[var(--rg-surface-2)] hover:text-[var(--rg-text)]'
</script>

<template>
  <div ref="rootRef" class="relative">
    <button
      type="button"
      :class="[
        'flex h-9 w-9 items-center justify-center overflow-hidden rounded-full border border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-[13px] font-medium text-accent transition',
        isOpen ? 'ring-2 ring-[var(--rg-active-border)]' : 'hover:bg-[var(--rg-surface-2)]',
      ]"
      :aria-label="`Профиль ${user?.login || ''}`"
      @click="isOpen = !isOpen"
    >
      <img v-if="user?.avatarUrl" :src="user.avatarUrl" alt="" class="h-full w-full object-cover" />
      <span v-else>{{ (user?.login || 'U').slice(0, 1).toUpperCase() }}</span>
    </button>

    <Transition
      enter-active-class="transition duration-150 ease-out"
      enter-from-class="opacity-0 -translate-y-1 scale-95"
      enter-to-class="opacity-100 translate-y-0 scale-100"
      leave-active-class="transition duration-100 ease-in"
      leave-from-class="opacity-100 translate-y-0 scale-100"
      leave-to-class="opacity-0 -translate-y-1 scale-95"
    >
      <div
        v-if="isOpen"
        class="glass-panel absolute right-0 z-50 mt-2 w-64 origin-top-right overflow-hidden p-1.5"
      >
        <div class="px-3 py-2.5">
          <p class="truncate text-[13px] font-medium text-[var(--rg-text)]">
            {{ user?.login || 'Пользователь' }}
          </p>
          <p class="mt-0.5 truncate text-[11px] text-hint">{{ user?.email || 'Профиль' }}</p>
        </div>
        <div class="border-t border-[var(--rg-border)] pt-1.5">
          <RouterLink to="/profile" :class="itemClass" @click="close">
            <NavHomeIcon class="h-4 w-4 text-hint" />
            <span>Профиль</span>
          </RouterLink>
          <RouterLink to="/bookmarks" :class="itemClass" @click="close">
            <NavBookmarkIcon class="h-4 w-4 text-hint" />
            <span>Закладки</span>
          </RouterLink>
          <button type="button" :class="itemClass" @click="handleSettings">
            <SettingsIcon class="h-4 w-4 text-hint" />
            <span>Настройки</span>
          </button>
        </div>
        <div class="mt-1.5 border-t border-[var(--rg-border)] pt-1.5">
          <button type="button" :class="itemClass" @click="toggleTheme">
            <SettingsIcon class="h-4 w-4 text-hint" />
            <span>Тема: {{ isDark ? 'Тёмная' : 'Светлая' }}</span>
          </button>
          <button
            type="button"
            class="flex w-full items-center gap-3 rounded-xl px-3 py-2.5 text-[13px] text-[#ff9e9e] transition hover:bg-[#ff9e9e14]"
            @click="handleLogout"
          >
            <LogoutIcon class="h-4 w-4 text-[#ff9e9e]" />
            <span>Выйти</span>
          </button>
        </div>
      </div>
    </Transition>
  </div>
</template>
