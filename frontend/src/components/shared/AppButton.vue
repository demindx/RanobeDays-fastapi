<script setup>
import { computed } from 'vue'

const props = defineProps({
  variant: { type: String, default: 'neutral' },
  size: { type: String, default: 'md' },
  type: { type: String, default: 'button' },
  href: { type: String, default: '' },
  block: { type: Boolean, default: false },
})

const tag = computed(() => (props.href ? 'a' : 'button'))
const base =
  'inline-flex cursor-pointer items-center justify-center gap-2 rounded-xl text-[13px] leading-none transition duration-150 active:scale-[0.97] disabled:pointer-events-none disabled:opacity-40'

const variantClass = computed(() => {
  if (props.variant === 'primary' || props.variant === 'primary-gradient') {
    return 'glass-primary font-medium hover:brightness-105'
  }
  if (props.variant === 'danger') {
    return 'border border-[#ff9e9e66] bg-[#ff9e9e14] text-[#ff9e9e] hover:bg-[#ff9e9e24]'
  }
  if (props.variant === 'active') {
    return 'border border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-accent hover:bg-[var(--rg-surface-2)]'
  }
  return 'glass-control text-soft hover:border-[var(--rg-border-2)] hover:bg-[var(--rg-surface-2)]'
})

const sizeClass = computed(() => {
  if (props.size === 'sm') return 'h-9 px-3 text-xs'
  if (props.size === 'lg') return 'h-12 px-5 text-sm'
  return 'h-10 px-4'
})
</script>

<template>
  <component
    :is="tag"
    :type="tag === 'button' ? props.type : undefined"
    :href="tag === 'a' ? props.href : undefined"
    :class="[base, variantClass, sizeClass, props.block ? 'w-full' : '']"
  >
    <slot />
  </component>
</template>
