<script setup>
import { RouterView } from 'vue-router'
import AuthModal from './components/shared/AuthModal.vue'
import { useAuth } from './composables/useAuth'

const { isAuthModalOpen } = useAuth()
</script>

<template>
  <RouterView />
  <AuthModal :open="isAuthModalOpen" @close="isAuthModalOpen = false" />
</template>
