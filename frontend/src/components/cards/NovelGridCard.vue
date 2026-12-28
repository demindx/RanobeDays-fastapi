<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import NavBookmarkIcon from '../icons/NavBookmarkIcon.vue'
import { countryLabel } from '../../utils/format'

const props = defineProps({
  novel: { type: Object, required: true },
  bookmarkName: { type: String, default: '' },
})

const href = computed(() =>
  props.novel.href && props.novel.href !== '#' ? props.novel.href : `/novel/${props.novel.id}`,
)
const meta = computed(
  () =>
    countryLabel(props.novel) ||
    [props.novel.genre || props.novel.genres?.[0], props.novel.releaseYear]
      .filter(Boolean)
      .join(' · '),
)
</script>

<template>
  <RouterLink
    :to="href"
    :class="[
      'group relative block aspect-[2/3] w-full overflow-hidden rounded-[20px] border border-[var(--rg-border)] bg-gradient-to-br shadow-[var(--rg-shadow-card)] transition duration-200 hover:-translate-y-0.5 hover:border-[var(--rg-border-2)]',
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
    <div
      class="pointer-events-none absolute inset-0 bg-gradient-to-tr from-black/15 via-transparent to-white/10"
    />
    <span
      v-if="props.bookmarkName || props.novel.bookmarkName"
      class="glass-pill absolute left-2.5 top-2.5 inline-flex items-center gap-1.5 px-2.5 py-1 text-[10px] font-medium leading-none text-accent"
    >
      <NavBookmarkIcon class="h-3 w-3" />
      {{ props.bookmarkName || props.novel.bookmarkName }}
    </span>
    <span
      class="glass-pill absolute right-2.5 top-2.5 inline-flex items-center px-2.5 py-1 text-[10px] font-medium leading-none text-accent"
    >
      ★ {{ props.novel.rating ?? '—' }}
    </span>
    <div
      class="absolute inset-x-2 bottom-2 rounded-[14px] border border-white/10 bg-[#141414b3] p-2.5 backdrop-blur-md"
    >
      <p class="line-clamp-2 text-[11px] font-medium leading-snug text-white">
        {{ props.novel.title }}
      </p>
      <p v-if="meta" class="mt-1 truncate text-[9px] text-muted">
        {{ meta }}
      </p>
    </div>
  </RouterLink>
</template>
