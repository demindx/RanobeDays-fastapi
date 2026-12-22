<script setup>
import AppChip from '../shared/AppChip.vue'

const props = defineProps({
  genres: { type: Array, default: () => [] },
  selected: { type: Array, default: () => [] },
})
const emit = defineEmits(['toggle', 'clear'])
</script>

<template>
  <div class="carousel-track flex gap-2 overflow-x-auto pb-1 md:flex-wrap md:overflow-visible">
    <AppChip as="button" label="Все" :active="!props.selected.length" @click="emit('clear')" />
    <AppChip
      v-for="genre in props.genres"
      :key="genre"
      as="button"
      :label="genre"
      :active="props.selected.includes(genre)"
      @click="emit('toggle', genre)"
    />
  </div>
</template>
