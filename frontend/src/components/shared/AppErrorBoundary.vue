<script setup>
import { onErrorCaptured, ref } from 'vue'
import AppButton from './AppButton.vue'

const error = ref(null)
const hasError = ref(false)

onErrorCaptured((err) => {
  error.value = err
  hasError.value = true
  console.error('[ErrorBoundary]', err)
  return false
})

const retry = () => {
  error.value = null
  hasError.value = false
}
</script>

<template>
  <slot v-if="!hasError" />

  <div v-else class="rounded-xl border border-danger/30 bg-danger-surface/10 px-5 py-8 text-center">
    <p class="mb-1 text-sm font-semibold text-danger-content">Что-то пошло не так</p>
    <p class="mb-4 text-sm text-muted">
      {{ error?.message || 'Неизвестная ошибка' }}
    </p>
    <AppButton variant="neutral" size="sm" @click="retry"> Попробовать снова </AppButton>
  </div>
</template>
