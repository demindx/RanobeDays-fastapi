<script setup>
import { RouterView, useRoute } from 'vue-router'
import AppHeader from '../components/layout/AppHeader.vue'
import MobileBottomNav from '../components/layout/MobileBottomNav.vue'
import DefaultFooter from '../components/layout/DefaultFooter.vue'
import AppErrorBoundary from '../components/shared/AppErrorBoundary.vue'

const route = useRoute()
const viewKey = (r) => String(r.name || r.path || 'page')
</script>

<template>
  <div class="relative flex min-h-screen flex-col overflow-x-hidden text-[var(--rg-text)]">
    <AppHeader />

    <main
      class="mx-auto flex w-full max-w-[1440px] flex-1 flex-col gap-7 px-4 pb-28 pt-4 sm:px-5 md:gap-8 md:pb-10 md:pt-6 lg:px-7"
    >
      <AppErrorBoundary>
        <RouterView v-slot="{ Component }">
          <Transition name="route-fade">
            <component :is="Component" :key="viewKey(route)" />
          </Transition>
        </RouterView>
      </AppErrorBoundary>

      <div class="mt-auto">
        <DefaultFooter />
      </div>
    </main>

    <MobileBottomNav />
  </div>
</template>
