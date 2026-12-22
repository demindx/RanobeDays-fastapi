<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'

const props = defineProps({
  label: { type: String, default: '' },
  to: { type: [String, Object], default: null },
  as: { type: String, default: 'span' },
  active: { type: Boolean, default: false },
  size: { type: String, default: 'md' },
})

const tag = computed(() => (props.to ? RouterLink : props.as))
const sizeClass = computed(() =>
  props.size === 'sm' ? 'h-6 px-2.5 text-[10px]' : 'h-7 px-3.5 text-[11px]',
)
</script>

<template>
  <component
    :is="tag"
    :to="props.to || undefined"
    :type="tag === 'button' ? 'button' : undefined"
    :class="[
      'inline-flex shrink-0 items-center justify-center whitespace-nowrap rounded-full border leading-none backdrop-blur-md transition-colors',
      sizeClass,
      props.active
        ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-accent'
        : 'border-[var(--rg-border)] bg-[var(--rg-surface)] text-soft hover:border-[var(--rg-border-2)] hover:bg-[var(--rg-surface-2)]',
      props.to || tag === 'button' ? 'cursor-pointer' : '',
    ]"
  >
    <slot>{{ props.label }}</slot>
  </component>
</template>
