<script setup>
import AppChip from '../shared/AppChip.vue'
import NovelTags from '../shared/NovelTags.vue'

const props = defineProps({
  novel: { type: Object, required: true },
})
const teams = (props.novel.translators || []).map((item) =>
  typeof item === 'string' ? { id: '', name: item } : item,
)
</script>

<template>
  <div class="space-y-3">
    <NovelTags :genres="novel.genres" :tags="novel.tags" />
    <div v-if="teams.length" class="flex flex-wrap items-center gap-2">
      <span class="text-[11px] text-hint">Переводчики:</span>
      <template v-for="(team, idx) in teams" :key="team.id || idx">
        <AppChip v-if="team.id" :label="team.name" :to="'/team/' + team.id" active />
        <AppChip v-else :label="team.name" active />
      </template>
    </div>
  </div>
</template>
