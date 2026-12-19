<script setup>
const props = defineProps({
  modelValue: {
    type: [String, Number],
    default: undefined,
  },
  value: {
    type: [String, Number],
    default: undefined,
  },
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
    class="w-full rounded-lg border border-line bg-surface-soft px-3 py-2 text-sm text-ink outline-none transition focus:border-accent"
    v-bind="$attrs"
    @input="handleInput"
  />
</template>
