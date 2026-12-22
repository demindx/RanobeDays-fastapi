<script setup>
import { computed, ref } from 'vue'
import { useClickOutside } from '../../composables/useClickOutside'

const props = defineProps({
  modelValue: { type: [String, Number], default: '' },
  options: { type: Array, default: () => [] },
  placeholder: { type: String, default: 'Выберите значение' },
  variant: { type: String, default: 'green' },
  actionLabel: { type: String, default: '' },
})
const emit = defineEmits(['update:modelValue', 'change', 'action'])

const rootRef = ref(null)
const isOpen = ref(false)
const normalized = computed(() => (props.modelValue == null ? '' : String(props.modelValue)))
const selected = computed(
  () => props.options.find((option) => String(option.value) === normalized.value) || null,
)
const label = computed(() => selected.value?.label || props.placeholder)

const triggerClass = computed(() =>
  props.variant === 'green'
    ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-accent'
    : 'border-[var(--rg-border)] bg-[var(--rg-frost-tint)] text-soft hover:border-[var(--rg-border-2)]',
)

const toggleOpen = () => {
  if (!props.options.length && !props.actionLabel) return
  isOpen.value = !isOpen.value
}
const close = () => {
  isOpen.value = false
}
const selectOption = (option) => {
  emit('update:modelValue', String(option.value))
  emit('change', String(option.value))
  close()
}
const handleAction = () => {
  emit('action')
  close()
}
useClickOutside(rootRef, isOpen, close)
</script>

<template>
  <div ref="rootRef" class="relative">
    <button
      type="button"
      :class="[
        'flex h-10 w-full cursor-pointer items-center justify-between gap-2 rounded-xl border px-3.5 text-left text-[13px] backdrop-blur-lg outline-none transition focus-visible:border-[var(--rg-accent)]',
        triggerClass,
      ]"
      :aria-expanded="isOpen"
      @click="toggleOpen"
    >
      <span :class="selected ? '' : 'text-hint'" class="truncate">{{ label }}</span>
      <svg
        class="h-4 w-4 shrink-0 transition duration-200"
        :class="isOpen ? 'rotate-180 text-accent' : 'text-hint'"
        viewBox="0 0 20 20"
        fill="none"
      >
        <path
          d="M5 7.5L10 12.5L15 7.5"
          stroke="currentColor"
          stroke-width="1.8"
          stroke-linecap="round"
          stroke-linejoin="round"
        />
      </svg>
    </button>

    <div
      v-if="isOpen"
      class="glass-panel absolute z-30 mt-2 w-full overflow-hidden rounded-2xl p-1.5 shadow-[0_12px_28px_rgba(0,0,0,0.4)]"
    >
      <button
        v-for="option in props.options"
        :key="String(option.value)"
        type="button"
        :class="[
          'flex w-full cursor-pointer items-center justify-between rounded-xl border px-3 py-2 text-left text-[13px] transition',
          String(option.value) === normalized
            ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-accent'
            : 'border-transparent text-soft hover:bg-[var(--rg-surface-2)] hover:text-[var(--rg-text)]',
        ]"
        @click="selectOption(option)"
      >
        <span class="truncate">{{ option.label }}</span>
        <span
          v-if="String(option.value) === normalized"
          class="ml-2 text-[10px] font-medium text-accent"
        >
          Выбрано
        </span>
      </button>

      <button
        v-if="props.actionLabel"
        type="button"
        class="mt-1 flex w-full cursor-pointer items-center justify-center rounded-xl border border-[#ff9e9e40] bg-[#ff9e9e14] px-3 py-2 text-[13px] font-medium text-[#ff9e9e] transition hover:bg-[#ff9e9e24]"
        @click="handleAction"
      >
        {{ props.actionLabel }}
      </button>
    </div>
  </div>
</template>
