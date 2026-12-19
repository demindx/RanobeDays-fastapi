<script setup>
import { RouterLink } from 'vue-router'
import NovelTags from '../shared/NovelTags.vue'

const props = defineProps({
  genres: {
    type: Array,
    default: () => [],
  },
  tags: {
    type: Array,
    default: () => [],
  },
  translators: {
    type: Array,
    default: () => [],
  },
})
</script>

<template>
  <div class="space-y-2">
    <NovelTags :genres="props.genres" :tags="props.tags" :show-labels="true" />

    <div v-if="props.translators.length" class="flex flex-wrap items-center gap-1.5">
      <span class="text-xs font-semibold text-muted">Переводчики:</span>
      <template v-for="t in props.translators" :key="`translator-${t?.id || t}`">
        <RouterLink
          v-if="t?.id"
          :to="'/team/' + t.id"
          class="rounded-full border border-line-strong bg-surface-soft px-2 py-0.5 text-xs text-ink-secondary transition hover:border-line-strong hover:text-ink active:scale-95"
        >
          {{ t.name }}
        </RouterLink>
        <span
          v-else
          class="rounded-full border border-line-strong bg-surface-soft px-2 py-0.5 text-xs text-ink-secondary"
        >
          {{ t }}
        </span>
      </template>
    </div>
  </div>
</template>
