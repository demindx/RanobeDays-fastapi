<script setup>
import { computed } from 'vue'
import { useProfile } from '../../composables/useProfile'
import SectionTitle from '../ui/SectionTitle.vue'
import { formatCount } from '../../utils/format'

const { calendar, user } = useProfile()
const stats = computed(() => user.value?.stats || {})
const MONTHS = ['Янв', 'Фев', 'Мар', 'Апр', 'Май', 'Июн', 'Июл', 'Авг', 'Сен', 'Окт', 'Ноя', 'Дек']
const DAYS = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс']
const SHADES = [
  'bg-[#FFFFFF0D]',
  'bg-[#C4FF6126]',
  'bg-[#C4FF614D]',
  'bg-[#C4FF6180]',
  'bg-[#C4FF61]',
]
const WEEK_STEP = 19

const weeks = computed(() => {
  const result = []
  const start = new Date(calendar.value[0].date)
  const offset = (start.getDay() + 6) % 7
  for (let i = 0; i < offset; i++) result.push(null)
  for (const entry of calendar.value) result.push(entry)
  while (result.length % 7 !== 0) result.push(null)
  const chunked = []
  for (let i = 0; i < result.length; i += 7) chunked.push(result.slice(i, i + 7))
  return chunked
})

const monthLabels = computed(() => {
  const labels = []
  const seen = new Set()
  weeks.value.forEach((week, weekIndex) => {
    const first = week.find((day) => day !== null)
    if (!first) return
    const key = first.date.slice(0, 7)
    if (seen.has(key)) return
    seen.add(key)
    labels.push({ month: MONTHS[new Date(first.date).getMonth()], weekIndex })
  })
  return labels
})

const total = computed(() => calendar.value.reduce((sum, day) => sum + day.count, 0))
const activeDays = computed(() => calendar.value.filter((day) => day.count > 0).length)
const bestDateLabel = computed(() => {
  const raw = stats.value.bestDayDate || '2026-07-12'
  const date = new Date(raw)
  if (Number.isNaN(date.getTime())) return ''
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
  return `${date.getDate()} ${months[date.getMonth()]} ${date.getFullYear()}`
})
const tiles = computed(() => [
  {
    label: 'Серия чтения',
    value: `${formatCount(stats.value.streakDays ?? 23)} дня`,
    caption: 'подряд, без пропусков',
  },
  {
    label: 'Лучший день',
    value: `${formatCount(stats.value.bestDay ?? 14)} глав`,
    caption: bestDateLabel.value,
  },
  {
    label: 'Всего за 4 месяца',
    value: formatCount(total.value),
    caption: `главы · ${formatCount(stats.value.activeDays ?? activeDays.value)} дней активности`,
  },
])

const color = (count) => {
  if (count === 0) return SHADES[0]
  if (count <= 2) return SHADES[1]
  if (count <= 5) return SHADES[2]
  if (count <= 8) return SHADES[3]
  return SHADES[4]
}
</script>

<template>
  <section class="space-y-4">
    <SectionTitle title="Активность чтения" />
    <div class="glass-panel p-5 sm:p-6">
      <div class="mb-4 flex flex-wrap items-center justify-between gap-3">
        <p class="text-xs text-soft sm:text-[13px]">
          <span class="hidden sm:inline">120 дней активности · </span>
          {{ formatCount(total) }} главы <span class="hidden sm:inline">за последние 4 месяца</span
          ><span class="sm:hidden">за 4 месяца</span>
        </p>
        <div class="hidden items-center gap-1.5 text-[11px] text-hint sm:flex">
          <span>Меньше</span>
          <span
            v-for="(shade, idx) in SHADES"
            :key="idx"
            :class="['h-3 w-3 rounded-[3px]', shade]"
          />
          <span>Больше</span>
        </div>
      </div>

      <div class="flex flex-col gap-5 xl:flex-row xl:items-start xl:gap-6">
        <div class="carousel-track min-w-0 overflow-x-auto pb-1 xl:w-[420px] xl:shrink-0">
          <div class="flex min-w-max">
            <div class="mr-2 hidden grid-rows-7 gap-[3px] pr-1 pt-[18px] sm:grid">
              <span
                v-for="(day, idx) in DAYS"
                :key="day"
                :class="['text-[10px] leading-4 text-hint', idx % 2 === 1 ? 'invisible' : '']"
              >
                {{ day }}
              </span>
            </div>
            <div>
              <div class="mb-1 hidden h-4 text-[10px] leading-4 text-hint sm:flex">
                <template v-for="(label, idx) in monthLabels" :key="`${label.month}-${idx}`">
                  <span
                    :style="{
                      marginLeft:
                        idx === 0
                          ? label.weekIndex * WEEK_STEP + 'px'
                          : (label.weekIndex - monthLabels[idx - 1].weekIndex - 1) * WEEK_STEP +
                            'px',
                      marginRight: '3px',
                    }"
                  >
                    {{ label.month }}
                  </span>
                </template>
              </div>
              <div class="flex gap-[3px]">
                <div
                  v-for="(week, weekIdx) in weeks"
                  :key="weekIdx"
                  class="grid grid-rows-7 gap-[3px]"
                >
                  <div
                    v-for="(day, dayIdx) in week"
                    :key="dayIdx"
                    :class="[
                      'h-3.5 w-3.5 rounded-[3px] transition-colors sm:h-4 sm:w-4',
                      day ? color(day.count) : 'bg-transparent',
                    ]"
                    :title="day ? `${day.date}: ${day.count} глав(ы)` : ''"
                  />
                </div>
              </div>
            </div>
          </div>
        </div>

        <div class="hidden min-w-0 flex-1 grid-cols-1 gap-4 sm:grid xl:grid-cols-3">
          <div
            v-for="tile in tiles"
            :key="tile.label"
            class="glass-row flex min-h-[150px] flex-col justify-center p-5"
          >
            <p class="text-xs text-muted">{{ tile.label }}</p>
            <p class="mt-2 text-[26px] font-medium leading-tight text-accent">{{ tile.value }}</p>
            <p class="mt-2 text-[11px] text-hint">{{ tile.caption }}</p>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>
