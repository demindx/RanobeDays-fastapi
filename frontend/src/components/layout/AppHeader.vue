<script setup>
import { computed } from 'vue'
import { RouterLink, useRoute } from 'vue-router'
import Icon from '../icons/Icon.vue'
import NavBookmarkIcon from '../icons/NavBookmarkIcon.vue'
import NotificationBellIcon from '../icons/NotificationBellIcon.vue'
import UserDropdown from './UserDropdown.vue'
import AppButton from '../shared/AppButton.vue'
import AppSearchInput from '../shared/AppSearchInput.vue'
import ThemeToggle from '../shared/ThemeToggle.vue'
import { useAuth } from '../../composables/useAuth'
import { useProfile } from '../../composables/useProfile'
import { navLinks } from '../../constants/navigation'

const route = useRoute()
const { isAuthenticated, user, hasUnreadNotifications, isAuthModalOpen } = useAuth()
const { isSettingsOpen } = useProfile()
const links = navLinks.filter((link) => link.to !== '/bookmarks')
const hideMobileSearch = computed(() => route.name === 'profile' && isSettingsOpen.value)
</script>

<template>
  <header v-if="!hideMobileSearch" class="px-4 pb-2 pt-3 md:hidden sm:px-5">
    <AppSearchInput />
  </header>

  <header class="glass-header relative z-40 hidden border-b border-[var(--rg-border)] md:block">
    <div class="mx-auto flex h-16 max-w-[1440px] items-center gap-4 px-5 lg:px-7">
      <div class="flex shrink-0 items-center gap-6">
        <RouterLink to="/" aria-label="RanobeDays — на главную" class="transition hover:opacity-85">
          <Icon class="h-10 w-auto" />
        </RouterLink>
        <nav class="flex items-center gap-5">
          <RouterLink
            v-for="link in links"
            :key="link.to"
            :to="link.to"
            class="text-[13px] text-muted transition hover:text-[var(--rg-text)]"
            exact-active-class="font-medium text-[var(--rg-text)]"
          >
            {{ link.label }}
          </RouterLink>
        </nav>
      </div>

      <div class="flex min-w-0 flex-1 justify-center px-2">
        <div class="w-full max-w-[440px]"><AppSearchInput /></div>
      </div>

      <div class="flex shrink-0 items-center gap-2.5">
        <ThemeToggle />
        <template v-if="isAuthenticated">
          <RouterLink
            to="/bookmarks"
            class="inline-flex h-9 items-center gap-2 rounded-xl border border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] px-3.5 text-[13px] text-accent backdrop-blur-md transition hover:bg-[var(--rg-surface-2)]"
          >
            <NavBookmarkIcon class="h-4 w-4" />
            <span>Закладки</span>
          </RouterLink>
          <RouterLink
            to="/notifications"
            aria-label="Уведомления"
            class="relative inline-flex h-9 w-9 items-center justify-center rounded-xl border border-[var(--rg-border)] bg-[var(--rg-surface)] text-soft backdrop-blur-md transition hover:border-[var(--rg-border-2)] hover:bg-[var(--rg-surface-2)]"
          >
            <NotificationBellIcon class="h-4 w-4" />
            <span
              v-if="hasUnreadNotifications"
              class="absolute right-1.5 top-1.5 h-2 w-2 rounded-full bg-[var(--rg-lime)]"
            />
          </RouterLink>
          <UserDropdown :user="user" />
        </template>
        <AppButton v-else variant="primary" size="sm" @click="isAuthModalOpen = true">
          Войти
        </AppButton>
      </div>
    </div>
  </header>
</template>
