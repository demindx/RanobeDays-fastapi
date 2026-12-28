<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import SectionTitle from '../ui/SectionTitle.vue'
import AppPanel from '../shared/AppPanel.vue'
import CompactNovelRow from '../cards/CompactNovelRow.vue'
import { formatCount } from '../../utils/format'

const props = defineProps({
  novel: { type: Object, required: true },
  similarNovels: { type: Array, default: () => [] },
  ratingBreakdown: { type: Array, default: () => [0, 0, 0, 0, 0] },
  userRating: { type: Number, default: 0 },
})
const emit = defineEmits(['update-rating'])

const teams = computed(() => props.novel.translators || [])
const votes = computed(() => Number(props.novel.votes || 0))
const stars = computed(() => Math.max(0, Math.min(5, Math.round(Number(props.novel.rating || 0)))))
const votesText = computed(() => {
  if (!votes.value) return 'Пока нет оценок'
  return `${formatCount(votes.value)} ${votes.value === 1 ? 'оценка' : votes.value < 5 ? 'оценки' : 'оценок'}`
})
</script>

<template>
  <div class="space-y-5">
    <section v-if="props.similarNovels.length" class="space-y-4">
      <SectionTitle title="Похожие новеллы" />
      <AppPanel class="p-2.5">
        <CompactNovelRow v-for="item in props.similarNovels" :key="item.id" :novel="item" />
      </AppPanel>
    </section>

    <section v-if="teams.length" class="space-y-4">
      <SectionTitle title="Команды перевода" />
      <AppPanel class="p-3">
        <div
          v-for="(team, index) in teams"
          :key="team.id || index"
          :class="[
            'flex items-center gap-3 py-2.5 first:pt-0 last:pb-0',
            index > 0 ? 'border-t border-[var(--rg-border)]' : '',
          ]"
        >
          <div
            class="flex h-11 w-11 shrink-0 items-center justify-center rounded-full border border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-lg font-medium text-accent"
          >
            {{ String(team.name || '?').slice(0, 1) }}
          </div>
          <div class="min-w-0 flex-1">
            <p class="truncate text-[14px] font-medium text-[var(--rg-text)]">{{ team.name }}</p>
            <p class="mt-1 truncate text-[11px] text-muted">
              {{ team.subtitle || 'Перевод на русский' }}
            </p>
          </div>
          <RouterLink
            v-if="team.id"
            :to="'/team/' + team.id"
            class="glass-control inline-flex h-8 w-[92px] shrink-0 items-center justify-center rounded-xl text-[11px] text-soft transition hover:border-[var(--rg-border-2)] hover:text-[var(--rg-text)]"
          >
            Профиль
          </RouterLink>
          <span
            v-else
            class="glass-control inline-flex h-8 w-[92px] shrink-0 items-center justify-center rounded-xl text-[11px] text-soft"
          >
            Профиль
          </span>
        </div>
      </AppPanel>
    </section>

    <section class="space-y-4">
      <SectionTitle title="Оценки читателей" />
      <AppPanel class="p-5">
        <div class="flex items-start gap-5 sm:gap-7">
          <div class="w-[92px] shrink-0">
            <p class="text-[40px] font-medium leading-none text-[var(--rg-text)] sm:text-[44px]">
              {{ props.novel.rating ?? '—' }}
            </p>
            <div class="mt-2 flex items-center gap-0.5 text-[15px] leading-none">
              <button
                v-for="n in 5"
                :key="n"
                type="button"
                class="cursor-pointer transition hover:scale-110 active:scale-90"
                :class="
                  n <= (props.userRating || stars)
                    ? 'text-[var(--rg-lime)]'
                    : 'text-[var(--rg-surface-3)]'
                "
                :aria-label="`Оценка ${n}`"
                @click="emit('update-rating', n === props.userRating ? 0 : n)"
              >
                ★
              </button>
            </div>
            <p class="mt-1.5 text-[11px] text-muted">{{ votesText }}</p>
          </div>

          <div class="min-w-0 flex-1 space-y-2 pt-0.5">
            <div
              v-for="(value, index) in props.ratingBreakdown"
              :key="index"
              class="flex items-center gap-2.5"
            >
              <span class="w-2.5 shrink-0 text-[11px] leading-none text-muted">
                {{ 5 - index }}
              </span>
              <div
                class="h-1.5 min-w-0 flex-1 overflow-hidden rounded-full bg-[var(--rg-surface-3)]"
              >
                <div
                  class="h-full rounded-full bg-[var(--rg-lime)]"
                  :style="{ width: `${value}%` }"
                />
              </div>
            </div>
          </div>
        </div>
      </AppPanel>
    </section>
  </div>
</template>
