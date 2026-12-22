<script setup>
import { computed, ref } from 'vue'
import { RouterLink } from 'vue-router'
import AppTabs from '../components/shared/AppTabs.vue'
import AppEmptyState from '../components/shared/AppEmptyState.vue'
import {
  freeChapters as freeData,
  paidChapters as paidData,
  systemNotifications as systemData,
} from '../mocks/notificationsData'

const activeTab = ref('free')
const freeChapters = ref(freeData.map((item) => ({ ...item })))
const paidChapters = ref(paidData.map((item) => ({ ...item })))
const systemNotifications = ref(systemData.map((item) => ({ ...item })))

const unread = computed(() => ({
  free: freeChapters.value.filter((item) => !item.isRead),
  paid: paidChapters.value.filter((item) => !item.isRead),
  system: systemNotifications.value.filter((item) => !item.isRead),
}))

const tabs = computed(() => [
  { key: 'free', label: 'Бесплатные главы', count: unread.value.free.length },
  { key: 'paid', label: 'Платные', count: unread.value.paid.length },
  { key: 'system', label: 'Системные', count: unread.value.system.length },
])
const items = computed(() => unread.value[activeTab.value])
const listRef = computed(() =>
  activeTab.value === 'free'
    ? freeChapters
    : activeTab.value === 'paid'
      ? paidChapters
      : systemNotifications,
)
const emptyText = computed(
  () =>
    ({
      free: 'Нет новых уведомлений о бесплатных главах.',
      paid: 'Нет новых уведомлений о платных главах.',
      system: 'Нет системных уведомлений.',
    })[activeTab.value],
)

const markAsRead = (event, id) => {
  event.preventDefault()
  event.stopPropagation()
  const item = listRef.value.value.find((entry) => entry.id === id)
  if (item) item.isRead = true
}
const chapterLink = (item) => `/novel/${item.novelId}/chapter/${item.novelId}-c1`
</script>

<template>
  <div class="space-y-5">
    <div>
      <h1 class="text-[26px] font-medium tracking-tight text-[var(--rg-text)] sm:text-[30px]">
        Уведомления
      </h1>
      <p class="mt-1 text-[11px] text-muted sm:text-xs">
        {{ items.length }} новых уведомлений в выбранной вкладке
      </p>
    </div>

    <div class="glass-panel space-y-5 p-4 sm:p-5">
      <AppTabs v-model:model-value="activeTab" :tabs="tabs" />
      <AppEmptyState v-if="!items.length" compact>{{ emptyText }}</AppEmptyState>
      <div v-else class="space-y-2.5">
        <div
          v-for="item in items"
          :key="item.id"
          class="glass-row group flex items-start gap-3 p-3.5 sm:p-4"
        >
          <span class="mt-1.5 h-2 w-2 shrink-0 rounded-full bg-[var(--rg-lime)]" />
          <div class="min-w-0 flex-1">
            <template v-if="activeTab === 'system'">
              <p class="text-[13px] font-medium text-[var(--rg-text)]">{{ item.title }}</p>
              <p class="mt-1 text-xs leading-relaxed text-muted">{{ item.text }}</p>
            </template>
            <RouterLink v-else :to="chapterLink(item)" class="block">
              <p class="truncate text-[13px] font-medium text-[var(--rg-text)]">
                {{ item.novelTitle }}
              </p>
              <p class="mt-1 text-[11px] text-muted">{{ item.chapter }}</p>
            </RouterLink>
          </div>
          <span
            v-if="activeTab === 'paid'"
            class="shrink-0 rounded-full border border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] px-2 py-1 text-[10px] leading-none text-accent"
          >
            {{ item.price }}
          </span>
          <span class="hidden shrink-0 text-[10px] text-hint sm:block">{{ item.timeAgo }}</span>
          <button
            type="button"
            title="Отметить прочитанным"
            class="rg-icon-button h-8 w-8 shrink-0 opacity-60 group-hover:opacity-100"
            @click="markAsRead($event, item.id)"
          >
            <svg class="h-3.5 w-3.5" viewBox="0 0 24 24" fill="none">
              <path
                d="M5 13l4 4L19 7"
                stroke="currentColor"
                stroke-width="2.2"
                stroke-linecap="round"
                stroke-linejoin="round"
              />
            </svg>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
