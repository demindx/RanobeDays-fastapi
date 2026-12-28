<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import { useBookmarks } from '../../composables/useBookmarks'
import NavBookmarkIcon from '../icons/NavBookmarkIcon.vue'
import { countryLabel } from '../../utils/format'

const props = defineProps({
  novels: { type: Array, default: () => [] },
})
const { allItems } = useBookmarks()
const cards = computed(() =>
  props.novels.slice(0, 5).map((novel) => ({
    ...novel,
    bookmarkName:
      allItems.value.find((item) => String(item.novelId) === String(novel.id))?.bookmarkName || '',
    href: novel.href && novel.href !== '#' ? novel.href : `/novel/${novel.id}`,
  })),
)
</script>

<template>
  <div
    class="carousel-track -mx-4 flex snap-x snap-mandatory gap-5 overflow-x-auto px-4 pb-1 sm:-mx-5 sm:px-5 md:hidden"
  >
    <RouterLink
      v-for="novel in cards"
      :key="novel.id"
      :to="novel.href"
      :class="[
        'relative block h-[300px] w-[200px] shrink-0 snap-start overflow-hidden rounded-[20px] border border-[var(--rg-border)] bg-gradient-to-br shadow-[var(--rg-shadow-card)]',
        novel.coverStyle || 'from-lime-300 to-emerald-500',
      ]"
    >
      <img
        v-if="novel.coverUrl"
        :src="novel.coverUrl"
        :alt="novel.title"
        class="absolute inset-0 h-full w-full object-cover"
      />
      <div
        class="pointer-events-none absolute inset-0 bg-gradient-to-tr from-black/20 via-transparent to-white/10"
      />
      <span
        v-if="novel.bookmarkName"
        class="glass-pill absolute left-3 top-3 inline-flex items-center gap-1.5 px-3 py-1.5 text-[10px] font-medium leading-none text-accent"
      >
        <NavBookmarkIcon class="h-3 w-3" />
        {{ novel.bookmarkName }}
      </span>
      <span
        class="glass-pill absolute right-3 top-3 inline-flex items-center px-3 py-1.5 text-[11px] font-medium leading-none text-accent"
      >
        ★ {{ novel.rating ?? '—' }}
      </span>
      <div
        class="absolute inset-x-3 bottom-3 rounded-[14px] border border-white/10 bg-[#141414c7] p-3 backdrop-blur-md"
      >
        <p class="line-clamp-2 text-[14px] font-medium leading-snug text-white">
          {{ novel.title }}
        </p>
        <p class="mt-1.5 truncate text-[11px] text-muted">
          {{ [countryLabel(novel), novel.genre || novel.genres?.[0]].filter(Boolean).join(' · ') }}
        </p>
      </div>
    </RouterLink>
  </div>
</template>
