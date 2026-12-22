<script setup>
import { computed, onErrorCaptured, ref } from 'vue'
import AppButton from './AppButton.vue'

const error = ref(null)
const hasError = ref(false)
const message = computed(() => error.value?.message || 'Неизвестная ошибка')

const retry = () => {
  error.value = null
  hasError.value = false
}

onErrorCaptured((err) => {
  error.value = err
  hasError.value = true
  console.error('[ErrorBoundary]', err)
  return false
})
</script>

<template>
  <slot v-if="!hasError" />
  <div v-else class="glass-panel px-5 py-8 text-center">
    <p class="mb-1.5 text-sm font-medium text-[#ff9e9e]">Что-то пошло не так</p>
    <p class="mb-4 text-xs text-muted">{{ message }}</p>
    <AppButton variant="neutral" size="sm" @click="retry">Попробовать снова</AppButton>
  </div>
</template>
