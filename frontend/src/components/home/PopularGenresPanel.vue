<script setup>
import SectionTitle from '../ui/SectionTitle.vue'
import AppChip from '../shared/AppChip.vue'

defineProps({
  genres: { type: Array, default: () => [] },
})
</script>

<template>
  <section v-if="genres.length">
    <SectionTitle title="Популярные жанры" />
    <div class="glass-panel mt-4 flex flex-wrap gap-2 p-4">
      <AppChip
        v-for="genre in genres"
        :key="genre"
        :label="genre"
        :to="{ path: '/catalog', query: { genres: genre } }"
      />
    </div>
  </section>
</template>
