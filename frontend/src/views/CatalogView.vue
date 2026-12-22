<script setup>
import { computed, onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import PageHeading from '../components/ui/PageHeading.vue'
import CatalogQuickGenres from '../components/catalog/CatalogQuickGenres.vue'
import CatalogToolbar from '../components/catalog/CatalogToolbar.vue'
import CatalogFiltersDrawer from '../components/catalog/CatalogFiltersDrawer.vue'
import CatalogGrid from '../components/catalog/CatalogGrid.vue'
import CatalogList from '../components/catalog/CatalogList.vue'
import AppEmptyState from '../components/shared/AppEmptyState.vue'
import AppLoading from '../components/shared/AppLoading.vue'
import AppSectionSwitchTransition from '../components/shared/AppSectionSwitchTransition.vue'
import { useCatalogFilters } from '../composables/useCatalogFilters'
import { useAsyncState } from '../composables/useAsyncState'
import { fetchNovels } from '../api/novels'
import { fetchCategories } from '../api/categories'
import { fetchLanguages } from '../api/languages'
import { fetchCountries } from '../api/countries'
import { mapNovelsList } from '../api/mapper'

const viewMode = ref('grid')
const filtersOpen = ref(false)
const sortMode = ref('popular')
const route = useRoute()

const sortOptions = [
  { value: 'popular', label: 'Популярное' },
  { value: 'rating', label: 'По рейтингу' },
  { value: 'year', label: 'По году' },
  { value: 'title', label: 'По названию' },
]

const searchQuery = computed(() =>
  String(route.query.search || '')
    .trim()
    .toLowerCase(),
)
const novels = ref([])
const options = ref({
  releaseYears: [],
  ageRatings: [],
  genres: [],
  tags: [],
  originalLanguages: [],
  translationLanguages: [],
})
const { loading, error, run } = useAsyncState()

const uniq = (values) => Array.from(new Set(values.filter(Boolean)))
const buildOptions = (items, categories, languages, countries) => ({
  releaseYears: uniq(items.map((item) => item.releaseYear)).sort((a, b) => b - a),
  ageRatings: uniq(items.map((item) => item.ageRating)),
  genres: uniq(categories.filter((c) => c.type === 'genre').map((c) => c.name)).sort(),
  tags: uniq(categories.filter((c) => c.type === 'tag').map((c) => c.name)).sort(),
  originalLanguages: uniq(languages.map((l) => l.name)).sort(),
  translationLanguages: uniq(countries.map((c) => c.name)).sort(),
})

onMounted(async () => {
  const result = await run(() =>
    Promise.all([fetchNovels(), fetchCategories(), fetchLanguages(), fetchCountries()]),
  )
  if (!result) return
  const [novelsData, categories, languages, countries] = result
  novels.value = mapNovelsList(novelsData)
  options.value = buildOptions(novels.value, categories, languages, countries)
})

const novelsRef = computed(() => {
  const list = searchQuery.value
    ? novels.value.filter((n) => String(n.title).toLowerCase().includes(searchQuery.value))
    : novels.value
  const sorted = [...list]
  if (sortMode.value === 'rating')
    sorted.sort((a, b) => Number(b.rating || 0) - Number(a.rating || 0))
  else if (sortMode.value === 'year')
    sorted.sort((a, b) => Number(b.releaseYear || 0) - Number(a.releaseYear || 0))
  else if (sortMode.value === 'title')
    sorted.sort((a, b) => String(a.title).localeCompare(String(b.title), 'ru'))
  return sorted
})

const {
  filters,
  filteredNovels,
  activeFiltersCount,
  setReleaseYearRange,
  toggleValue,
  resetFilters,
} = useCatalogFilters(novelsRef)

const quickGenres = computed(() => options.value.genres.slice(0, 15))
const currentComponent = computed(() => (viewMode.value === 'grid' ? CatalogGrid : CatalogList))

const toggleQuick = (genre) => {
  const current = [...filters.genres.include]
  const next = current.includes(genre)
    ? current.filter((item) => item !== genre)
    : [...current, genre]
  setInclude('genres', next)
}

const clearQuick = () => setInclude('genres', [])

const setInclude = (key, values) => {
  const target = filters[key]
  const current = [...target.include]
  current
    .filter((value) => !values.includes(value))
    .forEach((value) => toggleValue(key, 'include', value))
  values
    .filter((value) => !target.include.includes(value))
    .forEach((value) => toggleValue(key, 'include', value))
}
</script>

<template>
  <div class="space-y-5">
    <PageHeading>Каталог</PageHeading>

    <CatalogQuickGenres
      :genres="quickGenres"
      :selected="filters.genres.include"
      @toggle="toggleQuick"
      @clear="clearQuick"
    />

    <div class="space-y-4">
      <CatalogToolbar
        :view-mode="viewMode"
        :sort="sortMode"
        :sort-options="sortOptions"
        :total="filteredNovels.length"
        :active-filters="activeFiltersCount"
        :filters-open="filtersOpen"
        @update:view-mode="viewMode = $event"
        @update:sort="sortMode = $event"
        @toggle-filters="filtersOpen = !filtersOpen"
      />

      <AppLoading v-if="loading" label="Загрузка каталога..." />
      <AppEmptyState v-else-if="error">{{ error }}</AppEmptyState>
      <AppEmptyState v-else-if="!filteredNovels.length">
        Ничего не найдено. Попробуйте ослабить фильтры или сбросить их.
      </AppEmptyState>
      <AppSectionSwitchTransition v-else>
        <component :is="currentComponent" :key="viewMode" :novels="filteredNovels" />
      </AppSectionSwitchTransition>
    </div>

    <CatalogFiltersDrawer
      :open="filtersOpen"
      :filters="filters"
      :options="options"
      :total="filteredNovels.length"
      @close="filtersOpen = false"
      @reset="resetFilters"
      @set-year-range="(bound, value) => setReleaseYearRange(bound, value)"
      @set-include="setInclude"
    />
  </div>
</template>
