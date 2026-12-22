<script setup>
import AppChip from './AppChip.vue'

defineProps({
  genres: { type: Array, default: () => [] },
  tags: { type: Array, default: () => [] },
})
</script>

<template>
  <div class="space-y-3">
    <div v-if="genres.length" class="flex flex-wrap gap-2">
      <AppChip
        v-for="genre in genres"
        :key="genre"
        :label="genre"
        :to="{ path: '/catalog', query: { genres: genre } }"
        active
      />
    </div>
    <div v-if="tags.length" class="flex flex-wrap gap-2">
      <AppChip
        v-for="tag in tags"
        :key="tag"
        :label="tag"
        :to="{ path: '/catalog', query: { tags: tag } }"
      />
    </div>
  </div>
</template>
