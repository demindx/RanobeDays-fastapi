<script setup>
import { computed } from 'vue'
import { useChapterSettings } from '../../composables/useChapterSettings'
import AppEmptyState from '../shared/AppEmptyState.vue'
import AppLoading from '../shared/AppLoading.vue'

const props = defineProps({
  chapter: { type: Object, default: null },
  novelTitle: { type: String, default: '' },
  loading: { type: Boolean, default: false },
  error: { type: String, default: '' },
})

const { settings, currentBg, currentFont } = useChapterSettings()
const textColor = computed(() => currentBg()?.text || '#e4e4e7')
const fontFamily = computed(() => currentFont()?.family || 'Inter, sans-serif')
const publishedLabel = computed(() => {
  if (!props.chapter?.publishedAt) return ''
  const date = new Date(props.chapter.publishedAt)
  if (Number.isNaN(date.getTime())) return ''
  return date
    .toLocaleDateString('ru-RU', { day: 'numeric', month: 'long', year: 'numeric' })
    .replace(' г.', '')
})
const readingTime = computed(() => {
  const text = (props.chapter?.content || []).join(' ')
  const minutes = Math.max(1, Math.round(text.length / 900))
  return `≈ ${minutes} мин чтения`
})
</script>

<template>
  <AppLoading v-if="props.loading" label="Загрузка главы..." />
  <AppEmptyState v-else-if="props.error" compact>{{ props.error }}</AppEmptyState>
  <AppEmptyState v-else-if="!props.chapter" compact>Глава не найдена.</AppEmptyState>
  <article
    v-else
    :style="{
      color: textColor,
      fontFamily,
      fontSize: settings.fontSize + 'px',
      lineHeight: 1.85,
    }"
    class="mx-auto w-full max-w-[920px] px-1 py-1 transition-all duration-300"
  >
    <header class="mb-9 text-center sm:mb-10">
      <p
        class="text-[10px] font-medium uppercase tracking-[0.14em] sm:text-[11px]"
        style="color: var(--rg-accent)"
      >
        Глава {{ props.chapter.number
        }}<template v-if="publishedLabel"> · {{ publishedLabel }}</template>
      </p>
      <h1
        v-if="props.chapter.title"
        class="mt-3 text-[26px] font-semibold leading-tight sm:text-[32px]"
      >
        {{ props.chapter.title }}
      </h1>
      <p
        v-if="props.novelTitle || readingTime"
        class="mt-2.5 text-[11px] text-muted sm:text-[12px]"
      >
        <template v-if="props.novelTitle">{{ props.novelTitle }}</template>
        <template v-if="props.novelTitle && readingTime"> · </template>
        <template v-if="readingTime">{{ readingTime }}</template>
      </p>
      <div class="mx-auto mt-5 flex items-center justify-center gap-2.5">
        <span class="h-px w-28 opacity-20 sm:w-44" :style="{ backgroundColor: textColor }" />
        <span class="h-2 w-2 rounded-full bg-[var(--rg-lime)]" />
        <span class="h-px w-28 opacity-20 sm:w-44" :style="{ backgroundColor: textColor }" />
      </div>
      <div
        class="mx-auto mt-3 h-px max-w-[792px] opacity-15"
        :style="{ backgroundColor: textColor }"
      />
    </header>
    <div class="space-y-5" :style="{ wordSpacing: '0.05em' }">
      <p v-for="(paragraph, idx) in props.chapter.content" :key="idx">{{ paragraph }}</p>
    </div>
  </article>
</template>
