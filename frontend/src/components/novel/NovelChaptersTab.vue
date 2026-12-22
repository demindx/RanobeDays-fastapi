<script setup>
import { RouterLink } from 'vue-router'
import SectionTitle from '../ui/SectionTitle.vue'
import AppPanel from '../shared/AppPanel.vue'
import AppEmptyState from '../shared/AppEmptyState.vue'

const props = defineProps({
  chapters: { type: Array, default: () => [] },
  novelId: { type: String, required: true },
})
</script>

<template>
  <div class="space-y-4">
    <SectionTitle :title="`Главы (${props.chapters.length})`" />
    <AppEmptyState v-if="!props.chapters.length" compact>Глав пока нет.</AppEmptyState>
    <AppPanel v-else class="space-y-2.5 p-3 sm:p-4">
      <RouterLink
        v-for="chapter in props.chapters"
        :key="chapter.id"
        :to="`/novel/${props.novelId}/chapter/${chapter.id}`"
        :class="[
          'glass-row glass-interactive flex items-center justify-between gap-3 px-4 py-3',
          chapter.isRead ? 'border-[var(--rg-active-border)]' : '',
        ]"
      >
        <div class="min-w-0">
          <p class="truncate text-[13px] font-medium text-[var(--rg-text)]">
            <span class="mr-2 text-accent">Глава {{ chapter.number }}</span
            >{{ chapter.title }}
          </p>
          <p class="mt-1 text-[10px] text-hint">{{ chapter.publishedAt }}</p>
        </div>
        <span
          :class="[
            'shrink-0 rounded-full border px-2.5 py-1 text-[10px] leading-none',
            chapter.isRead
              ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-accent'
              : 'border-[var(--rg-border)] bg-[var(--rg-surface)] text-muted',
          ]"
        >
          {{ chapter.isRead ? 'Прочитано' : 'Новая' }}
        </span>
      </RouterLink>
    </AppPanel>
  </div>
</template>
