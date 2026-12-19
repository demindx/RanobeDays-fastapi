<script setup>
const props = defineProps({
  modelValue: { type: String, default: 'grid' },
})

const emit = defineEmits(['update:modelValue'])
</script>

<template>
  <div class="flex shrink-0 rounded-lg border border-line bg-surface-soft p-0.5">
    <button
      type="button"
      :class="[
        'cursor-pointer rounded-md px-3 py-1.5 text-xs transition active:scale-95',
        props.modelValue === 'grid'
          ? 'bg-accent font-semibold text-accent-ink'
          : 'text-ink-secondary hover:bg-surface-elevated',
      ]"
      @click="emit('update:modelValue', 'grid')"
    >
      Сетка
    </button>
    <button
      type="button"
      :class="[
        'cursor-pointer rounded-md px-3 py-1.5 text-xs transition active:scale-95',
        props.modelValue === 'list'
          ? 'bg-accent font-semibold text-accent-ink'
          : 'text-ink-secondary hover:bg-surface-elevated',
      ]"
      @click="emit('update:modelValue', 'list')"
    >
      Список
    </button>
  </div>
</template>
