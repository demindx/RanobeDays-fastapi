<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import HeartIcon from '../icons/HeartIcon.vue'

const props = defineProps({
  comment: { type: Object, required: true },
})

const dateLabel = computed(() => {
  if (!props.comment.date) return ''
  const date = new Date(props.comment.date)
  if (Number.isNaN(date.getTime())) return props.comment.date
  return date
    .toLocaleDateString('ru-RU', { day: 'numeric', month: 'long', year: 'numeric' })
    .replace(' г.', '')
})
</script>

<template>
  <article class="glass-panel p-4 sm:p-6">
    <div class="flex items-start justify-between gap-3">
      <RouterLink
        v-if="props.comment.novelId"
        :to="`/novel/${props.comment.novelId}`"
        class="text-[12px] font-medium leading-snug text-accent transition hover:brightness-110 sm:text-[13px]"
      >
        {{ props.comment.novelTitle }}
      </RouterLink>
      <span v-else class="text-[12px] font-medium leading-snug text-accent sm:text-[13px]">
        {{ props.comment.novelTitle }}
      </span>
      <span class="shrink-0 text-[10px] text-hint sm:text-[11px]">{{ dateLabel }}</span>
    </div>
    <p class="mt-3 text-[12px] leading-relaxed text-soft sm:text-[14px]">
      {{ props.comment.text }}
    </p>
    <div
      class="mt-4 inline-flex h-7 items-center gap-1.5 rounded-full border border-[var(--rg-border)] bg-[var(--rg-surface)] px-3 text-[11px] text-accent sm:h-7 sm:px-3.5 sm:text-[12px]"
    >
      <HeartIcon class="h-3 w-3" />
      <span>{{ props.comment.likes }}</span>
    </div>
  </article>
</template>
