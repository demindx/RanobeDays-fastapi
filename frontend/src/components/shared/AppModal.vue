<script setup>
import { onBeforeUnmount, onMounted } from 'vue'

const props = defineProps({
  open: { type: Boolean, default: false },
  containerClass: {
    type: String,
    default: 'flex items-end justify-center px-3 py-3 sm:items-center sm:px-4 sm:py-6',
  },
  panelClass: {
    type: String,
    default: 'glass-panel max-h-[90vh] w-full max-w-lg overflow-y-auto p-5 sm:p-6',
  },
})
const emit = defineEmits(['close'])

const handleKeydown = (event) => {
  if (props.open && event.key === 'Escape') emit('close')
}

onMounted(() => window.addEventListener('keydown', handleKeydown))
onBeforeUnmount(() => window.removeEventListener('keydown', handleKeydown))
</script>

<template>
  <div
    v-if="props.open"
    class="fixed inset-0 z-50 bg-black/60 backdrop-blur-sm"
    :class="props.containerClass"
    @click.self="emit('close')"
  >
    <div role="dialog" aria-modal="true" :class="props.panelClass">
      <slot />
    </div>
  </div>
</template>
