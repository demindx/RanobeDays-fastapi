<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import AppChip from '../shared/AppChip.vue'
import NovelCover from '../shared/NovelCover.vue'

const props = defineProps({
  update: { type: Object, required: true },
})

const href = computed(() =>
  props.update.href && props.update.href !== '#'
    ? props.update.href
    : `/novel/${props.update.novelId || props.update.id}`,
)
const chapter = computed(() => {
  const raw = String(props.update.chapterLabel || props.update.chapter || '')
  const [label, ...rest] = raw.split(':')
  return {
    label: props.update.chapterLabel || label.trim(),
    detail: props.update.subtitle || rest.join(':').trim() || props.update.timeAgo || '',
  }
})
</script>

<template>
  <RouterLink
    :to="href"
    class="glass-row glass-interactive flex min-h-[82px] items-center gap-3 px-3 py-2.5 sm:min-h-[100px] sm:gap-4 sm:px-4"
  >
    <div class="w-12 shrink-0 sm:w-14">
      <NovelCover
        :cover-url="props.update.coverUrl"
        :cover-style="props.update.coverStyle"
        :title="props.update.novelTitle || props.update.title"
      />
    </div>
    <div class="min-w-0 flex-1">
      <p
        class="line-clamp-2 text-[13px] font-medium leading-snug text-[var(--rg-text)] sm:text-[17px]"
      >
        {{ props.update.novelTitle || props.update.title }}
      </p>
      <p v-if="chapter.detail" class="mt-1 line-clamp-1 text-[11px] text-muted sm:text-xs">
        {{ chapter.detail }}
      </p>
      <AppChip
        :label="chapter.label"
        active
        size="sm"
        class="mt-1.5 h-5 px-2.5 text-[10px] sm:hidden"
      />
    </div>
    <AppChip
      :label="chapter.label"
      active
      size="sm"
      class="hidden h-7 shrink-0 px-3 text-[11px] sm:inline-flex"
    />
  </RouterLink>
</template>
