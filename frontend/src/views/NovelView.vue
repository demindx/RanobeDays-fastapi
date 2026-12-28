<script setup>
import { computed, ref } from 'vue'
import { RouterLink } from 'vue-router'
import { useRoute } from 'vue-router'
import AppEmptyState from '../components/shared/AppEmptyState.vue'
import AppLoading from '../components/shared/AppLoading.vue'
import AppPanel from '../components/shared/AppPanel.vue'
import AppInput from '../components/shared/AppInput.vue'
import AppSelect from '../components/shared/AppSelect.vue'
import SectionTitle from '../components/ui/SectionTitle.vue'
import NovelHero from '../components/novel/NovelHero.vue'
import NovelPageLayout from '../components/novel/NovelPageLayout.vue'
import NovelSidebar from '../components/novel/NovelSidebar.vue'
import NovelCommentsSection from '../components/novel/NovelCommentsSection.vue'
import { useNovelPage } from '../composables/useNovelPage'

const route = useRoute()
const novelId = computed(() => String(route.params.id || '1'))
const {
  novel,
  chapters,
  loading,
  error,
  selectedBookmarkId,
  readingCtaLabel,
  userRating,
  similarNovels,
  ratingBreakdown,
  chaptersTotal,
  currentChapterNumber,
  toggleBookmark,
  setUserRating,
} = useNovelPage(novelId)

const chapterSearch = ref('')
const chapterSort = ref('new')
const translatorFilter = ref('all')

const readHref = computed(() => {
  const list = novel.value?.chapters || chapters.value
  const target =
    list.find((chapter) => Number(chapter.number) === Number(currentChapterNumber.value)) || list[0]
  return target
    ? `/novel/${novel.value.id}/chapter/${target.id}`
    : `/novel/${novel.value?.id || novelId.value}`
})

const typeLabel = computed(() => novel.value?.typeLabel || 'Оригинал')
const translatorsNames = computed(() =>
  (novel.value?.translators || []).map((team) => team.name).join(' · '),
)
const infoFields = computed(() => [
  { label: 'Статус', value: novel.value?.status || '—' },
  { label: 'Год выпуска', value: novel.value?.releaseYear || '—' },
  { label: 'Тип', value: typeLabel.value },
  { label: 'Язык оригинала', value: novel.value?.originalLanguage || '—' },
  { label: 'Переводчики', value: translatorsNames.value || '—' },
  { label: 'Глав всего', value: chaptersTotal.value || '—' },
])

const translatorOptions = computed(() => {
  const teams = novel.value?.translators || []
  const base =
    teams.length > 0
      ? teams.map((team, index) => ({
          value: team.id || `team-${index}`,
          label: `Переводчик: ${team.name} · Русский`,
        }))
      : [{ value: 'all', label: 'Переводчик: не указан' }]
  return base
})
const chapterSortOptions = [
  { value: 'new', label: 'Сначала новые' },
  { value: 'old', label: 'Сначала старые' },
]

const displayedChapters = computed(() => {
  const search = chapterSearch.value.trim().toLowerCase()
  let list = [...chapters.value]
  if (search) {
    list = list.filter((chapter) =>
      `${chapter.number} ${chapter.title || ''}`.toLowerCase().includes(search),
    )
  }
  list.sort((a, b) =>
    chapterSort.value === 'new'
      ? Number(b.number) - Number(a.number)
      : Number(a.number) - Number(b.number),
  )
  return list
})

const formatDate = (value) => {
  if (!value) return ''
  const date = new Date(value)
  if (Number.isNaN(date.getTime())) return ''
  return date.toLocaleDateString('ru-RU')
}
</script>

<template>
  <div>
    <AppLoading v-if="loading" label="Загрузка новеллы..." />
    <AppEmptyState v-else-if="error">{{ error }}</AppEmptyState>
    <AppEmptyState v-else-if="!novel">Новела не найдена.</AppEmptyState>
    <div v-else class="space-y-6">
      <NovelHero
        :novel="novel"
        :read-href="readHref"
        :cta-label="readingCtaLabel"
        :bookmarked="!!selectedBookmarkId"
        :current-chapter="currentChapterNumber"
        :total-chapters="chaptersTotal"
        @toggle-bookmark="toggleBookmark"
      />

      <NovelPageLayout>
        <template #content>
          <div class="space-y-7">
            <section class="space-y-4">
              <SectionTitle title="Описание" />
              <AppPanel class="p-5 sm:p-6">
                <p
                  v-if="novel.description"
                  class="whitespace-pre-line text-[13px] leading-7 text-soft sm:text-sm"
                >
                  {{ novel.description }}
                </p>
                <div class="mt-5 grid grid-cols-2 gap-x-8 gap-y-4 md:grid-cols-3">
                  <div v-for="field in infoFields" :key="field.label">
                    <p class="text-[11px] text-hint">{{ field.label }}</p>
                    <p class="mt-1 text-[13px] text-[var(--rg-text)]">{{ field.value }}</p>
                  </div>
                </div>
              </AppPanel>
            </section>

            <section class="space-y-4">
              <SectionTitle :title="`Главы (${chaptersTotal})`" />
              <AppPanel class="p-3 sm:p-4">
                <div class="flex flex-col gap-2.5 lg:flex-row lg:flex-wrap lg:items-center">
                  <div class="relative min-w-0 flex-1 sm:max-w-[220px]">
                    <svg
                      class="pointer-events-none absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-hint"
                      viewBox="0 0 24 24"
                      fill="none"
                    >
                      <circle cx="11" cy="11" r="7" stroke="currentColor" stroke-width="1.8" />
                      <path
                        d="m16.5 16.5 4 4"
                        stroke="currentColor"
                        stroke-width="1.8"
                        stroke-linecap="round"
                      />
                    </svg>
                    <AppInput
                      v-model="chapterSearch"
                      type="search"
                      placeholder="Поиск главы…"
                      class="h-9 pl-9 text-[12px]"
                    />
                  </div>
                  <div class="w-full sm:w-[300px]">
                    <AppSelect
                      v-model="translatorFilter"
                      :options="translatorOptions"
                      variant="neutral"
                      placeholder="Переводчик"
                    />
                  </div>
                  <div class="w-full sm:w-[170px] lg:ml-auto">
                    <AppSelect
                      v-model="chapterSort"
                      :options="chapterSortOptions"
                      variant="neutral"
                    />
                  </div>
                </div>

                <AppEmptyState v-if="!displayedChapters.length" compact class="mt-4">
                  Глав пока нет.
                </AppEmptyState>
                <div v-else class="chapter-list mt-3 max-h-[372px] space-y-2 overflow-y-auto pr-1">
                  <RouterLink
                    v-for="chapter in displayedChapters"
                    :key="chapter.id"
                    :to="`/novel/${novel.id}/chapter/${chapter.id}`"
                    :class="[
                      'glass-row glass-interactive flex min-h-[54px] items-center gap-3 px-4 py-2.5',
                      chapter.isRead ? 'border-[var(--rg-active-border)]' : '',
                    ]"
                  >
                    <span
                      class="w-[74px] shrink-0 text-[13px] font-medium text-accent sm:w-[110px]"
                    >
                      Глава {{ chapter.number }}
                    </span>
                    <span
                      class="min-w-0 flex-1 truncate text-[13px] text-[var(--rg-text)] sm:text-[14px]"
                    >
                      {{ chapter.title }}
                    </span>
                    <span class="shrink-0 text-[10px] text-hint sm:text-[11px]">
                      {{ formatDate(chapter.publishedAt) }}
                    </span>
                  </RouterLink>
                </div>
              </AppPanel>
            </section>

            <NovelCommentsSection :comments="novel.comments" :count="novel.commentsCount" />
          </div>
        </template>

        <template #sidebar>
          <NovelSidebar
            :novel="novel"
            :similar-novels="similarNovels"
            :rating-breakdown="ratingBreakdown"
            :user-rating="userRating"
            @update-rating="setUserRating"
          />
        </template>
      </NovelPageLayout>
    </div>
  </div>
</template>
