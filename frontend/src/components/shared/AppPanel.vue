<script setup>
import { computed } from 'vue'

const props = defineProps({
  as: { type: String, default: 'div' },
})

const tag = computed(() => props.as)
</script>

<template>
  <component :is="tag" class="glass-panel p-5" v-bind="$attrs">
    <slot />
  </component>
</template>
