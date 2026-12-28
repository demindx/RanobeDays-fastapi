<script setup>
import { computed, ref } from 'vue'
import { RouterLink, useRoute, useRouter } from 'vue-router'
import Icon from '../icons/Icon.vue'
import NavCatalogIcon from '../icons/NavCatalogIcon.vue'
import NavBookmarkIcon from '../icons/NavBookmarkIcon.vue'
import NavHomeIcon from '../icons/NavHomeIcon.vue'
import UserIcon from '../icons/UserIcon.vue'
import NotificationBellIcon from '../icons/NotificationBellIcon.vue'
import NavMenuIcon from '../icons/NavMenuIcon.vue'
import CloseIcon from '../icons/CloseIcon.vue'
import SettingsIcon from '../icons/SettingsIcon.vue'
import LogoutIcon from '../icons/LogoutIcon.vue'
import AppButton from '../shared/AppButton.vue'
import { useAuth } from '../../composables/useAuth'
import { useProfile } from '../../composables/useProfile'

const route = useRoute()
const router = useRouter()
const isMenuOpen = ref(false)
const { isAuthenticated, isAuthModalOpen, user, logout } = useAuth()
const { isSettingsOpen, openSettings, closeSettings } = useProfile()

const visible = computed(() => route.name !== 'chapter')
const mainLinks = [
  { label: 'Каталог', to: '/catalog', icon: NavCatalogIcon },
  { label: 'Закладки', to: '/bookmarks', icon: NavBookmarkIcon },
]
const menuLinks = [
  { label: 'Главная', to: '/', icon: NavHomeIcon },
  { label: 'Каталог', to: '/catalog', icon: NavCatalogIcon },
  { label: 'Закладки', to: '/bookmarks', icon: NavBookmarkIcon },
  { label: 'Уведомления', to: '/notifications', icon: NotificationBellIcon },
  { label: 'Профиль', to: '/profile', icon: UserIcon },
]

const closeMenu = () => {
  isMenuOpen.value = false
}
const handleLogout = () => {
  logout()
  closeMenu()
}
const handleProfile = () => {
  closeSettings()
  closeMenu()
}
const handleSettings = () => {
  closeMenu()
  router.push('/profile')
  openSettings()
}
const openAuthFromMenu = () => {
  closeMenu()
  isAuthModalOpen.value = true
}
</script>

<template>
  <template v-if="visible">
    <nav
      class="fixed inset-x-0 bottom-0 z-40 px-4 pb-[calc(env(safe-area-inset-bottom)+12px)] pt-2 md:hidden"
    >
      <div
        class="glass-header relative mx-auto grid h-16 w-full max-w-[430px] grid-cols-5 items-center rounded-[24px] border border-[var(--rg-border)] px-2.5 shadow-[0_12px_36px_rgba(0,0,0,0.45)]"
      >
        <RouterLink
          v-for="link in mainLinks"
          :key="link.to"
          :to="link.to"
          :aria-label="link.label"
          :class="[
            'rg-icon-button',
            route.path === link.to
              ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-accent'
              : '',
          ]"
        >
          <component :is="link.icon" class="h-[18px] w-[18px]" />
        </RouterLink>

        <RouterLink
          to="/"
          aria-label="Главная"
          class="col-start-3 flex items-center justify-center rounded-2xl p-2 transition active:scale-95"
        >
          <Icon class="h-9 w-auto" />
        </RouterLink>

        <RouterLink
          to="/notifications"
          aria-label="Уведомления"
          :class="[
            'rg-icon-button col-start-4',
            route.path === '/notifications'
              ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-accent'
              : '',
          ]"
        >
          <NotificationBellIcon class="h-[18px] w-[18px]" />
        </RouterLink>

        <button
          type="button"
          aria-label="Меню"
          class="rg-icon-button col-start-5"
          @click="isMenuOpen = true"
        >
          <NavMenuIcon class="h-[18px] w-[18px]" />
        </button>
      </div>
    </nav>

    <div
      :class="[
        'fixed inset-0 z-50 md:hidden',
        isMenuOpen ? 'pointer-events-auto' : 'pointer-events-none',
      ]"
    >
      <div
        :class="[
          'absolute inset-0 bg-black/55 backdrop-blur-sm transition-opacity duration-200',
          isMenuOpen ? 'opacity-100' : 'opacity-0',
        ]"
        @click="closeMenu"
      />
      <aside
        :class="[
          'glass-menu absolute right-0 top-0 flex h-full w-[80%] max-w-[312px] flex-col rounded-l-[24px] rounded-r-none p-5 transition-transform duration-200',
          isMenuOpen ? 'translate-x-0' : 'translate-x-full',
        ]"
      >
        <div class="flex items-center gap-4">
          <template v-if="isAuthenticated">
            <div
              class="flex h-14 w-14 shrink-0 items-center justify-center overflow-hidden rounded-full border-2 border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-[22px] font-medium text-accent"
            >
              <img
                v-if="user?.avatarUrl"
                :src="user.avatarUrl"
                alt=""
                class="h-full w-full object-cover"
              />
              <span v-else>{{ (user?.login || 'U').slice(0, 1).toUpperCase() }}</span>
            </div>
            <div class="min-w-0 flex-1">
              <p class="truncate text-[17px] font-medium text-[var(--rg-text)]">
                {{ user?.login || 'Профиль' }}
              </p>
              <p class="mt-0.5 truncate text-[12px] text-hint">{{ user?.email || '' }}</p>
            </div>
          </template>
          <AppButton v-else variant="primary" size="sm" class="flex-1" @click="openAuthFromMenu">
            Войти
          </AppButton>
          <button
            type="button"
            aria-label="Закрыть меню"
            class="rg-icon-button h-8 w-8 shrink-0 rounded-full"
            @click="closeMenu"
          >
            <CloseIcon class="h-3 w-3" />
          </button>
        </div>

        <div class="my-4 border-t border-[var(--rg-border)]" />

        <nav class="flex flex-col gap-1">
          <RouterLink
            v-for="link in menuLinks"
            :key="link.to"
            :to="link.to"
            :class="[
              'flex h-12 w-full items-center gap-3 rounded-xl border px-3.5 text-[14px] transition',
              route.path === link.to && !(link.to === '/profile' && isSettingsOpen)
                ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] font-medium text-accent'
                : 'border-transparent text-soft hover:bg-[var(--rg-surface-2)] hover:text-[var(--rg-text)]',
            ]"
            @click="link.to === '/profile' ? handleProfile() : closeMenu()"
          >
            <component
              :is="link.icon"
              :class="['h-[18px] w-[18px]', route.path === link.to ? 'text-current' : 'text-hint']"
            />
            <span>{{ link.label }}</span>
          </RouterLink>

          <button
            type="button"
            :class="[
              'flex h-12 w-full items-center gap-3 rounded-xl border px-3.5 text-left text-[14px] transition',
              route.path === '/profile' && isSettingsOpen
                ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] font-medium text-accent'
                : 'border-transparent text-soft hover:bg-[var(--rg-surface-2)] hover:text-[var(--rg-text)]',
            ]"
            @click="handleSettings"
          >
            <SettingsIcon class="h-[18px] w-[18px] text-hint" />
            <span>Настройки</span>
          </button>
        </nav>

        <div class="mt-auto border-t border-[var(--rg-border)] pt-3">
          <button
            v-if="isAuthenticated"
            type="button"
            class="flex h-12 w-full items-center gap-3 rounded-xl px-3.5 text-left text-[14px] text-[#ff9e9e] transition hover:bg-[#ff9e9e14]"
            @click="handleLogout"
          >
            <LogoutIcon class="h-[18px] w-[18px] text-[#ff9e9e]" />
            <span>Выйти</span>
          </button>
        </div>
      </aside>
    </div>
  </template>
</template>
