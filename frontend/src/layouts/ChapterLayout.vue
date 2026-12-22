<script setup>
import { RouterView } from 'vue-router'
import AppErrorBoundary from '../components/shared/AppErrorBoundary.vue'
</script>

<template>
  <AppErrorBoundary>
    <RouterView />
  </AppErrorBoundary>
</template>
