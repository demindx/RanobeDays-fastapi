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

const props = defineProps({
  user: {
    type: Object,
    default: null,
  },
})

const router = useRouter()
const isOpen = ref(false)
const rootRef = ref(null)
const { isDark, toggleTheme } = useTheme()
const { logout } = useAuth()
const { openSettings } = useProfile()

const toggle = () => {
  isOpen.value = !isOpen.value
}

const close = () => {
  isOpen.value = false
}

const handleLogout = () => {
  logout()
  close()
}

const handleSettings = () => {
  close()
  router.push('/profile')
  openSettings()
}

useClickOutside(rootRef, isOpen, close)
</script>

<template>
  <div ref="rootRef" class="relative">
    <button
      type="button"
      class="flex h-10 w-10 items-center justify-center overflow-hidden rounded-full border transition"
      :class="[
        isOpen
          ? 'border-accent/60 ring-2 ring-accent/30 bg-emerald-500'
          : 'border-line bg-emerald-500 hover:opacity-90 active:scale-95',
      ]"
      :aria-label="`Профиль ${props.user?.login || ''}`"
      @click="toggle"
    >
      <img
        v-if="props.user?.avatarUrl"
        :src="props.user.avatarUrl"
        alt=""
        class="h-full w-full object-cover"
      />
      <span v-else class="text-sm font-semibold text-white">
        {{ (props.user?.login || 'U').slice(0, 1).toUpperCase() }}
      </span>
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
        class="absolute right-0 z-50 mt-2 w-64 origin-top-right overflow-hidden rounded-xl border border-line/70 bg-surface/98 shadow-xl shadow-black/40 backdrop-blur"
      >
        <div class="border-b border-line-subtle px-4 py-3">
          <p class="text-sm font-semibold text-ink">
            {{ props.user?.login || 'Пользователь' }}
          </p>
          <p class="text-xs text-muted-soft">Профиль</p>
        </div>

        <div class="p-1.5">
          <RouterLink
            to="/profile"
            class="flex items-center gap-3 rounded-lg px-3 py-2.5 text-sm text-ink-secondary transition hover:bg-surface-soft hover:text-ink"
            @click="close"
          >
            <NavHomeIcon class="text-muted" />
            <span>Профиль</span>
          </RouterLink>

          <RouterLink
            to="/bookmarks"
            class="flex items-center gap-3 rounded-lg px-3 py-2.5 text-sm text-ink-secondary transition hover:bg-surface-soft hover:text-ink"
            @click="close"
          >
            <NavBookmarkIcon class="text-muted" />
            <span>Закладки</span>
          </RouterLink>

          <button
            type="button"
            class="flex w-full items-center gap-3 rounded-lg px-3 py-2.5 text-sm text-ink-secondary transition hover:bg-surface-soft hover:text-ink"
            @click="handleSettings"
          >
            <SettingsIcon class="text-muted" />
            <span>Настройки</span>
          </button>
        </div>

        <div class="border-t border-line-subtle p-1.5">
          <button
            type="button"
            class="flex w-full items-center gap-3 rounded-lg px-3 py-2.5 text-sm text-ink-secondary transition hover:bg-surface-soft hover:text-ink"
            @click="toggleTheme"
          >
            <SettingsIcon class="text-muted" />
            <span>Тема: {{ isDark ? 'Тёмная' : 'Светлая' }}</span>
          </button>

          <button
            type="button"
            class="mt-1 flex w-full items-center gap-3 rounded-lg px-3 py-2.5 text-sm text-danger-content transition hover:bg-danger-surface/15"
            @click="handleLogout"
          >
            <LogoutIcon class="text-danger" />
            <span>Выйти</span>
          </button>
        </div>
      </div>
    </Transition>
  </div>
</template>
