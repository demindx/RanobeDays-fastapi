<script setup>
import { computed } from 'vue'
import NovelGridCard from '../cards/NovelGridCard.vue'
import { useBookmarks } from '../../composables/useBookmarks'

const props = defineProps({
  novels: { type: Array, default: () => [] },
})
const { allItems } = useBookmarks()
const items = computed(() =>
  props.novels.map((novel) => ({
    ...novel,
    bookmarkName:
      allItems.value.find((item) => String(item.novelId) === String(novel.id))?.bookmarkName || '',
  })),
)
</script>

<template>
  <div class="novel-grid min-[1440px]:px-9">
    <NovelGridCard
      v-for="item in items"
      :key="item.id"
      :novel="item"
      :bookmark-name="item.bookmarkName"
    />
  </div>
</template>
