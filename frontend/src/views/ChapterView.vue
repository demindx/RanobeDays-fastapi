<script setup>
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useRouter } from 'vue-router'
import { useChapter } from '../composables/useChapter'
import { useChapterSettings } from '../composables/useChapterSettings'
import { fetchNovelById } from '../api/novels'
import { mapNovel } from '../api/mapper'
import ChapterContent from '../components/chapter/ChapterContent.vue'
import ChapterSettingsPanel from '../components/chapter/ChapterSettingsPanel.vue'
import AppSelect from '../components/shared/AppSelect.vue'
import AppButton from '../components/shared/AppButton.vue'

const router = useRouter()
const {
  novelId,
  chapterId,
  chapter,
  chapterOptions,
  hasPrev,
  hasNext,
  prevChapterId,
  nextChapterId,
  loading,
  error,
} = useChapter()
const { settings, currentBg } = useChapterSettings()

const isSettingsOpen = ref(false)
const readProgress = ref(0)
const novelTitle = ref('')

watch(
  novelId,
  async (id) => {
    novelTitle.value = ''
    if (!id) return
    try {
      novelTitle.value = mapNovel(await fetchNovelById(id))?.title || ''
    } catch {
      novelTitle.value = ''
    }
  },
  { immediate: true },
)

const textColor = computed(() => currentBg()?.text || '#e4e4e7')
const bgColor = computed(() => currentBg()?.bg || '#0f0f11')
const isDarkBg = computed(() => settings.value.bgColor === 'dark')

const viewStyle = computed(() => {
  const base = { backgroundColor: bgColor.value, color: textColor.value }
  if (isDarkBg.value) return base
  const muted = `color-mix(in srgb, ${textColor.value} 72%, transparent)`
  const hint = `color-mix(in srgb, ${textColor.value} 52%, transparent)`
  return {
    ...base,
    '--rg-text': textColor.value,
    '--rg-text-2': muted,
    '--rg-text-3': muted,
    '--rg-hint': hint,
    '--rg-accent': '#3f6212',
    '--rg-surface': 'rgba(24,24,27,0.04)',
    '--rg-surface-2': 'rgba(24,24,27,0.07)',
    '--rg-surface-3': 'rgba(24,24,27,0.12)',
    '--rg-frost-tint': 'rgba(255,255,255,0.55)',
    '--rg-frost-tint-strong': 'rgba(255,255,255,0.72)',
    '--rg-frost-hover': 'rgba(255,255,255,0.85)',
    '--rg-border': 'rgba(24,24,27,0.12)',
    '--rg-border-2': 'rgba(24,24,27,0.18)',
    '--rg-active-bg': 'rgba(132,204,22,0.12)',
    '--rg-active-border': 'rgba(101,163,13,0.45)',
    '--rg-header': 'rgba(255,255,255,0.7)',
  }
})

const goTo = (id) => router.push(`/novel/${novelId.value}/chapter/${id}`)
const goPrev = () => {
  if (hasPrev.value) router.push(`/novel/${novelId.value}/chapter/${prevChapterId.value}`)
}
const goNext = () => {
  if (hasNext.value) router.push(`/novel/${novelId.value}/chapter/${nextChapterId.value}`)
}
const onKeydown = (event) => {
  if (event.key === 'ArrowLeft') goPrev()
  if (event.key === 'ArrowRight') goNext()
}
const onScroll = () => {
  const max = document.documentElement.scrollHeight - window.innerHeight
  readProgress.value = max > 0 ? Math.min((window.scrollY / max) * 100, 100) : 0
}

const prevLabel = computed(() => {
  const option = chapterOptions.value.find(
    (item) => String(item.value) === String(prevChapterId.value),
  )
  return option?.label || 'Предыдущая'
})
const nextLabel = computed(() => {
  const option = chapterOptions.value.find(
    (item) => String(item.value) === String(nextChapterId.value),
  )
  return option?.label || 'Следующая'
})

onMounted(() => {
  window.addEventListener('keydown', onKeydown)
  window.addEventListener('scroll', onScroll, { passive: true })
})
onBeforeUnmount(() => {
  window.removeEventListener('keydown', onKeydown)
  window.removeEventListener('scroll', onScroll)
})
</script>

<template>
  <div
    class="relative flex min-h-screen flex-col overflow-x-hidden transition-colors duration-300"
    :style="viewStyle"
  >
    <template v-if="isDarkBg">
      <div
        class="pointer-events-none fixed -right-40 -top-52 h-[620px] w-[620px] rounded-full bg-[var(--rg-glow)] blur-3xl"
      />
      <div
        class="pointer-events-none fixed -bottom-48 -left-40 h-[520px] w-[520px] rounded-full bg-[var(--rg-glow-soft)] blur-3xl"
      />
    </template>

    <div class="fixed inset-x-0 top-0 z-40 h-[3px] bg-[var(--rg-surface-2)]">
      <div
        class="h-full bg-[var(--rg-lime)] transition-[width] duration-200"
        :style="{ width: readProgress + '%' }"
      />
    </div>

    <header class="sticky top-0 z-30 px-4 pb-2 pt-3 sm:px-5 lg:px-7">
      <div class="glass-row mx-auto flex h-14 max-w-[1384px] items-center gap-3 px-3 sm:px-4">
        <button
          type="button"
          aria-label="К новелле"
          class="rg-icon-button h-10 w-10 shrink-0"
          @click="router.push(`/novel/${novelId}`)"
        >
          <svg class="h-4 w-4" viewBox="0 0 24 24" fill="none">
            <path
              d="M19 12H5M12 19l-7-7 7-7"
              stroke="currentColor"
              stroke-width="1.8"
              stroke-linecap="round"
              stroke-linejoin="round"
            />
          </svg>
        </button>
        <div class="min-w-0 flex-1">
          <p class="truncate text-[13px] font-medium text-[var(--rg-text)]">
            {{ novelTitle || 'Чтение' }}
          </p>
          <p class="mt-0.5 truncate text-[10px] text-hint">
            Глава {{ chapter?.number || '—'
            }}<template v-if="chapter?.title"> · {{ chapter.title }}</template>
          </p>
        </div>

        <div class="hidden items-center gap-2 md:flex">
          <button
            type="button"
            :disabled="!hasPrev"
            aria-label="Предыдущая глава"
            class="rg-icon-button h-10 w-10 disabled:pointer-events-none disabled:opacity-30"
            @click="goPrev"
          >
            <span class="text-xl leading-none">‹</span>
          </button>
          <div class="w-72">
            <AppSelect
              :model-value="chapterId"
              :options="chapterOptions"
              placeholder="Глава"
              @update:model-value="goTo"
            />
          </div>
          <button
            type="button"
            :disabled="!hasNext"
            aria-label="Следующая глава"
            class="rg-icon-button h-10 w-10 disabled:pointer-events-none disabled:opacity-30"
            @click="goNext"
          >
            <span class="text-xl leading-none">›</span>
          </button>
        </div>

        <div class="flex shrink-0 items-center gap-2">
          <span class="hidden text-xs text-accent sm:inline">{{ Math.round(readProgress) }}%</span>
          <button
            type="button"
            class="glass-control inline-flex h-10 cursor-pointer items-center gap-2 rounded-xl px-3.5 text-xs text-soft transition hover:border-[var(--rg-border-2)] hover:bg-[var(--rg-surface-2)]"
            @click="isSettingsOpen = true"
          >
            <span class="text-sm font-medium">Aa</span>
            <span class="hidden sm:inline">Настройки чтения</span>
          </button>
        </div>
      </div>
    </header>

    <main
      class="relative z-10 mx-auto flex w-full max-w-[1440px] flex-1 items-start gap-5 px-4 pb-12 pt-4 sm:px-5 lg:px-7"
    >
      <button
        v-if="hasPrev"
        type="button"
        aria-label="Предыдущая глава"
        class="glass-panel sticky top-28 hidden h-11 w-11 shrink-0 items-center justify-center rounded-full text-xl text-soft transition hover:border-[var(--rg-border-2)] hover:text-[var(--rg-text)] xl:flex"
        @click="goPrev"
      >
        ‹
      </button>

      <div class="mx-auto min-w-0 flex-1" :style="{ maxWidth: `${settings.contentWidth + 112}px` }">
        <div class="glass-panel overflow-hidden px-5 py-9 sm:px-12 sm:py-12">
          <ChapterContent :chapter="chapter" :loading="loading" :error="error" />
          <div class="mx-auto mt-10 max-w-[920px] border-t border-[var(--rg-border)] pt-6">
            <div class="flex flex-wrap items-center justify-between gap-3">
              <AppButton
                variant="neutral"
                class="h-11 min-w-[150px] justify-center"
                :disabled="!hasPrev"
                @click="goPrev"
                >← {{ prevLabel }}</AppButton
              >
              <span class="text-[11px] text-muted"
                >Глава {{ chapter?.number || '—' }} из {{ chapterOptions.length }}</span
              >
              <AppButton
                variant="primary"
                class="h-11 min-w-[150px] justify-center"
                :disabled="!hasNext"
                @click="goNext"
                >{{ nextLabel }} →</AppButton
              >
            </div>
            <div class="mt-4 md:hidden">
              <AppSelect
                :model-value="chapterId"
                :options="chapterOptions"
                placeholder="Выберите главу"
                @update:model-value="goTo"
              />
            </div>
          </div>
        </div>
      </div>

      <button
        v-if="hasNext"
        type="button"
        aria-label="Следующая глава"
        class="glass-panel sticky top-28 hidden h-11 w-11 shrink-0 items-center justify-center rounded-full text-xl text-soft transition hover:border-[var(--rg-border-2)] hover:text-[var(--rg-text)] xl:flex"
        @click="goNext"
      >
        ›
      </button>
    </main>

    <ChapterSettingsPanel :open="isSettingsOpen" @close="isSettingsOpen = false" />
  </div>
</template>
