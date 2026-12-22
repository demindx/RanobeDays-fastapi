<script setup>
import AppTabs from '../shared/AppTabs.vue'

const props = defineProps({
  activeTab: { type: String, default: 'description' },
  chaptersCount: { type: Number, default: 0 },
})
const emit = defineEmits(['change'])
</script>

<template>
  <AppTabs
    :model-value="props.activeTab"
    :tabs="[
      { key: 'description', label: 'Описание' },
      { key: 'chapters', label: 'Главы', count: props.chaptersCount },
    ]"
    @update:model-value="emit('change', $event)"
  />
</template>
