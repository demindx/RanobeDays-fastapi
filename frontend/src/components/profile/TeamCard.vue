<script setup>
import { RouterLink } from 'vue-router'

const props = defineProps({
  id: { type: [String, Number], required: true },
  name: { type: String, required: true },
})
</script>

<template>
  <RouterLink
    :to="'/team/' + props.id"
    class="glass-row glass-interactive flex items-center gap-3 p-3.5"
  >
    <div
      class="flex h-10 w-10 shrink-0 items-center justify-center rounded-full border border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-sm font-medium text-accent"
    >
      {{ props.name.slice(0, 1).toUpperCase() }}
    </div>
    <div class="min-w-0 flex-1">
      <p class="truncate text-[13px] font-medium text-[var(--rg-text)]">{{ props.name }}</p>
      <p class="mt-0.5 text-[10px] text-hint">Команда</p>
    </div>
    <span class="text-lg leading-none text-hint">›</span>
  </RouterLink>
</template>
