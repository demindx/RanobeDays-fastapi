<script setup>
import NovelListCard from '../cards/NovelListCard.vue'

defineProps({
  novels: { type: Array, default: () => [] },
})
</script>

<template>
  <div class="catalog-list-grid">
    <NovelListCard v-for="item in novels" :key="item.id" :novel="item" />
  </div>
</template>
