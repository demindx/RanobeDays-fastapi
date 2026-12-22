<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import { getNovelById } from '../../mocks/novelPageData'

const props = defineProps({
  item: { type: Object, required: true },
})

const href = computed(() => {
  const novelId = props.item.novelId || props.item.id
  const novel = getNovelById(novelId)
  const firstChapter = novel?.chapters?.[0]
  return firstChapter ? `/novel/${novelId}/chapter/${firstChapter.id}` : `/novel/${novelId}`
})
</script>

<template>
  <RouterLink
    :to="href"
    :class="[
      'group relative block h-[176px] w-[124px] shrink-0 overflow-hidden rounded-2xl border border-[var(--rg-border)] bg-gradient-to-br shadow-[var(--rg-shadow-row)] transition duration-200 hover:-translate-y-0.5 hover:border-[var(--rg-border-2)]',
      props.item.coverStyle || 'from-lime-300 to-emerald-500',
    ]"
  >
    <img
      v-if="props.item.coverUrl"
      :src="props.item.coverUrl"
      :alt="props.item.title"
      loading="lazy"
      class="absolute inset-0 h-full w-full object-cover"
    />
    <div
      class="pointer-events-none absolute inset-0 bg-gradient-to-t from-black/35 via-transparent to-white/10"
    />
    <div
      class="absolute inset-x-1.5 bottom-1.5 rounded-xl border border-white/10 bg-[#141414b3] p-2 backdrop-blur-md"
    >
      <p class="line-clamp-2 text-[11px] font-medium leading-tight text-white">
        {{ props.item.title }}
      </p>
      <p class="mt-1.5 text-[9px] leading-none text-accent">
        Глава {{ props.item.currentChapter }}
      </p>
      <div class="mt-2 h-[3px] overflow-hidden rounded-full bg-white/15">
        <div
          class="h-full rounded-full bg-[var(--rg-lime)]"
          :style="{ width: `${props.item.progress}%` }"
        />
      </div>
    </div>
  </RouterLink>
</template>
