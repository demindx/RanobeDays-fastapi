<script setup>
defineProps({
  compact: { type: Boolean, default: false },
})
</script>

<template>
  <div
    :class="[
      'rounded-2xl border border-dashed border-[var(--rg-border)] bg-[var(--rg-surface)] px-4 text-center text-sm text-muted backdrop-blur-md',
      compact ? 'py-6' : 'py-8',
    ]"
  >
    <slot />
  </div>
</template>
