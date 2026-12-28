<script setup>
import { computed, ref } from 'vue'
import { RouterLink } from 'vue-router'
import AppTabs from '../components/shared/AppTabs.vue'
import AppEmptyState from '../components/shared/AppEmptyState.vue'
import { notifications as initialNotifications } from '../mocks/notificationsData'

const items = ref(initialNotifications.map((item) => ({ ...item })))
const activeTab = ref('all')

const unreadCount = computed(() => items.value.filter((item) => !item.isRead).length)
const tabs = computed(() => [
  { key: 'all', label: 'Все' },
  { key: 'unread', label: 'Непрочитанные', count: unreadCount.value },
  { key: 'replies', label: 'Ответы' },
])

const visibleItems = computed(() => {
  if (activeTab.value === 'unread') return items.value.filter((item) => !item.isRead)
  if (activeTab.value === 'replies') return items.value.filter((item) => item.isReply)
  return items.value
})

const markRead = (item) => {
  item.isRead = true
}
const markAllRead = () => {
  items.value.forEach((item) => {
    item.isRead = true
  })
}
</script>

<template>
  <div class="space-y-4">
    <div class="flex flex-wrap items-start justify-between gap-3">
      <div>
        <h1 class="text-[26px] font-semibold leading-tight text-[var(--rg-text)] sm:text-[30px]">
          Уведомления
        </h1>
        <p class="mt-1 text-[11px] text-muted sm:text-xs">{{ unreadCount }} новых уведомления</p>
      </div>
      <button
        type="button"
        class="glass-control inline-flex h-8 cursor-pointer items-center rounded-xl px-3.5 text-[11px] text-soft transition hover:border-[var(--rg-border-2)] hover:text-[var(--rg-text)] disabled:cursor-default disabled:opacity-50 sm:h-9 sm:text-xs"
        :disabled="!unreadCount"
        @click="markAllRead"
      >
        Прочитать все
      </button>
    </div>

    <AppTabs v-model:model-value="activeTab" :tabs="tabs" compact />

    <AppEmptyState v-if="!visibleItems.length" compact>Нет уведомлений.</AppEmptyState>
    <div v-else class="space-y-2.5">
      <component
        :is="item.href ? RouterLink : 'button'"
        v-for="item in visibleItems"
        :key="item.id"
        :to="item.href || undefined"
        :type="!item.href ? 'button' : undefined"
        :class="[
          'group flex min-h-[72px] w-full items-center gap-3 rounded-2xl border p-3 text-left backdrop-blur-md transition sm:p-3.5',
          item.isRead
            ? 'border-[var(--rg-border)] bg-[var(--rg-surface)] hover:border-[var(--rg-border-2)]'
            : 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] hover:bg-[var(--rg-surface-2)]',
        ]"
        @click="markRead(item)"
      >
        <span
          class="flex h-9 w-9 shrink-0 items-center justify-center rounded-full border border-[var(--rg-border)] bg-[var(--rg-surface)] text-[14px] text-accent"
        >
          {{ item.icon }}
        </span>
        <span class="min-w-0 flex-1">
          <span class="block truncate text-[13px] font-medium text-[var(--rg-text)]">
            {{ item.title }}
          </span>
          <span class="mt-1 block truncate text-[10px] text-muted sm:text-[11px]">
            {{ item.description }}
          </span>
          <span class="mt-1 block text-[9px] text-hint sm:text-[10px]">{{ item.timeAgo }}</span>
        </span>
        <span
          v-if="!item.isRead"
          class="h-2 w-2 shrink-0 self-start rounded-full bg-[var(--rg-lime)]"
        />
      </component>
    </div>
  </div>
</template>
