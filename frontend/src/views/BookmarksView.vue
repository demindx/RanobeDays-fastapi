<script setup>
import { computed, ref } from 'vue'
import { useBookmarks } from '../composables/useBookmarks'
import SettingsIcon from '../components/icons/SettingsIcon.vue'
import AppButton from '../components/shared/AppButton.vue'
import AppEmptyState from '../components/shared/AppEmptyState.vue'
import AppTabs from '../components/shared/AppTabs.vue'
import ViewModeToggle from '../components/shared/ViewModeToggle.vue'
import NovelGridCard from '../components/cards/NovelGridCard.vue'
import NovelListCard from '../components/cards/NovelListCard.vue'
import BookmarksSettingsModal from '../components/bookmarks/BookmarksSettingsModal.vue'
import { mapBookmarkItem } from '../utils/mapBookmarkItem'

const { bookmarks, activeBookmark, activeBookmarkId, isSettingsOpen, openSettings, closeSettings } =
  useBookmarks()
const viewMode = ref('grid')

const tabs = computed(() =>
  bookmarks.value.map((item) => ({ key: item.id, label: item.name, count: item.items.length })),
)
const items = computed(() => (activeBookmark.value?.items || []).map(mapBookmarkItem))
</script>

<template>
  <div class="space-y-5">
    <div class="flex flex-wrap items-end justify-between gap-4">
      <div>
        <h1 class="text-[26px] font-medium tracking-tight text-[var(--rg-text)] sm:text-[30px]">
          Мои закладки
        </h1>
        <p class="mt-1 text-[11px] text-muted sm:text-xs">
          {{ activeBookmark?.items.length || 0 }} новелл в выбранной папке
        </p>
      </div>
      <div class="flex items-center gap-2.5">
        <ViewModeToggle v-model="viewMode" />
        <AppButton variant="neutral" class="gap-2" @click="openSettings">
          <SettingsIcon /><span class="hidden sm:inline">Настройки</span>
        </AppButton>
      </div>
    </div>

    <div class="glass-panel space-y-5 p-4 sm:p-5">
      <AppTabs v-model:model-value="activeBookmarkId" :tabs="tabs" />
      <AppEmptyState v-if="!bookmarks.length">
        Нет видимых закладок. Включите их в настройках.
        <AppButton variant="primary" size="sm" class="mx-auto mt-3" @click="openSettings"
          >Открыть настройки</AppButton
        >
      </AppEmptyState>
      <template v-else>
        <AppEmptyState v-if="!activeBookmark">Выберите закладку выше.</AppEmptyState>
        <AppEmptyState v-else-if="!activeBookmark.items.length"
          >В этой закладке пока нет новел.</AppEmptyState
        >
        <template v-else>
          <div v-if="viewMode === 'grid'" class="novel-grid">
            <NovelGridCard
              v-for="(item, idx) in items"
              :key="activeBookmark.items[idx]?.id || idx"
              :novel="item"
            />
          </div>
          <div v-else class="space-y-3">
            <NovelListCard
              v-for="(item, idx) in items"
              :key="activeBookmark.items[idx]?.id || idx"
              :novel="item"
            />
          </div>
        </template>
      </template>
    </div>

    <BookmarksSettingsModal :open="isSettingsOpen" @close="closeSettings" />
  </div>
</template>
