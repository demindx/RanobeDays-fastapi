<script setup>
import { useProfile } from '../../composables/useProfile'

const { user } = useProfile()

const formatNumber = (n) => new Intl.NumberFormat('ru-RU').format(n)
</script>

<template>
  <div
    class="flex flex-col gap-4 rounded-2xl border border-line/70 bg-surface/80 px-4 py-5 sm:flex-row sm:items-center sm:gap-6 sm:px-6"
  >
    <div
      class="mx-auto flex h-20 w-20 shrink-0 items-center justify-center overflow-hidden rounded-full text-2xl font-bold text-white sm:mx-0 sm:h-24 sm:w-24"
      :class="user.avatarUrl ? '' : 'bg-emerald-500'"
    >
      <img
        v-if="user.avatarUrl"
        :src="user.avatarUrl"
        alt="Аватар"
        class="h-full w-full object-cover"
      />
      <span v-else>{{ user.login.slice(0, 1).toUpperCase() }}</span>
    </div>

    <div class="flex-1 text-center sm:text-left">
      <h1 class="text-xl font-bold text-ink sm:text-2xl">{{ user.login }}</h1>
      <p class="text-sm text-muted-soft">
        На сайте с {{ new Date(user.joinDate).toLocaleDateString('ru-RU') }}
      </p>

      <div class="mt-3 grid grid-cols-2 gap-x-6 gap-y-2 text-sm sm:flex sm:flex-wrap sm:gap-4">
        <div class="text-center sm:text-left">
          <span class="font-semibold text-accent-content">{{
            formatNumber(user.stats.chaptersRead)
          }}</span>
          <span class="ml-1 text-muted">глав</span>
        </div>
        <div class="text-center sm:text-left">
          <span class="font-semibold text-accent-content">{{ user.stats.novelsCompleted }}</span>
          <span class="ml-1 text-muted">завершено</span>
        </div>
        <div class="text-center sm:text-left">
          <span class="font-semibold text-accent-content">{{ user.stats.readingHours }}ч</span>
          <span class="ml-1 text-muted">чтения</span>
        </div>
        <div class="text-center sm:text-left">
          <span class="font-semibold text-accent-content">{{ user.stats.streakDays }}д</span>
          <span class="ml-1 text-muted">подряд</span>
        </div>
      </div>
    </div>
  </div>
</template>
