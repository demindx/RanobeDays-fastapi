<script setup>
const props = defineProps({
  modelValue: { type: [String, Number], default: undefined },
  value: { type: [String, Number], default: undefined },
})
const emit = defineEmits(['update:modelValue', 'input'])

const handleInput = (event) => {
  emit('update:modelValue', event.target.value)
  emit('input', event)
}
</script>

<template>
  <input
    :value="props.modelValue ?? props.value"
    class="glass-control h-11 w-full rounded-xl px-3.5 text-[13px] text-[var(--rg-text)] outline-none transition placeholder:text-hint focus:border-[var(--rg-active-border)] focus:bg-[var(--rg-surface-2)]"
    v-bind="$attrs"
    @input="handleInput"
  />
</template>
