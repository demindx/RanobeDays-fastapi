<script setup>
const props = defineProps({
  as: {
    type: String,
    default: 'div',
  },
})
</script>

<template>
  <component
    :is="props.as"
    class="rounded-xl border border-line/70 bg-surface/70 p-3"
    v-bind="$attrs"
  >
    <slot />
  </component>
</template>
