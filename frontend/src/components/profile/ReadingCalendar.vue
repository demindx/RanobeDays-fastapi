<script setup>
import { computed } from 'vue'
import { useProfile } from '../../composables/useProfile'
import SectionTitle from '../ui/SectionTitle.vue'

const { calendar } = useProfile()
const MONTHS = ['Янв', 'Фев', 'Мар', 'Апр', 'Май', 'Июн', 'Июл', 'Авг', 'Сен', 'Окт', 'Ноя', 'Дек']
const DAYS = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс']
const SHADES = [
  'bg-[#FFFFFF0D]',
  'bg-[#C4FF6126]',
  'bg-[#C4FF614D]',
  'bg-[#C4FF6180]',
  'bg-[#C4FF61]',
]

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
        <p class="text-xs text-soft sm:text-[13px]">{{ total }} глав за последние 4 месяца</p>
        <div class="hidden items-center gap-1.5 text-[10px] text-hint sm:flex">
          <span>Меньше</span>
          <span
            v-for="(shade, idx) in SHADES"
            :key="idx"
            :class="['h-3 w-3 rounded-[3px]', shade]"
          />
          <span>Больше</span>
        </div>
      </div>
      <div class="carousel-track overflow-x-auto pb-1">
        <div class="flex min-w-max">
          <div class="mr-2 grid grid-rows-7 gap-[3px] pr-1 pt-[18px]">
            <span
              v-for="(day, idx) in DAYS"
              :key="day"
              :class="['text-[10px] leading-3 text-hint', idx % 2 === 1 ? 'invisible' : '']"
              style="height: 12px"
            >
              {{ day }}
            </span>
          </div>
          <div>
            <div class="mb-1 flex text-[10px] text-hint" style="height: 16px">
              <template v-for="(label, idx) in monthLabels" :key="label.month">
                <span
                  :style="{
                    marginLeft:
                      idx === 0
                        ? label.weekIndex * 15 + 'px'
                        : (label.weekIndex - monthLabels[idx - 1].weekIndex - 1) * 15 + 'px',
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
                    'h-3 w-3 rounded-[3px] transition-colors',
                    day ? color(day.count) : 'bg-transparent',
                  ]"
                  :title="day ? `${day.date}: ${day.count} глав(ы)` : ''"
                />
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>
