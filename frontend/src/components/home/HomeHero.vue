<script setup>
import { computed, nextTick, onBeforeUnmount, ref, watch } from 'vue'
import { RouterLink } from 'vue-router'
import NovelCover from '../shared/NovelCover.vue'
import AppChip from '../shared/AppChip.vue'
import NavBookmarkIcon from '../icons/NavBookmarkIcon.vue'

const props = defineProps({
  novels: { type: Array, default: () => [] },
})

const SWIPE_THRESHOLD = 48
const slides = computed(() => props.novels.slice(0, 5))
const slideCount = computed(() => slides.value.length)
const bufferSlides = computed(() => {
  const list = slides.value
  return list.length > 1 ? [...list, ...list, ...list] : list
})
const virtualIndex = ref(0)
const transitionEnabled = ref(true)
const activeIndex = computed(() => {
  const length = slideCount.value
  if (!length) return 0
  return ((virtualIndex.value % length) + length) % length
})
const bookmarks = ref([])
const viewportRef = ref(null)
const trackRef = ref(null)
const dragging = ref(false)
const dragOffset = ref(0)
const suppressClick = ref(false)

let startX = 0
let startY = 0
let tracking = false
let moved = false
let snapToken = 0
let suppressTimer = null

const settleWithoutTransition = () => {
  const token = ++snapToken
  nextTick(() => {
    if (token !== snapToken) return
    // Commit the jump before re-enabling transition, otherwise the browser
    // animates from the old buffer position and visibly rewinds the carousel.
    if (trackRef.value) void trackRef.value.offsetWidth
    transitionEnabled.value = true
  })
}

const startAt = (logicalIndex = 0) => {
  const length = slideCount.value
  virtualIndex.value = length > 1 ? length + logicalIndex : 0
  settleWithoutTransition()
}

watch(
  slideCount,
  (length, previousLength) => {
    if (!length) {
      virtualIndex.value = 0
      return
    }
    const logical =
      previousLength && previousLength > 0
        ? ((virtualIndex.value % previousLength) + previousLength) % previousLength
        : 0
    transitionEnabled.value = false
    startAt(Math.min(logical, length - 1))
  },
  { immediate: true },
)

const jumpToMiddle = (logicalIndex) => {
  const length = slideCount.value
  if (length <= 1) return
  transitionEnabled.value = false
  virtualIndex.value = length + logicalIndex
  settleWithoutTransition()
}

const rebalance = () => {
  const length = slideCount.value
  if (length <= 1) return
  if (virtualIndex.value < length || virtualIndex.value >= length * 2) {
    jumpToMiddle(activeIndex.value)
  }
}

const normalizeIndex = (index, length) => ((index % length) + length) % length

const moveTo = (nextIndex) => {
  const length = slideCount.value
  if (nextIndex < 0 || nextIndex >= length * 3) {
    jumpToMiddle(normalizeIndex(nextIndex, length))
    return
  }
  virtualIndex.value = nextIndex
}

const goTo = (index) => {
  const length = slideCount.value
  if (length <= 1) return
  const target = normalizeIndex(index, length)
  let delta = target - activeIndex.value
  if (delta > length / 2) delta -= length
  if (delta < -length / 2) delta += length
  moveTo(virtualIndex.value + delta)
}

const goRelative = (delta) => {
  if (slideCount.value <= 1) return
  moveTo(virtualIndex.value + delta)
}

const hrefOf = (novel) => (novel.href && novel.href !== '#' ? novel.href : `/novel/${novel.id}`)
const subtitleOf = (novel) =>
  novel.subtitle || [novel.author, novel.genre, novel.releaseYear].filter(Boolean).join(' · ')
const metaOf = (novel) => {
  const votes = novel.votes ? `${new Intl.NumberFormat('ru-RU').format(novel.votes)} оценок` : ''
  const chapters = novel.chapters ? `${novel.chapters} глав` : novel.chapter || ''
  return [votes, chapters].filter(Boolean).join(' · ')
}
const genresOf = (novel) =>
  novel.genres?.length ? novel.genres.slice(0, 5) : novel.genre ? [novel.genre] : []
const isBookmarked = (novel) => bookmarks.value.includes(novel.id)
const toggleBookmark = (novel) => {
  bookmarks.value = isBookmarked(novel)
    ? bookmarks.value.filter((id) => id !== novel.id)
    : [...bookmarks.value, novel.id]
}

const cleanup = () => {
  window.removeEventListener('pointermove', onMove)
  window.removeEventListener('pointerup', onUp)
  window.removeEventListener('pointercancel', onUp)
}

const onMove = (event) => {
  if (!tracking) return
  const dx = event.clientX - startX
  const dy = event.clientY - startY
  if (!moved) {
    if (Math.abs(dx) < 8 || Math.abs(dx) <= Math.abs(dy)) return
    moved = true
    dragging.value = true
  }
  const width = viewportRef.value?.clientWidth || 400
  dragOffset.value = Math.max(-width, Math.min(width, dx))
}

const onUp = () => {
  if (!tracking) return
  const dx = dragOffset.value
  const wasMoved = moved
  tracking = false
  moved = false
  cleanup()
  if (wasMoved) {
    suppressClick.value = true
    if (suppressTimer !== null) clearTimeout(suppressTimer)
    suppressTimer = setTimeout(() => {
      suppressTimer = null
      suppressClick.value = false
    }, 0)
    if (dx <= -SWIPE_THRESHOLD) goRelative(1)
    else if (dx >= SWIPE_THRESHOLD) goRelative(-1)
  }
  dragOffset.value = 0
  dragging.value = false
}

const onTrackTransitionEnd = (event) => {
  if (event.target !== event.currentTarget || event.propertyName !== 'transform') return
  rebalance()
}

const onDown = (event) => {
  if (event.pointerType === 'mouse' && event.button !== 0) return
  startX = event.clientX
  startY = event.clientY
  tracking = true
  moved = false
  dragOffset.value = 0
  window.addEventListener('pointermove', onMove, { passive: false })
  window.addEventListener('pointerup', onUp)
  window.addEventListener('pointercancel', onUp)
}

const onClickCapture = (event) => {
  if (!suppressClick.value) return
  event.preventDefault()
  event.stopPropagation()
  suppressClick.value = false
}
const onKeydown = (event) => {
  if (event.key === 'ArrowLeft') goRelative(-1)
  if (event.key === 'ArrowRight') goRelative(1)
}
onBeforeUnmount(() => {
  cleanup()
  snapToken += 1
  if (suppressTimer !== null) clearTimeout(suppressTimer)
})
</script>

<template>
  <section
    v-if="slides.length"
    class="glass-panel relative overflow-hidden"
    aria-roledescription="carousel"
    aria-label="Выбор редакции"
    tabindex="0"
    @keydown="onKeydown"
  >
    <div
      class="pointer-events-none absolute -right-24 -top-36 h-[420px] w-[420px] rounded-full bg-[var(--rg-glow)] blur-3xl"
    />
    <div
      class="pointer-events-none absolute -bottom-32 -left-24 h-64 w-64 rounded-full bg-[var(--rg-glow-soft)] blur-3xl"
    />

    <div
      ref="viewportRef"
      :class="[
        'relative touch-pan-y overflow-hidden select-none',
        dragging ? 'cursor-grabbing' : 'cursor-grab',
      ]"
      @pointerdown="onDown"
      @click.capture="onClickCapture"
      @dragstart.prevent
    >
      <div
        ref="trackRef"
        class="flex will-change-transform"
        :class="dragging || !transitionEnabled ? '' : 'transition-transform duration-300 ease-out'"
        :style="{
          transform: `translate3d(calc(${-virtualIndex * 100}% + ${dragOffset}px), 0, 0)`,
        }"
        @transitionend="onTrackTransitionEnd"
      >
        <article
          v-for="(novel, bufferIndex) in bufferSlides"
          :key="`${bufferIndex}-${novel.id}`"
          class="w-full shrink-0 p-5 sm:p-6 lg:p-7"
          :aria-hidden="bufferIndex !== virtualIndex"
          :inert="bufferIndex !== virtualIndex || undefined"
        >
          <div
            class="grid gap-5 md:grid-cols-[160px_minmax(0,1fr)] lg:grid-cols-[200px_minmax(0,1fr)] lg:gap-14"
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
                  class="glass-pill absolute left-2.5 top-2.5 px-2.5 py-1 text-[10px] font-medium leading-none text-accent"
                >
                  Выбор редакции
                </span>
              </div>
            </div>
            <div class="relative flex min-w-0 flex-col">
              <h1
                class="text-[26px] font-medium leading-[1.1] tracking-[-0.01em] text-[var(--rg-text)] sm:text-[32px] lg:text-[36px]"
              >
                {{ novel.title }}
              </h1>
              <p v-if="subtitleOf(novel)" class="mt-2 text-xs text-muted sm:text-[13px]">
                {{ subtitleOf(novel) }}
              </p>
              <div class="mt-3 flex flex-wrap items-center gap-3">
                <span
                  class="glass-pill inline-flex h-[26px] items-center gap-1.5 px-3 text-[12px] font-medium leading-none text-accent"
                >
                  ★ {{ novel.rating ?? '—' }}
                </span>
                <span v-if="metaOf(novel)" class="text-[11px] text-muted sm:text-xs">{{
                  metaOf(novel)
                }}</span>
              </div>
              <div v-if="genresOf(novel).length" class="mt-4 flex flex-wrap gap-2">
                <AppChip
                  v-for="genre in genresOf(novel)"
                  :key="genre"
                  :label="genre"
                  :to="{ path: '/catalog', query: { genres: genre } }"
                  active
                />
              </div>
              <p
                v-if="novel.synopsis"
                class="mt-4 line-clamp-3 max-w-[1040px] text-[13px] leading-relaxed text-soft sm:text-sm"
              >
                {{ novel.synopsis }}
              </p>
              <div class="mt-5 flex flex-wrap items-center gap-3 lg:mt-7">
                <RouterLink
                  :to="hrefOf(novel)"
                  class="glass-primary inline-flex h-11 items-center justify-center rounded-xl px-6 text-[13px] font-medium transition hover:brightness-105 active:scale-[0.98]"
                >
                  Читать сейчас
                </RouterLink>
                <button
                  type="button"
                  :class="[
                    'inline-flex h-11 items-center gap-2 rounded-xl border px-4 text-[13px] backdrop-blur-md transition active:scale-[0.98]',
                    isBookmarked(novel)
                      ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-accent'
                      : 'border-[var(--rg-border)] bg-[var(--rg-surface)] text-soft hover:border-[var(--rg-border-2)] hover:bg-[var(--rg-surface-2)]',
                  ]"
                  @click="toggleBookmark(novel)"
                >
                  <NavBookmarkIcon class="h-4 w-4" />
                  <span>{{ isBookmarked(novel) ? 'В закладках' : 'В закладки' }}</span>
                </button>
              </div>
            </div>
          </div>
        </article>
      </div>
    </div>

    <div
      v-if="slides.length > 1"
      class="relative z-10 flex items-center justify-end gap-2 px-5 pb-5 sm:px-6 sm:pb-6 lg:absolute lg:bottom-6 lg:right-7 lg:p-0"
    >
      <button
        v-for="(novel, index) in slides"
        :key="novel.id"
        type="button"
        :aria-label="`Слайд ${index + 1}: ${novel.title}`"
        :aria-current="index === activeIndex ? 'true' : undefined"
        :class="[
          'h-1.5 rounded-full transition-all duration-200',
          index === activeIndex
            ? 'w-5 bg-[var(--rg-lime)]'
            : 'w-1.5 bg-[var(--rg-border-2)] hover:bg-[var(--rg-text-3)]',
        ]"
        @click="goTo(index)"
      />
    </div>
  </section>
</template>
