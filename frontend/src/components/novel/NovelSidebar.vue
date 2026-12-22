<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import SectionTitle from '../ui/SectionTitle.vue'
import AppPanel from '../shared/AppPanel.vue'
import AppSelect from '../shared/AppSelect.vue'
import AppChip from '../shared/AppChip.vue'

const props = defineProps({
  novel: { type: Object, required: true },
  readHref: { type: String, default: '' },
  bookmarkOptions: { type: Array, default: () => [] },
  selectedBookmarkId: { type: String, default: '' },
  readingCtaLabel: { type: String, default: 'Читать' },
  userRating: { type: Number, default: 0 },
})
const emit = defineEmits(['update-bookmark', 'remove-bookmark', 'update-rating'])

const teams = computed(() =>
  (props.novel.translators || []).map((item) =>
    typeof item === 'string' ? { id: '', name: item } : item,
  ),
)
</script>

<template>
  <div class="space-y-5">
    <section class="space-y-4">
      <SectionTitle title="Закладка" />
      <AppPanel class="space-y-3 p-4">
        <AppSelect
          :model-value="props.selectedBookmarkId"
          :options="props.bookmarkOptions"
          placeholder="Выберите закладку"
          :action-label="props.selectedBookmarkId ? 'Убрать из закладок' : ''"
          @update:model-value="emit('update-bookmark', $event)"
          @action="emit('remove-bookmark')"
        />
        <RouterLink
          :to="props.readHref || `/novel/${props.novel.id}`"
          class="glass-primary flex h-11 items-center justify-center rounded-xl text-[13px] font-medium transition hover:brightness-105 active:scale-[0.98]"
        >
          {{ props.readingCtaLabel }}
        </RouterLink>
      </AppPanel>
    </section>

    <section class="space-y-4">
      <SectionTitle title="Оценки читателей" />
      <AppPanel class="p-4">
        <div class="flex items-center justify-between gap-4">
          <div>
            <p class="text-[32px] font-medium leading-none text-[var(--rg-text)]">
              {{ props.novel.rating || '—' }}
            </p>
            <p class="mt-2 text-[10px] text-hint">{{ props.novel.chapters?.length || 0 }} глав</p>
          </div>
          <div class="text-right">
            <div class="flex items-center justify-end gap-1">
              <button
                v-for="n in 5"
                :key="n"
                type="button"
                class="cursor-pointer text-xl leading-none transition hover:scale-110 active:scale-90"
                :class="n <= props.userRating ? 'text-accent' : 'text-hint'"
                :aria-label="`Оценка ${n}`"
                @click="emit('update-rating', n === props.userRating ? 0 : n)"
              >
                {{ n <= props.userRating ? '★' : '☆' }}
              </button>
            </div>
            <p class="mt-2 text-[10px] text-hint">
              {{ props.userRating ? `Ваша оценка: ${props.userRating}` : 'Оцените новеллу' }}
            </p>
          </div>
        </div>
      </AppPanel>
    </section>

    <section v-if="teams.length" class="space-y-4">
      <SectionTitle title="Команды перевода" />
      <AppPanel class="space-y-2 p-3">
        <component
          :is="team.id ? RouterLink : 'div'"
          v-for="(team, idx) in teams"
          :key="team.id || idx"
          :to="team.id ? '/team/' + team.id : undefined"
          class="glass-interactive flex items-center gap-3 rounded-2xl p-2.5"
        >
          <div
            class="flex h-9 w-9 shrink-0 items-center justify-center rounded-full border border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-xs font-medium text-accent"
          >
            {{ String(team.name || '?').slice(0, 1) }}
          </div>
          <div class="min-w-0 flex-1">
            <p class="truncate text-[13px] font-medium text-[var(--rg-text)]">{{ team.name }}</p>
            <p class="mt-0.5 text-[10px] text-hint">Команда перевода</p>
          </div>
          <span v-if="team.id" class="text-hint">›</span>
        </component>
      </AppPanel>
    </section>

    <section class="space-y-4">
      <SectionTitle title="Информация" />
      <AppPanel class="space-y-2.5 p-4 text-xs">
        <div class="flex flex-wrap gap-2">
          <AppChip v-if="props.novel.status" :label="props.novel.status" active size="sm" />
          <AppChip v-if="props.novel.ageRating" :label="props.novel.ageRating" size="sm" />
          <AppChip
            v-if="props.novel.releaseYear"
            :label="String(props.novel.releaseYear)"
            size="sm"
          />
        </div>
        <p v-if="props.novel.originalLanguage" class="text-muted">
          Язык оригинала: <span class="text-soft">{{ props.novel.originalLanguage }}</span>
        </p>
        <p v-if="props.novel.translationLanguage" class="text-muted">
          Язык перевода: <span class="text-soft">{{ props.novel.translationLanguage }}</span>
        </p>
      </AppPanel>
    </section>
  </div>
</template>
