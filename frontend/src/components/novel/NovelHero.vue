<script setup>
import { computed, ref } from 'vue'
import { RouterLink } from 'vue-router'
import NovelCover from '../shared/NovelCover.vue'
import AppChip from '../shared/AppChip.vue'
import NavBookmarkIcon from '../icons/NavBookmarkIcon.vue'

const props = defineProps({
  novel: { type: Object, required: true },
  readHref: { type: String, default: '' },
  ctaLabel: { type: String, default: 'Читать' },
  bookmarked: { type: Boolean, default: false },
  currentChapter: { type: Number, default: 0 },
  totalChapters: { type: Number, default: 0 },
})
const emit = defineEmits(['toggle-bookmark'])

const expanded = ref(false)
const copied = ref(false)

const badgeChips = computed(() =>
  [props.novel.status, props.novel.ageRating, props.novel.releaseYear, props.novel.typeLabel]
    .filter(Boolean)
    .map(String),
)
const allChips = computed(() => [...(props.novel.genres || []), ...(props.novel.tags || [])])
const progress = computed(() =>
  Math.max(0, Math.min(100, Number(props.novel.readingProgress || 0))),
)
const progressLabel = computed(() => {
  const current = props.currentChapter || Math.min(props.totalChapters || 0, 1)
  if (!props.totalChapters && !current) return ''
  return `Глава ${current || 1}${props.totalChapters ? ` из ${props.totalChapters}` : ''}`
})
const votesLabel = computed(() => {
  const votes = Number(props.novel.votes || 0)
  if (!votes) return props.novel.chapters?.length ? `${props.novel.chapters.length} глав` : ''
  return `${new Intl.NumberFormat('ru-RU').format(votes)} ${votes === 1 ? 'оценка' : votes < 5 ? 'оценки' : 'оценок'}`
})

const handleShare = async () => {
  if (typeof window === 'undefined') return
  try {
    await navigator.clipboard?.writeText(window.location.href)
    copied.value = true
    setTimeout(() => {
      copied.value = false
    }, 1500)
  } catch {
    copied.value = false
  }
}
</script>

<template>
  <section class="glass-panel relative overflow-hidden p-4 sm:p-6 lg:p-7">
    <div
      class="pointer-events-none absolute -right-24 -top-36 h-[420px] w-[420px] rounded-full bg-[var(--rg-glow)] blur-3xl"
    />
    <div
      class="pointer-events-none absolute -bottom-32 -left-24 h-64 w-64 rounded-full bg-[var(--rg-glow-soft)] blur-3xl"
    />
    <div
      class="relative grid grid-cols-[100px_minmax(0,1fr)] gap-3 sm:grid-cols-[140px_minmax(0,1fr)] sm:gap-6 lg:grid-cols-[220px_minmax(0,1fr)] lg:gap-9"
    >
      <div class="w-full">
        <div class="relative">
          <NovelCover
            :cover-url="novel.coverUrl"
            :cover-style="novel.coverStyle"
            :title="novel.title"
            rounded-class="rounded-2xl shadow-[0_16px_36px_rgba(0,0,0,0.35)]"
          />
          <span
            v-if="novel.isHit"
            class="glass-pill absolute left-2.5 top-2.5 px-2.5 py-1 text-[10px] font-medium leading-none text-accent"
          >
            Хит
          </span>
        </div>

        <div v-if="progressLabel" class="mt-3 hidden sm:block">
          <div class="flex items-center justify-between gap-2 text-[11px] text-muted">
            <span class="truncate">{{ progressLabel }}</span>
            <span class="shrink-0">{{ progress }}%</span>
          </div>
          <div class="mt-2 h-1 overflow-hidden rounded-full bg-[var(--rg-surface-3)]">
            <div
              class="h-full rounded-full bg-[var(--rg-lime)]"
              :style="{ width: `${progress}%` }"
            />
          </div>
        </div>
      </div>

      <div class="relative flex min-w-0 flex-col">
        <div v-if="badgeChips.length" class="flex flex-wrap gap-2">
          <AppChip
            v-for="(chip, idx) in badgeChips"
            :key="chip"
            :label="chip"
            :active="idx === 0"
            size="sm"
          />
        </div>

        <h1
          class="mt-3 text-[24px] font-semibold leading-[1.12] tracking-[-0.01em] text-[var(--rg-text)] sm:text-[32px] lg:text-[38px]"
        >
          {{ novel.title }}
        </h1>
        <p v-if="novel.subtitle" class="mt-2 text-xs text-muted sm:text-[13px]">
          {{ novel.subtitle }}
        </p>

        <div class="mt-3 flex flex-wrap items-center gap-3">
          <span
            class="glass-pill inline-flex h-[26px] items-center gap-1.5 px-3 text-[12px] font-medium leading-none text-accent"
          >
            ★ {{ novel.rating ?? '—' }}
          </span>
          <span v-if="votesLabel" class="text-[11px] text-muted sm:text-xs">{{ votesLabel }}</span>
        </div>

        <div v-if="allChips.length" class="mt-4 flex flex-wrap gap-2">
          <AppChip
            v-for="chip in allChips.slice(0, 9)"
            :key="chip"
            :label="chip"
            :active="(novel.genres || []).includes(chip)"
            :size="'sm'"
            class="sm:h-7 sm:px-3.5 sm:text-[11px]"
          />
        </div>

        <p
          v-if="novel.description"
          :class="[
            'mt-4 max-w-[1040px] text-[12px] leading-relaxed text-soft sm:text-[14px]',
            expanded ? '' : 'line-clamp-3',
          ]"
        >
          {{ novel.description }}
        </p>
        <button
          v-if="novel.description"
          type="button"
          class="mt-2 cursor-pointer text-left text-[12px] text-accent transition hover:brightness-110"
          @click="expanded = !expanded"
        >
          {{ expanded ? 'Свернуть' : 'Читать далее' }}
        </button>

        <div class="mt-5 hidden flex-wrap items-center gap-2.5 sm:flex lg:mt-6 lg:gap-3">
          <RouterLink
            :to="readHref || `/novel/${novel.id}`"
            class="glass-primary inline-flex h-12 w-[250px] items-center justify-center rounded-xl px-6 text-[13px] font-medium transition hover:brightness-105 active:scale-[0.98] sm:text-[15px]"
          >
            {{ ctaLabel }}
          </RouterLink>
          <button
            type="button"
            :class="[
              'inline-flex h-12 w-[170px] items-center justify-center gap-2 rounded-xl border px-4 text-[13px] backdrop-blur-md transition active:scale-[0.98] sm:text-[14px]',
              props.bookmarked
                ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-accent'
                : 'border-[var(--rg-border)] bg-[var(--rg-surface)] text-soft hover:border-[var(--rg-border-2)] hover:bg-[var(--rg-surface-2)]',
            ]"
            @click="emit('toggle-bookmark')"
          >
            <NavBookmarkIcon class="h-4 w-4" />
            <span>{{ props.bookmarked ? 'В закладках' : 'В закладки' }}</span>
          </button>
          <button
            type="button"
            aria-label="Поделиться"
            title="Поделиться"
            class="rg-icon-button h-12 w-12 shrink-0 rounded-xl"
            @click="handleShare"
          >
            <svg class="h-4 w-4" viewBox="0 0 24 24" fill="none">
              <path
                d="M12 16V4m0 0L8 8m4-4 4 4M5 14v4a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-4"
                stroke="currentColor"
                stroke-width="1.7"
                stroke-linecap="round"
                stroke-linejoin="round"
              />
            </svg>
          </button>
          <button
            type="button"
            aria-label="Дополнительно"
            title="Дополнительно"
            class="rg-icon-button h-12 w-12 shrink-0 rounded-xl"
          >
            <span class="text-lg leading-none">⋯</span>
          </button>
          <span v-if="copied" class="text-[11px] text-accent">Ссылка скопирована</span>
        </div>
      </div>
    </div>

    <div class="relative mt-4 flex items-center gap-2.5 sm:hidden">
      <RouterLink
        :to="readHref || `/novel/${novel.id}`"
        class="glass-primary inline-flex h-12 min-w-0 flex-1 items-center justify-center rounded-xl px-4 text-[13px] font-medium transition hover:brightness-105 active:scale-[0.98]"
      >
        {{ ctaLabel }}
      </RouterLink>
      <button
        type="button"
        :aria-label="props.bookmarked ? 'Убрать из закладок' : 'В закладки'"
        :class="[
          'inline-flex h-12 w-12 shrink-0 items-center justify-center rounded-xl border backdrop-blur-md transition active:scale-[0.98]',
          props.bookmarked
            ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-accent'
            : 'border-[var(--rg-border)] bg-[var(--rg-surface)] text-soft',
        ]"
        @click="emit('toggle-bookmark')"
      >
        <NavBookmarkIcon class="h-4 w-4" />
      </button>
      <button
        type="button"
        aria-label="Поделиться"
        class="rg-icon-button h-12 w-12 shrink-0 rounded-xl"
        @click="handleShare"
      >
        <svg class="h-4 w-4" viewBox="0 0 24 24" fill="none">
          <path
            d="M12 16V4m0 0L8 8m4-4 4 4M5 14v4a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-4"
            stroke="currentColor"
            stroke-width="1.7"
            stroke-linecap="round"
            stroke-linejoin="round"
          />
        </svg>
      </button>
      <button
        type="button"
        aria-label="Дополнительно"
        class="rg-icon-button h-12 w-12 shrink-0 rounded-xl"
      >
        <span class="text-lg leading-none">⋯</span>
      </button>
    </div>

    <div v-if="progressLabel" class="relative mt-3 sm:hidden">
      <div class="flex items-center justify-between gap-2 text-[11px] text-muted">
        <span class="truncate">{{ progressLabel }}</span>
        <span class="shrink-0">{{ progress }}%</span>
      </div>
      <div class="mt-2 h-1 overflow-hidden rounded-full bg-[var(--rg-surface-3)]">
        <div class="h-full rounded-full bg-[var(--rg-lime)]" :style="{ width: `${progress}%` }" />
      </div>
    </div>
  </section>
</template>
