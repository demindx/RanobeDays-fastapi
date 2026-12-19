<script setup>
import { computed, ref } from 'vue'
import { useClickOutside } from '../../composables/useClickOutside'

const props = defineProps({
  modelValue: {
    type: [String, Number],
    default: '',
  },
  options: {
    type: Array,
    default: () => [],
  },
  placeholder: {
    type: String,
    default: 'Выберите значение',
  },
  variant: {
    type: String,
    default: 'green',
  },
  actionLabel: {
    type: String,
    default: '',
  },
})

const emit = defineEmits(['update:modelValue', 'change', 'action'])

const rootRef = ref(null)
const isOpen = ref(false)
const normalizedValue = computed(() => (props.modelValue == null ? '' : String(props.modelValue)))
const selectedOption = computed(
  () => props.options.find((option) => String(option.value) === normalizedValue.value) || null,
)
const displayLabel = computed(() => selectedOption.value?.label || props.placeholder)

const triggerClass = computed(() => {
  if (props.variant === 'green') {
    return 'border-success/60 bg-success-surface/15 text-success-content hover:border-accent/70 hover:bg-success-surface/20'
  }
  return 'border-line bg-surface-soft text-ink hover:border-line-strong hover:bg-surface-elevated/80'
})

const menuClass = computed(() => {
  if (props.variant === 'green') {
    return 'border-success/45 bg-surface/95'
  }
  return 'border-line bg-surface/95'
})

const itemClass = computed(() => {
  if (props.variant === 'green') {
    return 'text-ink hover:bg-success-surface/20 hover:text-success-content'
  }
  return 'text-ink hover:bg-surface-soft hover:text-ink'
})

const selectedItemClass = computed(() => {
  if (props.variant === 'green') {
    return 'border-success/50 bg-success-surface/20 text-success-content'
  }
  return 'border-line-strong/70 bg-surface-elevated/80 text-ink'
})

const toggleOpen = () => {
  if (!props.options.length && !props.actionLabel) return
  isOpen.value = !isOpen.value
}

const close = () => {
  isOpen.value = false
}

const selectOption = (option) => {
  const value = String(option.value)
  emit('update:modelValue', value)
  emit('change', value)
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
        'flex w-full cursor-pointer items-center justify-between gap-2 rounded-lg border px-3 py-2 text-sm outline-none transition focus-visible:ring-2 focus-visible:ring-accent/60',
        triggerClass,
      ]"
      :aria-expanded="isOpen"
      @click="toggleOpen"
    >
      <span :class="selectedOption ? '' : 'text-muted'">{{ displayLabel }}</span>
      <svg
        class="h-4 w-4 shrink-0 transition duration-200"
        :class="isOpen ? 'rotate-180 text-accent-content' : 'text-muted'"
        viewBox="0 0 20 20"
        fill="none"
        xmlns="http://www.w3.org/2000/svg"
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
      :class="[
        'absolute z-20 mt-2 w-full overflow-hidden rounded-xl border p-1 shadow-xl shadow-black/30 backdrop-blur',
        menuClass,
      ]"
    >
      <button
        v-for="option in props.options"
        :key="String(option.value)"
        type="button"
        :class="[
          'flex w-full cursor-pointer items-center justify-between rounded-lg border border-transparent px-3 py-2 text-left text-sm transition',
          itemClass,
          String(option.value) === normalizedValue ? selectedItemClass : '',
        ]"
        @click="selectOption(option)"
      >
        <span class="truncate">{{ option.label }}</span>
        <span
          v-if="String(option.value) === normalizedValue"
          class="ml-2 text-xs font-semibold text-accent-content"
        >
          Выбрано
        </span>
      </button>

      <button
        v-if="props.actionLabel"
        type="button"
        class="mt-1 flex w-full cursor-pointer items-center justify-center rounded-lg border border-danger/45 bg-danger-surface/15 px-3 py-2 text-sm font-medium text-danger-content transition hover:bg-danger-surface/25"
        @click="handleAction"
      >
        {{ props.actionLabel }}
      </button>
    </div>
  </div>
</template>
