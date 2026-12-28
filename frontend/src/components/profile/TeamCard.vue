<script setup>
import { RouterLink } from 'vue-router'

const props = defineProps({
  id: { type: [String, Number], required: true },
  name: { type: String, required: true },
  memberCount: { type: Number, default: 0 },
})
</script>

<template>
  <RouterLink
    :to="'/team/' + props.id"
    class="glass-row glass-interactive flex min-h-[60px] items-center gap-3 px-3 py-2.5 md:min-h-[104px] md:gap-4 md:px-4 md:py-3"
  >
    <div
      class="flex h-8 w-8 shrink-0 items-center justify-center rounded-full border border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-[13px] font-medium text-accent md:h-12 md:w-12 md:text-lg"
    >
      {{ props.name.slice(0, 1).toUpperCase() }}
    </div>
    <div class="min-w-0 flex-1">
      <p class="truncate text-[13px] font-medium text-[var(--rg-text)] md:text-[15px]">
        {{ props.name }}
      </p>
      <p class="mt-0.5 text-[10px] text-hint md:mt-1 md:text-[11px]">
        {{ props.memberCount ? `${props.memberCount} участников` : 'Команда' }}
      </p>
    </div>
    <span class="text-lg leading-none text-hint md:text-[22px]">›</span>
  </RouterLink>
</template>
