<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import AppEmptyState from '../components/shared/AppEmptyState.vue'
import AppLoading from '../components/shared/AppLoading.vue'
import AppSectionSwitchTransition from '../components/shared/AppSectionSwitchTransition.vue'
import NovelHero from '../components/novel/NovelHero.vue'
import NovelPageLayout from '../components/novel/NovelPageLayout.vue'
import NovelSidebar from '../components/novel/NovelSidebar.vue'
import NovelTabs from '../components/novel/NovelTabs.vue'
import NovelDescriptionTab from '../components/novel/NovelDescriptionTab.vue'
import NovelChaptersTab from '../components/novel/NovelChaptersTab.vue'
import { useNovelPage } from '../composables/useNovelPage'

const route = useRoute()
const novelId = computed(() => String(route.params.id || '1'))
const {
  novel,
  loading,
  error,
  activeTab,
  bookmarkOptions,
  selectedBookmarkId,
  readingCtaLabel,
  userRating,
  setActiveTab,
  selectBookmark,
  removeFromBookmarks,
  setUserRating,
} = useNovelPage(novelId)

const currentTab = computed(() =>
  activeTab.value === 'description' ? NovelDescriptionTab : NovelChaptersTab,
)
const readHref = computed(() => {
  const first = novel.value?.chapters?.[0]
  if (first) return `/novel/${novel.value.id}/chapter/${first.id}`
  return `/novel/${novel.value?.id || novelId.value}`
})
</script>

<template>
  <div>
    <AppLoading v-if="loading" label="Загрузка новеллы..." />
    <AppEmptyState v-else-if="error">{{ error }}</AppEmptyState>
    <AppEmptyState v-else-if="!novel">Новела не найдена.</AppEmptyState>
    <div v-else class="space-y-6">
      <NovelHero :novel="novel" :read-href="readHref" :cta-label="readingCtaLabel" />
      <NovelPageLayout>
        <template #content>
          <div class="space-y-4">
            <NovelTabs
              :active-tab="activeTab"
              :chapters-count="novel.chapters?.length || 0"
              @change="setActiveTab"
            />
            <AppSectionSwitchTransition>
              <component
                :is="currentTab"
                :key="activeTab"
                :novel="activeTab === 'description' ? novel : undefined"
                :novel-id="activeTab === 'chapters' ? novelId : undefined"
                :chapters="activeTab === 'chapters' ? novel.chapters : undefined"
              />
            </AppSectionSwitchTransition>
          </div>
        </template>
        <template #sidebar>
          <NovelSidebar
            :novel="novel"
            :read-href="readHref"
            :bookmark-options="bookmarkOptions"
            :selected-bookmark-id="selectedBookmarkId"
            :reading-cta-label="readingCtaLabel"
            :user-rating="userRating"
            @update-rating="setUserRating"
            @update-bookmark="selectBookmark"
            @remove-bookmark="removeFromBookmarks"
          />
        </template>
      </NovelPageLayout>
    </div>
  </div>
</template>
