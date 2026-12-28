<script setup>
defineProps({
  title: { type: String, required: true },
  mobileTitle: { type: String, default: '' },
})
</script>

<template>
  <div class="flex items-center justify-between gap-3">
    <h2
      class="inline-flex items-center gap-2.5 rounded-[14px] border border-[var(--rg-border)] bg-[var(--rg-surface)] px-4 py-2 text-[17px] font-normal leading-none text-[var(--rg-text)] shadow-[0_8px_20px_rgba(0,0,0,0.24),inset_0_1px_0_rgba(255,255,255,0.08)] backdrop-blur-md sm:text-lg"
    >
      <span class="h-2 w-2 shrink-0 rounded-full bg-[var(--rg-lime)]" />
      <span v-if="mobileTitle" class="sm:hidden">{{ mobileTitle }}</span>
      <span :class="mobileTitle ? 'hidden sm:inline' : ''">{{ title }}</span>
    </h2>
    <slot name="action" />
  </div>
</template>
