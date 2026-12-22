<script setup>
import { computed } from 'vue'
import { useProfile } from '../../composables/useProfile'
import AppButton from '../shared/AppButton.vue'

const emit = defineEmits(['open-settings'])
const { user } = useProfile()

const formatNumber = (value) => new Intl.NumberFormat('ru-RU').format(value ?? 0)
const login = computed(() => user.value?.login || 'Гость')
const stats = computed(() => user.value?.stats || {})
const joinDate = computed(() =>
  user.value?.joinDate ? new Date(user.value.joinDate).toLocaleDateString('ru-RU') : '',
)
const items = computed(() => [
  { value: formatNumber(stats.value.chaptersRead), label: 'глав прочитано' },
  { value: stats.value.novelsCompleted ?? 0, label: 'новелл завершено' },
  { value: `${stats.value.readingHours ?? 0} ч`, label: 'время чтения' },
  { value: `${stats.value.streakDays ?? 0} дня`, label: 'серия подряд' },
])
</script>

<template>
  <section class="glass-panel relative overflow-hidden p-5 sm:p-6 lg:p-7">
    <div
      class="pointer-events-none absolute -right-24 -top-36 h-[380px] w-[380px] rounded-full bg-[var(--rg-glow)] blur-3xl"
    />
    <div
      class="pointer-events-none absolute -bottom-32 left-24 h-64 w-64 rounded-full bg-[var(--rg-glow-soft)] blur-3xl"
    />
    <div class="relative flex flex-col gap-6 lg:flex-row lg:items-center lg:justify-between">
      <div class="flex flex-col gap-5 sm:flex-row sm:items-center sm:gap-7">
        <div
          class="flex h-28 w-28 shrink-0 items-center justify-center overflow-hidden rounded-full border-2 border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-5xl font-medium text-accent shadow-[0_0_0_8px_rgba(196,255,97,0.04)] backdrop-blur-md"
        >
          <img
            v-if="user?.avatarUrl"
            :src="user.avatarUrl"
            alt="Аватар"
            class="h-full w-full object-cover"
          />
          <span v-else>{{ login.slice(0, 1).toUpperCase() }}</span>
        </div>
        <div class="min-w-0">
          <h1 class="text-[28px] font-medium leading-tight text-[var(--rg-text)] sm:text-[32px]">
            {{ login }}
          </h1>
          <p class="mt-1.5 text-xs text-muted sm:text-[13px]">
            Читатель RanobeDays<template v-if="joinDate"> · на сайте с {{ joinDate }}</template>
          </p>
          <div class="mt-5 grid grid-cols-2 gap-x-7 gap-y-4 sm:flex sm:flex-wrap sm:gap-x-9">
            <div v-for="item in items" :key="item.label">
              <p class="text-xl font-medium leading-none text-accent sm:text-2xl">
                {{ item.value }}
              </p>
              <p class="mt-1.5 text-[10px] text-muted sm:text-[11px]">{{ item.label }}</p>
            </div>
          </div>
        </div>
      </div>
      <div class="flex shrink-0 flex-col items-start gap-2.5 lg:items-end">
        <AppButton variant="primary" class="h-11 px-6" @click="emit('open-settings')"
          >Настройки</AppButton
        >
        <span
          class="glass-pill inline-flex items-center gap-2 px-3 py-1.5 text-[11px] leading-none text-soft"
        >
          <span class="h-1.5 w-1.5 rounded-full bg-[var(--rg-lime)]" />Публичный профиль
        </span>
      </div>
    </div>
  </section>
</template>
