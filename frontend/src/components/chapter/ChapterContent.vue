<script setup>
import { computed } from 'vue'
import { useChapterSettings } from '../../composables/useChapterSettings'
import AppEmptyState from '../shared/AppEmptyState.vue'
import AppLoading from '../shared/AppLoading.vue'

const props = defineProps({
  chapter: { type: Object, default: null },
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
  return date.toLocaleDateString('ru-RU', { day: 'numeric', month: 'long', year: 'numeric' })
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
    <header class="mb-10 text-center">
      <p
        class="text-[10px] font-medium uppercase tracking-[0.14em] sm:text-[11px]"
        style="color: var(--rg-accent)"
      >
        Глава {{ props.chapter.number
        }}<template v-if="publishedLabel"> · {{ publishedLabel }}</template>
      </p>
      <h1
        v-if="props.chapter.title"
        class="mt-3 text-[26px] font-medium leading-tight sm:text-[32px]"
      >
        {{ props.chapter.title }}
      </h1>
      <div class="mx-auto mt-5 flex items-center justify-center gap-3">
        <span class="h-px w-32 opacity-20 sm:w-44" :style="{ backgroundColor: textColor }" />
        <span class="h-2 w-2 rounded-full bg-[var(--rg-lime)]" />
        <span class="h-px w-32 opacity-20 sm:w-44" :style="{ backgroundColor: textColor }" />
      </div>
    </header>
    <div class="space-y-5" :style="{ wordSpacing: '0.05em' }">
      <p v-for="(paragraph, idx) in props.chapter.content" :key="idx">{{ paragraph }}</p>
    </div>
  </article>
</template>
