<script setup>
import SectionTitle from '../ui/SectionTitle.vue'
import AppPanel from '../shared/AppPanel.vue'
import AppEmptyState from '../shared/AppEmptyState.vue'

const props = defineProps({
  comments: { type: Array, default: () => [] },
})
</script>

<template>
  <section class="space-y-4">
    <SectionTitle :title="`Комментарии (${props.comments.length})`" />
    <AppEmptyState v-if="!props.comments.length" compact>Комментариев пока нет.</AppEmptyState>
    <AppPanel v-else class="space-y-3 p-4 sm:p-5">
      <div v-for="comment in props.comments" :key="comment.id" class="glass-row flex gap-3 p-4">
        <div
          class="flex h-9 w-9 shrink-0 items-center justify-center rounded-full border border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-xs font-medium text-accent"
        >
          {{ String(comment.author || '?').slice(0, 1) }}
        </div>
        <div class="min-w-0 flex-1">
          <div class="flex flex-wrap items-center gap-2">
            <p class="text-[13px] font-medium text-[var(--rg-text)]">{{ comment.author }}</p>
            <span class="text-[10px] text-hint">{{ comment.timeAgo }}</span>
          </div>
          <p class="mt-1.5 text-[13px] leading-relaxed text-soft">{{ comment.text }}</p>
        </div>
      </div>
    </AppPanel>
  </section>
</template>
