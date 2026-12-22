<script setup>
const props = defineProps({
  modelValue: { type: String, default: 'grid' },
})
const emit = defineEmits(['update:modelValue'])

const segmentClass = (active) => [
  'inline-flex h-[30px] w-8 cursor-pointer items-center justify-center rounded-[9px] border transition',
  active
    ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-accent'
    : 'border-transparent text-muted hover:text-[var(--rg-text)]',
]
</script>

<template>
  <div
    class="glass-control inline-flex h-9 shrink-0 items-center gap-0.5 rounded-xl p-0.5"
    role="group"
    aria-label="Вид каталога"
  >
    <button
      type="button"
      aria-label="Сетка"
      title="Сетка"
      :aria-pressed="props.modelValue === 'grid'"
      :class="segmentClass(props.modelValue === 'grid')"
      @click="emit('update:modelValue', 'grid')"
    >
      <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
        <rect x="2" y="2" width="5" height="5" rx="1.4" stroke="currentColor" stroke-width="1.5" />
        <rect x="9" y="2" width="5" height="5" rx="1.4" stroke="currentColor" stroke-width="1.5" />
        <rect x="2" y="9" width="5" height="5" rx="1.4" stroke="currentColor" stroke-width="1.5" />
        <rect x="9" y="9" width="5" height="5" rx="1.4" stroke="currentColor" stroke-width="1.5" />
      </svg>
    </button>
    <button
      type="button"
      aria-label="Список"
      title="Список"
      :aria-pressed="props.modelValue === 'list'"
      :class="segmentClass(props.modelValue === 'list')"
      @click="emit('update:modelValue', 'list')"
    >
      <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
        <path
          d="M2.5 3.5H13.5M2.5 8H13.5M2.5 12.5H9.5"
          stroke="currentColor"
          stroke-width="1.6"
          stroke-linecap="round"
        />
      </svg>
    </button>
  </div>
</template>
