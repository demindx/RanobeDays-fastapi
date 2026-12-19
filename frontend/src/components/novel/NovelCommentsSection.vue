<script setup>
import AppEmptyState from '../shared/AppEmptyState.vue'
import AppPanel from '../shared/AppPanel.vue'

const props = defineProps({
  comments: {
    type: Array,
    default: () => [],
  },
})
</script>

<template>
  <AppPanel as="section" class="rounded-2xl space-y-3">
    <h3 class="text-base font-semibold text-ink">Комментарии</h3>

    <AppEmptyState v-if="!props.comments.length" compact> Комментариев пока нет. </AppEmptyState>

    <div v-else class="space-y-2">
      <div
        v-for="comment in props.comments"
        :key="comment.id"
        class="rounded-xl border border-line/70 bg-surface-soft/50 p-3"
      >
        <div class="flex items-center justify-between gap-2">
          <p class="text-sm font-semibold text-ink-secondary">{{ comment.author }}</p>
          <span class="text-xs text-muted-soft">{{ comment.timeAgo }}</span>
        </div>
        <p class="mt-1 text-sm text-ink-secondary">{{ comment.text }}</p>
      </div>
    </div>
  </AppPanel>
</template>
