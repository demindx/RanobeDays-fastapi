<script setup>
import { ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import SearchIcon from '../icons/SearchIcon.vue'
import { debounce } from '../../utils/debounce'

const route = useRoute()
const router = useRouter()
const query = ref(String(route.query.search || ''))

const applySearch = debounce((value) => {
  if (route.name !== 'catalog') return
  const search = value || undefined
  router.replace({ query: { ...route.query, search } })
}, 300)

watch(query, (value) => applySearch(value))

const submit = () => {
  const value = query.value.trim()
  router.push({ path: '/catalog', query: value ? { search: value } : {} })
}
</script>

<template>
  <div class="relative w-full">
    <SearchIcon
      class="pointer-events-none absolute left-3.5 top-1/2 h-[18px] w-[18px] -translate-y-1/2 text-accent"
    />
    <input
      v-model="query"
      type="search"
      placeholder="Поиск по главам…"
      aria-label="Поиск по главам"
      class="h-10 w-full rounded-xl border border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] pl-10 pr-4 text-[13px] text-[var(--rg-text)] outline-none backdrop-blur-md transition placeholder:text-[var(--rg-text-2)]/70 focus:border-[var(--rg-accent)] focus:bg-[var(--rg-surface-2)] md:h-9"
      @keyup.enter="submit"
    />
  </div>
</template>
