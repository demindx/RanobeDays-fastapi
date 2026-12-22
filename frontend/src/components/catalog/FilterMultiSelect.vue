<script setup>
import { computed, ref } from 'vue'
import { useClickOutside } from '../../composables/useClickOutside'

const props = defineProps({
  label: { type: String, required: true },
  options: { type: Array, default: () => [] },
  modelValue: { type: Array, default: () => [] },
  placeholder: { type: String, default: 'Ничего не выбрано' },
})
const emit = defineEmits(['update:modelValue'])

const rootRef = ref(null)
const isOpen = ref(false)
const close = () => {
  isOpen.value = false
}
const toggle = (value) => {
  emit(
    'update:modelValue',
    props.modelValue.includes(value)
      ? props.modelValue.filter((item) => item !== value)
      : [...props.modelValue, value],
  )
}
const summary = computed(() => {
  if (!props.modelValue.length) return props.placeholder
  const head = props.modelValue.slice(0, 2).join(', ')
  return props.modelValue.length > 2 ? `${head} +${props.modelValue.length - 2}` : head
})
useClickOutside(rootRef, isOpen, close)
</script>

<template>
  <div ref="rootRef" class="relative">
    <label class="mb-2 block text-xs text-muted">{{ label }}</label>
    <button
      type="button"
      :class="[
        'glass-control flex h-11 w-full cursor-pointer items-center justify-between gap-2 rounded-xl px-3.5 text-left text-[13px] transition hover:border-[var(--rg-border-2)]',
        props.modelValue.length ? 'text-[var(--rg-text)]' : 'text-muted',
      ]"
      :aria-expanded="isOpen"
      @click="isOpen = !isOpen"
    >
      <span class="truncate">{{ summary }}</span>
      <span class="flex shrink-0 items-center gap-1.5">
        <span
          v-if="props.modelValue.length"
          class="rounded-full bg-[var(--rg-active-bg)] px-1.5 py-0.5 text-[10px] leading-none text-accent"
        >
          {{ props.modelValue.length }}
        </span>
        <svg
          class="h-4 w-4 text-muted transition-transform duration-200"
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
      </span>
    </button>

    <div
      v-if="isOpen"
      class="glass-panel absolute left-0 z-30 mt-2 max-h-64 w-full overflow-y-auto rounded-2xl p-1.5 shadow-[0_12px_28px_rgba(0,0,0,0.4)]"
    >
      <button
        v-for="option in props.options"
        :key="String(option)"
        type="button"
        class="flex w-full cursor-pointer items-center gap-2.5 rounded-xl px-3 py-2 text-left text-[13px] text-soft transition hover:bg-[var(--rg-surface-2)] hover:text-[var(--rg-text)]"
        @click="toggle(option)"
      >
        <span
          :class="[
            'flex h-4 w-4 shrink-0 items-center justify-center rounded-[5px] border transition',
            props.modelValue.includes(option)
              ? 'border-[var(--rg-lime)] bg-[var(--rg-lime)] text-[#1b1b1b]'
              : 'border-[var(--rg-border-2)] bg-transparent',
          ]"
        >
          <svg
            v-if="props.modelValue.includes(option)"
            class="h-3 w-3"
            viewBox="0 0 12 12"
            fill="none"
          >
            <path
              d="M2.5 6.5L5 9L9.5 3.5"
              stroke="currentColor"
              stroke-width="1.8"
              stroke-linecap="round"
              stroke-linejoin="round"
            />
          </svg>
        </span>
        <span class="truncate">{{ option }}</span>
      </button>
    </div>
  </div>
</template>
