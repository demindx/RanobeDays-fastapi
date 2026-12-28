<script setup>
import { computed, ref } from 'vue'
import { useClickOutside } from '../../composables/useClickOutside'

const props = defineProps({
  modelValue: { type: String, default: 'popular' },
  options: { type: Array, default: () => [] },
})
const emit = defineEmits(['update:modelValue'])

const rootRef = ref(null)
const isOpen = ref(false)
const current = computed(
  () => props.options.find((option) => option.value === props.modelValue) || props.options[0],
)
const close = () => {
  isOpen.value = false
}
const select = (value) => {
  emit('update:modelValue', value)
  close()
}
useClickOutside(rootRef, isOpen, close)
</script>

<template>
  <div ref="rootRef" class="relative">
    <button
      type="button"
      class="glass-control flex h-9 cursor-pointer items-center gap-2 rounded-xl px-3.5 text-[12px] transition hover:border-[var(--rg-border-2)] hover:bg-[var(--rg-surface-2)]"
      :aria-expanded="isOpen"
      aria-haspopup="listbox"
      @click="isOpen = !isOpen"
    >
      <span class="hidden text-muted sm:inline">Сортировка:</span>
      <span class="font-medium text-[var(--rg-text)]">{{ current?.label || 'Популярное' }}</span>
      <svg
        class="h-3.5 w-3.5 text-muted transition-transform duration-200"
        :class="isOpen ? 'rotate-180 text-accent' : ''"
        viewBox="0 0 16 16"
        fill="none"
      >
        <path
          d="M4 6L8 10L12 6"
          stroke="currentColor"
          stroke-width="1.6"
          stroke-linecap="round"
          stroke-linejoin="round"
        />
      </svg>
    </button>

    <div
      v-if="isOpen"
      role="listbox"
      class="glass-panel absolute left-0 z-40 mt-2 w-[232px] overflow-hidden rounded-2xl p-1.5 shadow-[0_12px_28px_rgba(0,0,0,0.4)]"
    >
      <button
        v-for="option in props.options"
        :key="option.value"
        type="button"
        role="option"
        :aria-selected="option.value === props.modelValue"
        :class="[
          'flex w-full cursor-pointer items-center justify-between gap-2 rounded-xl border px-3 py-2 text-left text-[13px] transition',
          option.value === props.modelValue
            ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-accent'
            : 'border-transparent text-soft hover:bg-[var(--rg-surface-2)] hover:text-[var(--rg-text)]',
        ]"
        @click="select(option.value)"
      >
        <span>{{ option.label }}</span>
        <svg
          v-if="option.value === props.modelValue"
          class="h-4 w-4"
          viewBox="0 0 16 16"
          fill="none"
        >
          <path
            d="M3 8.5L6.5 12L13 4.5"
            stroke="currentColor"
            stroke-width="1.8"
            stroke-linecap="round"
            stroke-linejoin="round"
          />
        </svg>
      </button>
    </div>
  </div>
</template>
