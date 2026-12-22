<script setup>
import { RouterView } from 'vue-router'
import AuthModal from './components/shared/AuthModal.vue'
import MobileBottomNav from './components/layout/MobileBottomNav.vue'
import { useAuth } from './composables/useAuth'

const { isAuthModalOpen } = useAuth()
</script>

<template>
  <RouterView />
  <MobileBottomNav />
  <AuthModal :open="isAuthModalOpen" @close="isAuthModalOpen = false" />
</template>
