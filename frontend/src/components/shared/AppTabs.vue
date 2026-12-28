<script setup>
const props = defineProps({
  tabs: { type: Array, default: () => [] },
  modelValue: { type: [String, Number], default: '' },
  compact: { type: Boolean, default: false },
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
        'inline-flex shrink-0 cursor-pointer items-center justify-center rounded-xl border leading-none backdrop-blur-md transition active:scale-[0.98]',
        props.compact ? 'h-8 px-3.5 text-[11px]' : 'h-10 px-4 text-[13px]',
        tab.key === props.modelValue
          ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] font-medium text-accent'
          : 'border-[var(--rg-border)] bg-[var(--rg-surface)] text-muted hover:border-[var(--rg-border-2)] hover:bg-[var(--rg-surface-2)] hover:text-[var(--rg-text)]',
      ]"
      @click="emit('update:modelValue', tab.key)"
    >
      <span>
        {{ tab.label }}<template v-if="tab.count != null"> · {{ tab.count }}</template>
      </span>
    </button>
  </div>
</template>
