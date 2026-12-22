<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import AppChip from '../shared/AppChip.vue'

const props = defineProps({
  novel: { type: Object, required: true },
})

const href = computed(() =>
  props.novel.href && props.novel.href !== '#' ? props.novel.href : `/novel/${props.novel.id}`,
)
const meta = computed(() =>
  [props.novel.genres?.[0] || props.novel.genre, props.novel.releaseYear, props.novel.status]
    .filter(Boolean)
    .join(' · '),
)
const labels = computed(() => [
  ...(props.novel.genres || []).slice(0, 2),
  ...(props.novel.tags || []).slice(0, 4),
])
</script>

<template>
  <RouterLink :to="href" class="glass-row glass-interactive flex gap-3 p-3 sm:gap-4 sm:p-4">
    <div
      :class="[
        'relative aspect-[2/3] w-14 shrink-0 self-start overflow-hidden rounded-xl bg-gradient-to-br sm:w-16',
        props.novel.coverStyle || 'from-lime-300 to-emerald-500',
      ]"
    >
      <img
        v-if="props.novel.coverUrl"
        :src="props.novel.coverUrl"
        :alt="props.novel.title"
        loading="lazy"
        class="absolute inset-0 h-full w-full object-cover"
      />
    </div>
    <div class="min-w-0 flex-1">
      <div class="flex items-start justify-between gap-3">
        <div class="min-w-0">
          <h3
            class="line-clamp-2 text-[14px] font-medium leading-snug text-[var(--rg-text)] sm:text-[16px]"
          >
            {{ props.novel.title }}
          </h3>
          <p v-if="meta" class="mt-1 truncate text-[11px] text-muted sm:text-xs">{{ meta }}</p>
        </div>
        <AppChip :label="`★ ${props.novel.rating ?? '—'}`" active class="shrink-0" />
      </div>
      <p
        v-if="props.novel.synopsis"
        class="mt-2 hidden line-clamp-2 text-xs leading-relaxed text-soft sm:block"
      >
        {{ props.novel.synopsis }}
      </p>
      <div v-if="labels.length" class="mt-2.5 hidden flex-wrap gap-1.5 md:flex">
        <span
          v-for="label in labels"
          :key="label"
          class="rounded-full border border-[var(--rg-border)] bg-[var(--rg-surface)] px-2.5 py-1 text-[10px] leading-none text-muted"
        >
          {{ label }}
        </span>
      </div>
    </div>
  </RouterLink>
</template>
