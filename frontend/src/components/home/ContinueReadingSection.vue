<script setup>
import { useDragScroll } from '../../composables/useDragScroll'
import SectionTitle from '../ui/SectionTitle.vue'
import ContinueTile from '../cards/ContinueTile.vue'
import AppEmptyState from '../shared/AppEmptyState.vue'

const props = defineProps({
  items: { type: Array, default: () => [] },
})
const { trackRef, isDragging, startDrag, handleTrackClickCapture } = useDragScroll()
</script>

<template>
  <section>
    <SectionTitle title="Продолжить чтение" />
    <AppEmptyState v-if="!props.items.length" compact class="mt-4">
      Добавьте новелы в библиотеку, чтобы отслеживать прогресс.
    </AppEmptyState>
    <div
      v-else
      ref="trackRef"
      :class="[
        'carousel-track mt-4 flex gap-3.5 overflow-x-auto pb-1 select-none',
        isDragging ? 'cursor-grabbing' : 'cursor-grab',
      ]"
      @mousedown="startDrag"
      @click.capture="handleTrackClickCapture"
      @dragstart.prevent
    >
      <ContinueTile v-for="item in props.items" :key="item.id" :item="item" />
    </div>
  </section>
</template>
