<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'

const props = defineProps({
  novel: { type: Object, required: true },
})

const href = computed(() =>
  props.novel.href && props.novel.href !== '#' ? props.novel.href : `/novel/${props.novel.id}`,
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
      class="glass-pill absolute right-2.5 top-2.5 inline-flex items-center px-2.5 py-1 text-[11px] font-medium leading-none text-accent"
    >
      ★ {{ props.novel.rating ?? '—' }}
    </span>
    <div
      class="absolute inset-x-2 bottom-2 rounded-2xl border border-white/10 bg-[#141414b3] p-2.5 backdrop-blur-md"
    >
      <p class="line-clamp-2 text-[12px] font-medium leading-tight text-white">
        {{ props.novel.title }}
      </p>
      <p
        v-if="props.novel.genre || props.novel.releaseYear"
        class="mt-1 truncate text-[10px] text-muted"
      >
        {{
          [props.novel.genre || props.novel.genres?.[0], props.novel.releaseYear]
            .filter(Boolean)
            .join(' · ')
        }}
      </p>
    </div>
  </RouterLink>
</template>
