<script setup>
import NovelGridCard from '../cards/NovelGridCard.vue'

defineProps({
  novels: { type: Array, default: () => [] },
})
</script>

<template>
  <div class="novel-grid min-[1440px]:px-9">
    <NovelGridCard v-for="item in novels" :key="item.id" :novel="item" />
  </div>
</template>
