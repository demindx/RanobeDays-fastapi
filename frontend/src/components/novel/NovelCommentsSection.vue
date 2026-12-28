<script setup>
import SectionTitle from '../ui/SectionTitle.vue'
import AppPanel from '../shared/AppPanel.vue'
import AppButton from '../shared/AppButton.vue'
import AppEmptyState from '../shared/AppEmptyState.vue'

const props = defineProps({
  comments: { type: Array, default: () => [] },
  count: { type: Number, default: null },
})
</script>

<template>
  <section class="space-y-4">
    <SectionTitle :title="`Комментарии (${props.count ?? props.comments.length})`" />
    <AppEmptyState v-if="!props.comments.length" compact>Комментариев пока нет.</AppEmptyState>
    <AppPanel v-else class="p-4 sm:p-6">
      <div
        v-for="(comment, index) in props.comments"
        :key="comment.id"
        :class="[
          'flex gap-3 sm:gap-4',
          index > 0 ? 'mt-4 border-t border-[var(--rg-border)] pt-4' : '',
        ]"
      >
        <div
          class="flex h-9 w-9 shrink-0 items-center justify-center rounded-full border border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-[13px] font-medium text-accent"
        >
          {{ String(comment.author || '?').slice(0, 1) }}
        </div>
        <div class="min-w-0 flex-1">
          <div class="flex flex-wrap items-center gap-2">
            <p class="text-[13px] font-medium text-[var(--rg-text)]">{{ comment.author }}</p>
            <span class="text-[11px] text-hint">{{ comment.timeAgo }}</span>
          </div>
          <p class="mt-1.5 text-[13px] leading-relaxed text-soft">{{ comment.text }}</p>
        </div>
      </div>
      <div v-if="props.comments.length" class="mt-5 border-t border-[var(--rg-border)] pt-4">
        <AppButton variant="neutral" class="h-9 w-[190px] px-0 text-[12px]">
          Все комментарии
        </AppButton>
      </div>
    </AppPanel>
  </section>
</template>
