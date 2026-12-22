<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import NovelCover from '../shared/NovelCover.vue'
import AppChip from '../shared/AppChip.vue'

const props = defineProps({
  novel: { type: Object, required: true },
  readHref: { type: String, default: '' },
  ctaLabel: { type: String, default: 'Читать' },
})

const chips = computed(() =>
  [props.novel.status, props.novel.ageRating, props.novel.releaseYear].filter(Boolean).map(String),
)
const metaLine = computed(() =>
  [props.novel.originalLanguage, props.novel.translationLanguage].filter(Boolean).join(' → '),
)
</script>

<template>
  <section class="glass-panel relative overflow-hidden p-5 sm:p-6 lg:p-7">
    <div
      class="pointer-events-none absolute -right-24 -top-36 h-[420px] w-[420px] rounded-full bg-[var(--rg-glow)] blur-3xl"
    />
    <div
      class="pointer-events-none absolute -bottom-32 -left-24 h-64 w-64 rounded-full bg-[var(--rg-glow-soft)] blur-3xl"
    />
    <div
      class="relative grid gap-5 md:grid-cols-[160px_minmax(0,1fr)] lg:grid-cols-[200px_minmax(0,1fr)] lg:gap-12"
    >
      <div class="mx-auto w-[160px] md:mx-0 md:w-full">
        <div class="relative">
          <NovelCover
            :cover-url="novel.coverUrl"
            :cover-style="novel.coverStyle"
            :title="novel.title"
            rounded-class="rounded-2xl shadow-[0_16px_36px_rgba(0,0,0,0.35)]"
          />
          <span
            v-if="novel.status"
            class="glass-pill absolute left-2.5 top-2.5 px-2.5 py-1 text-[10px] font-medium leading-none text-accent"
          >
            {{ novel.status }}
          </span>
        </div>
      </div>

      <div class="relative flex min-w-0 flex-col">
        <div v-if="chips.length" class="flex flex-wrap gap-2">
          <AppChip
            v-for="(chip, idx) in chips"
            :key="chip"
            :label="chip"
            :active="idx === 0"
            size="sm"
          />
        </div>
        <h1
          class="mt-3 text-[26px] font-medium leading-[1.12] tracking-[-0.01em] text-[var(--rg-text)] sm:text-[32px] lg:text-[36px]"
        >
          {{ novel.title }}
        </h1>
        <p v-if="metaLine" class="mt-2 text-xs text-muted sm:text-[13px]">{{ metaLine }}</p>

        <div class="mt-3 flex flex-wrap items-center gap-3">
          <span
            class="glass-pill inline-flex h-[26px] items-center gap-1.5 px-3 text-[12px] font-medium leading-none text-accent"
          >
            ★ {{ novel.rating ?? '—' }}
          </span>
          <span class="text-[11px] text-muted sm:text-xs">
            {{ novel.chapters?.length || 0 }} глав
            <template v-if="novel.releaseYear"> · {{ novel.releaseYear }}</template>
          </span>
        </div>

        <div v-if="novel.genres?.length || novel.tags?.length" class="mt-4 flex flex-wrap gap-2">
          <AppChip
            v-for="genre in (novel.genres || []).slice(0, 4)"
            :key="`g-${genre}`"
            :label="genre"
            :to="{ path: '/catalog', query: { genres: genre } }"
            active
          />
          <AppChip
            v-for="tag in (novel.tags || []).slice(0, 4)"
            :key="`t-${tag}`"
            :label="tag"
            :to="{ path: '/catalog', query: { tags: tag } }"
          />
        </div>

        <p
          v-if="novel.description"
          class="mt-4 line-clamp-3 max-w-[1040px] text-[13px] leading-relaxed text-soft sm:text-sm"
        >
          {{ novel.description }}
        </p>

        <div class="mt-5 lg:mt-7">
          <RouterLink
            :to="readHref || `/novel/${novel.id}`"
            class="glass-primary inline-flex h-11 items-center justify-center rounded-xl px-6 text-[13px] font-medium transition hover:brightness-105 active:scale-[0.98]"
          >
            {{ ctaLabel }}
          </RouterLink>
        </div>
      </div>
    </div>
  </section>
</template>
