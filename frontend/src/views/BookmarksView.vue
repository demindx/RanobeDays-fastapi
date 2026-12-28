<script setup>
import { computed } from 'vue'
import { useBookmarks } from '../composables/useBookmarks'
import BookmarksCollection from '../components/bookmarks/BookmarksCollection.vue'
import { pluralize } from '../utils/format'

const { bookmarks, allItems } = useBookmarks()
const summary = computed(() => {
  const total = allItems.value.length
  const folders = bookmarks.value.length
  return `${total} ${pluralize(total, ['новелла', 'новеллы', 'новелл'])} · ${folders} ${pluralize(folders, ['папка', 'папки', 'папок'])}`
})
</script>

<template>
  <div class="space-y-4">
    <div>
      <h1 class="text-[26px] font-semibold leading-tight text-[var(--rg-text)] sm:text-[30px]">
        Мои закладки
      </h1>
      <p class="mt-1 text-[11px] text-muted sm:text-xs">{{ summary }}</p>
    </div>
    <BookmarksCollection />
  </div>
</template>
