<script setup>
defineProps({
  label: {
    type: String,
    default: 'Загрузка...',
  },
})
</script>

<template>
  <div class="flex items-center justify-center gap-2 py-10 text-sm text-muted">
    <span class="h-4 w-4 animate-spin rounded-full border-2 border-line-strong border-t-accent" />
    <span>{{ label }}</span>
  </div>
</template>
