<script setup>
import { computed, ref } from 'vue'
import { RouterLink, useRoute, useRouter } from 'vue-router'
import Icon from '../icons/Icon.vue'
import NavCatalogIcon from '../icons/NavCatalogIcon.vue'
import NavBookmarkIcon from '../icons/NavBookmarkIcon.vue'
import NotificationBellIcon from '../icons/NotificationBellIcon.vue'
import NavMenuIcon from '../icons/NavMenuIcon.vue'
import CloseIcon from '../icons/CloseIcon.vue'
import SettingsIcon from '../icons/SettingsIcon.vue'
import LogoutIcon from '../icons/LogoutIcon.vue'
import AppButton from '../shared/AppButton.vue'
import { useTheme } from '../../composables/useTheme'
import { useAuth } from '../../composables/useAuth'
import { useProfile } from '../../composables/useProfile'
import { navLinks } from '../../constants/navigation'

const route = useRoute()
const router = useRouter()
const isMenuOpen = ref(false)
const { isDark, toggleTheme } = useTheme()
const { isAuthenticated, isAuthModalOpen, user, logout } = useAuth()
const { openSettings } = useProfile()

const visible = computed(() => route.name !== 'chapter')
const mainLinks = navLinks
  .filter((link) => link.to !== '/')
  .map((link) => ({
    ...link,
    icon: link.to === '/catalog' ? NavCatalogIcon : NavBookmarkIcon,
  }))

const closeMenu = () => {
  isMenuOpen.value = false
}
const handleLogout = () => {
  logout()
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
          'glass-sheet absolute right-0 top-0 flex h-full w-[86%] max-w-[312px] flex-col rounded-l-[24px] rounded-r-none p-5 transition-transform duration-200',
          isMenuOpen ? 'translate-x-0' : 'translate-x-full',
        ]"
      >
        <div class="mb-5 flex items-center justify-end">
          <button
            type="button"
            aria-label="Закрыть меню"
            class="rg-icon-button h-9 w-9 rounded-full"
            @click="closeMenu"
          >
            <CloseIcon class="h-4 w-4" />
          </button>
        </div>

        <div v-if="isAuthenticated" class="mb-4">
          <RouterLink
            to="/profile"
            class="glass-row flex items-center gap-3 p-3 transition hover:bg-[var(--rg-surface-2)]"
            @click="closeMenu"
          >
            <div
              class="flex h-10 w-10 items-center justify-center overflow-hidden rounded-full border border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-sm font-medium text-accent"
            >
              <img
                v-if="user?.avatarUrl"
                :src="user.avatarUrl"
                alt=""
                class="h-full w-full object-cover"
              />
              <span v-else>{{ (user?.login || 'U').slice(0, 1).toUpperCase() }}</span>
            </div>
            <div class="min-w-0">
              <p class="truncate text-sm font-medium text-[var(--rg-text)]">
                {{ user?.login || 'Профиль' }}
              </p>
              <p class="mt-0.5 truncate text-[11px] text-hint">{{ user?.email || 'Профиль' }}</p>
            </div>
          </RouterLink>
        </div>

        <AppButton v-else variant="primary" block class="mb-4 h-11" @click="openAuthFromMenu">
          Войти
        </AppButton>

        <div class="flex flex-col gap-1">
          <RouterLink
            v-for="link in navLinks"
            :key="link.to"
            :to="link.to"
            class="flex w-full items-center gap-3 rounded-2xl px-3 py-3 text-[13px] text-soft transition hover:bg-[var(--rg-surface-2)] hover:text-[var(--rg-text)]"
            @click="closeMenu"
          >
            <Icon v-if="link.to === '/'" class="h-4 w-auto" />
            <NavCatalogIcon
              v-else-if="link.to === '/catalog'"
              class="h-[18px] w-[18px] text-hint"
            />
            <NavBookmarkIcon v-else class="h-[18px] w-[18px] text-hint" />
            <span>{{ link.label }}</span>
          </RouterLink>
          <RouterLink
            to="/notifications"
            class="flex w-full items-center gap-3 rounded-2xl px-3 py-3 text-[13px] text-soft transition hover:bg-[var(--rg-surface-2)] hover:text-[var(--rg-text)]"
            @click="closeMenu"
          >
            <NotificationBellIcon class="h-[18px] w-[18px] text-hint" />
            <span>Уведомления</span>
          </RouterLink>
          <RouterLink
            to="/profile"
            class="flex w-full items-center gap-3 rounded-2xl px-3 py-3 text-[13px] text-soft transition hover:bg-[var(--rg-surface-2)] hover:text-[var(--rg-text)]"
            @click="closeMenu"
          >
            <SettingsIcon class="h-[18px] w-[18px] text-hint" />
            <span>Профиль</span>
          </RouterLink>
          <button
            type="button"
            class="flex w-full items-center gap-3 rounded-2xl px-3 py-3 text-left text-[13px] text-soft transition hover:bg-[var(--rg-surface-2)] hover:text-[var(--rg-text)]"
            @click="handleSettings"
          >
            <SettingsIcon class="h-[18px] w-[18px] text-hint" />
            <span>Настройки</span>
          </button>
        </div>

        <div class="mt-auto border-t border-[var(--rg-border)] pt-3">
          <button
            type="button"
            class="flex w-full items-center gap-3 rounded-2xl px-3 py-3 text-[13px] text-soft transition hover:bg-[var(--rg-surface-2)] hover:text-[var(--rg-text)]"
            @click="toggleTheme"
          >
            <SettingsIcon class="h-[18px] w-[18px] text-hint" />
            <span>{{ isDark ? 'Тёмная' : 'Светлая' }} тема</span>
          </button>
          <button
            v-if="isAuthenticated"
            type="button"
            class="flex w-full items-center gap-3 rounded-2xl px-3 py-3 text-[13px] text-[#ff9e9e] transition hover:bg-[#ff9e9e14]"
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
