<script setup>
const props = defineProps({
  compact: {
    type: Boolean,
    default: false,
  },
})
</script>

<template>
  <div
    :class="[
      'rounded-xl border border-dashed border-line bg-surface/50 px-4 text-sm text-muted',
      props.compact ? 'py-6' : 'py-8',
    ]"
  >
    <slot />
  </div>
</template>
