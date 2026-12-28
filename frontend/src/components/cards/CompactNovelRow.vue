<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import NovelCover from '../shared/NovelCover.vue'
import { countryLabel } from '../../utils/format'

const props = defineProps({
  novel: { type: Object, required: true },
})
const href = computed(() =>
  props.novel.href && props.novel.href !== '#' ? props.novel.href : `/novel/${props.novel.id}`,
)
const meta = computed(() =>
  [countryLabel(props.novel), props.novel.genre || props.novel.genres?.[0]]
    .filter(Boolean)
    .join(' · '),
)
</script>

<template>
  <RouterLink :to="href" class="glass-interactive flex items-center gap-4 rounded-2xl p-2.5">
    <div class="w-14 shrink-0 sm:w-[60px]">
      <NovelCover
        :cover-url="props.novel.coverUrl"
        :cover-style="props.novel.coverStyle"
        :title="props.novel.title"
        rounded-class="rounded-xl"
      />
    </div>
    <div class="min-w-0 flex-1">
      <p
        class="line-clamp-2 text-[13px] font-medium leading-snug text-[var(--rg-text)] sm:text-[15px]"
      >
        {{ props.novel.title }}
      </p>
      <p v-if="meta" class="mt-1 truncate text-[11px] text-muted">{{ meta }}</p>
      <p class="mt-1 text-[11px] text-accent">★ {{ props.novel.rating ?? '—' }}</p>
    </div>
  </RouterLink>
</template>
