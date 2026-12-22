<script setup>
import AppChip from '../shared/AppChip.vue'
import FilterMultiSelect from './FilterMultiSelect.vue'
import AppButton from '../shared/AppButton.vue'

const props = defineProps({
  open: { type: Boolean, default: false },
  filters: { type: Object, required: true },
  options: { type: Object, required: true },
  total: { type: Number, default: 0 },
})
const emit = defineEmits(['close', 'reset', 'set-year-range', 'set-include'])

const inputClass =
  'glass-control h-11 w-full rounded-xl px-3.5 text-[13px] text-[var(--rg-text)] outline-none placeholder:text-hint focus:border-[var(--rg-border-2)]'

const toggleAge = (rating) => {
  const current = props.filters.ageRatings.include
  emit(
    'set-include',
    'ageRatings',
    current.includes(rating) ? current.filter((item) => item !== rating) : [...current, rating],
  )
}
</script>

<template>
  <Teleport to="body">
    <Transition
      enter-active-class="transition duration-200 ease-out"
      enter-from-class="opacity-0"
      enter-to-class="opacity-100"
      leave-active-class="transition duration-150 ease-in"
      leave-from-class="opacity-100"
      leave-to-class="opacity-0"
    >
      <div v-if="props.open" class="fixed inset-0 z-50">
        <div class="absolute inset-0 bg-black/60 backdrop-blur-sm" @click="emit('close')" />

        <aside
          class="glass-sheet absolute inset-x-0 bottom-0 z-10 flex max-h-[88vh] flex-col overflow-hidden rounded-t-[24px] sm:inset-x-auto sm:inset-y-0 sm:right-0 sm:h-full sm:max-h-none sm:w-full sm:max-w-[400px] sm:rounded-none sm:rounded-l-[24px]"
          role="dialog"
          aria-modal="true"
          aria-label="Фильтры"
        >
          <header
            class="flex items-center justify-between gap-3 border-b border-[var(--rg-border)] px-5 py-4"
          >
            <h2 class="text-xl font-medium text-[var(--rg-text)]">Фильтры</h2>
            <button
              type="button"
              class="rg-icon-button h-9 w-9 rounded-full"
              aria-label="Закрыть фильтры"
              @click="emit('close')"
            >
              <svg class="h-4 w-4" viewBox="0 0 24 24" fill="none">
                <path
                  d="M6 6L18 18M18 6L6 18"
                  stroke="currentColor"
                  stroke-width="1.8"
                  stroke-linecap="round"
                />
              </svg>
            </button>
          </header>

          <div class="min-h-0 flex-1 space-y-5 overflow-y-auto px-5 py-5">
            <section>
              <label class="mb-2 block text-xs text-muted">Год выпуска</label>
              <div class="grid grid-cols-2 gap-3">
                <input
                  :value="props.filters.releaseYearRange.from"
                  type="number"
                  inputmode="numeric"
                  placeholder="2020"
                  min="1900"
                  max="2100"
                  :class="inputClass"
                  @input="emit('set-year-range', 'from', $event.target.value)"
                />
                <input
                  :value="props.filters.releaseYearRange.to"
                  type="number"
                  inputmode="numeric"
                  placeholder="2026"
                  min="1900"
                  max="2100"
                  :class="inputClass"
                  @input="emit('set-year-range', 'to', $event.target.value)"
                />
              </div>
            </section>

            <section v-if="props.options.ageRatings.length">
              <label class="mb-2 block text-xs text-muted">Возрастной рейтинг</label>
              <div class="flex flex-wrap gap-2">
                <AppChip
                  v-for="rating in props.options.ageRatings"
                  :key="rating"
                  as="button"
                  :label="rating"
                  :active="props.filters.ageRatings.include.includes(rating)"
                  @click="toggleAge(rating)"
                />
              </div>
            </section>

            <FilterMultiSelect
              label="Жанры"
              :options="props.options.genres"
              :model-value="props.filters.genres.include"
              placeholder="Все жанры"
              @update:model-value="emit('set-include', 'genres', $event)"
            />

            <FilterMultiSelect
              label="Теги"
              :options="props.options.tags"
              :model-value="props.filters.tags.include"
              placeholder="Все теги"
              @update:model-value="emit('set-include', 'tags', $event)"
            />

            <FilterMultiSelect
              label="Язык оригинала"
              :options="props.options.originalLanguages"
              :model-value="props.filters.originalLanguages.include"
              placeholder="Любой язык"
              @update:model-value="emit('set-include', 'originalLanguages', $event)"
            />

            <FilterMultiSelect
              label="Язык перевода"
              :options="props.options.translationLanguages"
              :model-value="props.filters.translationLanguages.include"
              placeholder="Любой язык"
              @update:model-value="emit('set-include', 'translationLanguages', $event)"
            />
          </div>

          <footer class="flex gap-3 border-t border-[var(--rg-border)] px-5 py-4">
            <AppButton variant="neutral" block class="h-11 flex-1" @click="emit('reset')">
              Сбросить
            </AppButton>
            <AppButton variant="primary" block class="h-11 flex-1" @click="emit('close')">
              Показать {{ props.total }}
            </AppButton>
          </footer>
        </aside>
      </div>
    </Transition>
  </Teleport>
</template>
