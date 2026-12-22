<script setup>
const props = defineProps({
  tabs: { type: Array, default: () => [] },
  modelValue: { type: [String, Number], default: '' },
})
const emit = defineEmits(['update:modelValue'])
</script>

<template>
  <div class="carousel-track flex gap-2 overflow-x-auto pb-0.5">
    <button
      v-for="tab in props.tabs"
      :key="tab.key"
      type="button"
      :class="[
        'inline-flex shrink-0 cursor-pointer items-center gap-1.5 rounded-xl border px-3.5 py-2 text-[13px] leading-none backdrop-blur-md transition',
        tab.key === props.modelValue
          ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] font-medium text-accent'
          : 'border-[var(--rg-border)] bg-[var(--rg-surface)] text-muted hover:border-[var(--rg-border-2)] hover:bg-[var(--rg-surface-2)] hover:text-[var(--rg-text)]',
      ]"
      @click="emit('update:modelValue', tab.key)"
    >
      <span>{{ tab.label }}</span>
      <span
        v-if="tab.count != null"
        :class="[
          'rounded-full px-1.5 py-0.5 text-[10px] leading-none',
          tab.key === props.modelValue
            ? 'bg-[var(--rg-active-bg)] text-accent'
            : 'bg-[var(--rg-surface-2)] text-hint',
        ]"
      >
        {{ tab.count }}
      </span>
    </button>
  </div>
</template>
