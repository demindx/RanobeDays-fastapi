<script setup>
import { computed } from 'vue'
import { useProfile } from '../../composables/useProfile'
import AppButton from '../shared/AppButton.vue'
import { formatCount } from '../../utils/format'

const props = defineProps({
  settingsOpen: { type: Boolean, default: false },
})
const emit = defineEmits(['open-settings'])
const { user } = useProfile()

const months = [
  'января',
  'февраля',
  'марта',
  'апреля',
  'мая',
  'июня',
  'июля',
  'августа',
  'сентября',
  'октября',
  'ноября',
  'декабря',
]

const login = computed(() => user.value?.login || 'Гость')
const stats = computed(() => user.value?.stats || {})
const joinDate = computed(() => {
  if (!user.value?.joinDate) return ''
  const date = new Date(user.value.joinDate)
  if (Number.isNaN(date.getTime())) return ''
  return `${date.getDate()} ${months[date.getMonth()]} ${date.getFullYear()}`
})
const items = computed(() => [
  { value: formatCount(stats.value.chaptersRead), label: 'глав прочитано' },
  { value: formatCount(stats.value.novelsCompleted ?? 0), label: 'новелл завершено' },
  { value: `${formatCount(stats.value.readingHours ?? 0)} ч`, label: 'время чтения' },
  { value: `${formatCount(stats.value.streakDays ?? 0)} дня`, label: 'серия подряд' },
])
</script>

<template>
  <section class="glass-panel relative overflow-hidden p-4 sm:p-6 lg:p-7">
    <div
      class="pointer-events-none absolute -right-24 -top-36 h-[380px] w-[380px] rounded-full bg-[var(--rg-glow)] blur-3xl lg:h-[600px] lg:w-[600px]"
    />
    <div
      class="pointer-events-none absolute -bottom-32 left-24 h-64 w-64 rounded-full bg-[var(--rg-glow-soft)] blur-3xl"
    />
    <div class="relative">
      <div class="flex items-start gap-4 sm:gap-6 lg:gap-7">
        <div
          class="flex h-[76px] w-[76px] shrink-0 items-center justify-center overflow-hidden rounded-full border-2 border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-3xl font-medium text-accent shadow-[0_0_0_8px_rgba(196,255,97,0.04)] backdrop-blur-md sm:h-28 sm:w-28 sm:text-5xl lg:h-[140px] lg:w-[140px] lg:text-[52px]"
        >
          <img
            v-if="user?.avatarUrl"
            :src="user.avatarUrl"
            alt="Аватар"
            class="h-full w-full object-cover"
          />
          <span v-else>{{ login.slice(0, 1).toUpperCase() }}</span>
        </div>

        <div class="min-w-0 flex-1">
          <div class="flex items-start justify-between gap-4">
            <div class="min-w-0 pr-16 sm:pr-0">
              <h1
                class="truncate text-[22px] font-semibold leading-tight text-[var(--rg-text)] sm:text-[28px] lg:text-[32px]"
              >
                {{ login }}
              </h1>
              <p class="mt-1 text-[10px] text-muted sm:mt-1.5 sm:text-[11px] lg:text-[13px]">
                <span class="hidden sm:inline">Читатель RanobeDays · </span>
                <template v-if="joinDate">на сайте с {{ joinDate }}</template>
              </p>
            </div>

            <div class="hidden shrink-0 flex-col items-end gap-2.5 lg:flex">
              <AppButton
                :variant="props.settingsOpen ? 'active' : 'primary'"
                class="h-11 w-[160px] px-6"
                @click="emit('open-settings')"
              >
                Настройки
              </AppButton>
              <span
                class="glass-pill inline-flex h-8 w-[160px] items-center justify-center gap-1.5 px-3 text-[11px] leading-none text-soft"
              >
                <span class="h-1.5 w-1.5 rounded-full bg-[var(--rg-lime)]" />Публичный профиль
              </span>
            </div>
          </div>

          <div class="mt-3 flex flex-wrap items-center gap-2 lg:hidden">
            <span
              class="glass-pill inline-flex h-6 items-center gap-1.5 px-2.5 text-[10px] leading-none text-soft"
            >
              <span class="h-[5px] w-[5px] rounded-full bg-[var(--rg-lime)]" />
              Публичный профиль
            </span>
          </div>

          <div class="mt-5 hidden lg:flex lg:flex-wrap lg:gap-0">
            <div
              v-for="(item, index) in items"
              :key="item.label"
              :class="[
                'lg:min-w-0 lg:flex-none',
                index === 0 ? 'lg:w-[204px]' : 'lg:w-[194px]',
                index > 0 ? 'lg:border-l lg:border-[var(--rg-border)] lg:pl-6' : '',
              ]"
            >
              <p class="text-[26px] font-medium leading-none text-accent">{{ item.value }}</p>
              <p class="mt-2 text-[11px] text-muted">{{ item.label }}</p>
            </div>
          </div>
        </div>

        <AppButton
          :variant="props.settingsOpen ? 'active' : 'primary'"
          size="sm"
          class="absolute right-0 top-0 h-7 px-2.5 text-[10px] lg:hidden"
          @click="emit('open-settings')"
        >
          Настройки
        </AppButton>
      </div>

      <div class="mt-5 grid grid-cols-2 gap-x-5 gap-y-4 lg:hidden">
        <div v-for="item in items" :key="item.label">
          <p class="text-xl font-medium leading-none text-accent sm:text-2xl">{{ item.value }}</p>
          <p class="mt-1.5 text-[10px] text-muted">{{ item.label }}</p>
        </div>
      </div>
    </div>
  </section>
</template>
