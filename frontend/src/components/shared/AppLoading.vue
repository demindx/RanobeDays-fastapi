<script setup>
defineProps({
  label: { type: String, default: 'Загрузка...' },
})
</script>

<template>
  <div class="flex items-center justify-center gap-2 py-10 text-sm text-muted">
    <span
      class="h-4 w-4 animate-spin rounded-full border-2 border-[var(--rg-border-2)] border-t-[var(--rg-lime)]"
    />
    <span>{{ label }}</span>
  </div>
</template>
