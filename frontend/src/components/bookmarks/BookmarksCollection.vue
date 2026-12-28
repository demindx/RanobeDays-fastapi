<script setup>
import { computed, ref } from 'vue'
import { useBookmarks } from '../../composables/useBookmarks'
import ViewModeToggle from '../shared/ViewModeToggle.vue'
import NovelGridCard from '../cards/NovelGridCard.vue'
import NovelListCard from '../cards/NovelListCard.vue'
import AppEmptyState from '../shared/AppEmptyState.vue'
import { mapBookmarkItem } from '../../utils/mapBookmarkItem'

const props = defineProps({
  showViewToggle: { type: Boolean, default: true },
})

const { bookmarks, allItems } = useBookmarks()
const activeFilter = ref('all')
const viewMode = ref('grid')

const filters = computed(() => [
  { id: 'all', label: 'Все', count: allItems.value.length },
  ...bookmarks.value.map((bookmark) => ({
    id: bookmark.id,
    label: bookmark.name,
    count: bookmark.items.length,
  })),
])

const items = computed(() => {
  const list =
    activeFilter.value === 'all'
      ? allItems.value
      : allItems.value.filter((item) => item.bookmarkId === activeFilter.value)
  return list.map(mapBookmarkItem).map((novel, index) => ({
    ...novel,
    bookmarkName: list[index]?.bookmarkName || '',
  }))
})
</script>

<template>
  <div class="space-y-4">
    <div class="flex flex-wrap items-center justify-between gap-3">
      <div class="carousel-track flex min-w-0 gap-2 overflow-x-auto pb-0.5">
        <button
          v-for="filter in filters"
          :key="filter.id"
          type="button"
          :class="[
            'inline-flex h-10 shrink-0 cursor-pointer items-center justify-center rounded-xl border px-4 text-[13px] leading-none backdrop-blur-md transition active:scale-[0.98]',
            activeFilter === filter.id
              ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] font-medium text-accent'
              : 'border-[var(--rg-border)] bg-[var(--rg-surface)] text-soft hover:border-[var(--rg-border-2)] hover:bg-[var(--rg-surface-2)] hover:text-[var(--rg-text)]',
          ]"
          @click="activeFilter = filter.id"
        >
          {{ filter.label }} · {{ filter.count }}
        </button>
      </div>
      <ViewModeToggle
        v-if="props.showViewToggle"
        v-model="viewMode"
        class="hidden sm:inline-flex"
      />
    </div>

    <AppEmptyState v-if="!items.length" compact>В этой папке пока нет новел.</AppEmptyState>
    <div v-else-if="viewMode === 'grid'" class="novel-grid">
      <NovelGridCard
        v-for="item in items"
        :key="`${item.bookmarkName}-${item.id}`"
        :novel="item"
        :bookmark-name="item.bookmarkName"
      />
    </div>
    <div v-else class="catalog-list-grid">
      <NovelListCard v-for="item in items" :key="`${item.bookmarkName}-${item.id}`" :novel="item" />
    </div>
  </div>
</template>
