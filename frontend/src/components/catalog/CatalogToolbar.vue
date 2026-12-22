<script setup>
import SortDropdown from './SortDropdown.vue'
import ViewModeToggle from '../shared/ViewModeToggle.vue'

const props = defineProps({
  viewMode: { type: String, required: true },
  sort: { type: String, default: 'popular' },
  sortOptions: { type: Array, default: () => [] },
  total: { type: Number, default: 0 },
  activeFilters: { type: Number, default: 0 },
  filtersOpen: { type: Boolean, default: false },
})
const emit = defineEmits(['update:viewMode', 'update:sort', 'toggle-filters'])
</script>

<template>
  <div class="flex flex-wrap items-center justify-between gap-3">
    <div class="flex min-w-0 flex-wrap items-center gap-3">
      <SortDropdown
        :model-value="props.sort"
        :options="props.sortOptions"
        @update:model-value="emit('update:sort', $event)"
      />
      <p class="text-[11px] text-muted">
        Найдено: {{ props.total }}
        <span v-if="props.activeFilters"> · фильтров: {{ props.activeFilters }}</span>
      </p>
    </div>

    <div class="flex items-center gap-2.5">
      <ViewModeToggle
        :model-value="props.viewMode"
        @update:model-value="emit('update:viewMode', $event)"
      />

      <button
        type="button"
        :class="[
          'inline-flex h-9 cursor-pointer items-center gap-2 rounded-xl border px-3.5 text-[12px] backdrop-blur-md transition active:scale-[0.97]',
          props.filtersOpen || props.activeFilters
            ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-accent'
            : 'glass-control text-soft hover:border-[var(--rg-border-2)] hover:bg-[var(--rg-surface-2)]',
        ]"
        @click="emit('toggle-filters')"
      >
        <svg class="h-4 w-4" viewBox="0 0 18 18" fill="none">
          <path
            d="M3 4.5H15L10.5 9.5V14L7.5 13V9.5L3 4.5Z"
            stroke="currentColor"
            stroke-width="1.5"
            stroke-linecap="round"
            stroke-linejoin="round"
          />
        </svg>
        <span>Фильтры</span>
        <span
          v-if="props.activeFilters"
          class="rounded-full bg-[var(--rg-active-bg)] px-1.5 py-0.5 text-[10px] leading-none"
        >
          {{ props.activeFilters }}
        </span>
      </button>
    </div>
  </div>
</template>
