<script setup>
import AppPanel from '../shared/AppPanel.vue'
import NovelMetaChips from './NovelMetaChips.vue'
import NovelCommentsSection from './NovelCommentsSection.vue'

defineProps({
  novel: { type: Object, required: true },
})
</script>

<template>
  <div class="space-y-6">
    <AppPanel as="section" class="space-y-4 p-5 sm:p-6">
      <h2 class="text-[17px] font-medium text-[var(--rg-text)]">Описание</h2>
      <NovelMetaChips :novel="novel" />
      <p class="whitespace-pre-line text-[13px] leading-7 text-soft sm:text-sm">
        {{ novel.description }}
      </p>
    </AppPanel>
    <NovelCommentsSection :comments="novel.comments" />
  </div>
</template>
