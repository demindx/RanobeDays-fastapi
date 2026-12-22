<script setup>
import { computed } from 'vue'
import SectionTitle from '../ui/SectionTitle.vue'
import CompactNovelRow from '../cards/CompactNovelRow.vue'
import AppEmptyState from '../shared/AppEmptyState.vue'

const props = defineProps({
  novels: { type: Array, default: () => [] },
})
const sorted = computed(() =>
  [...props.novels].sort((a, b) => Number(b.rating || 0) - Number(a.rating || 0)).slice(0, 5),
)
</script>

<template>
  <section>
    <SectionTitle title="Популярное за неделю" />
    <AppEmptyState v-if="!sorted.length" compact class="mt-4">
      Популярных новелл пока нет.
    </AppEmptyState>
    <div v-else class="glass-panel mt-4 flex flex-col gap-0.5 p-2.5">
      <CompactNovelRow v-for="novel in sorted" :key="novel.id" :novel="novel" />
    </div>
  </section>
</template>
