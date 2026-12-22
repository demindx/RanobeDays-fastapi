<script setup>
import { computed, ref } from 'vue'
import { useProfile } from '../../composables/useProfile'
import TeamCard from './TeamCard.vue'
import AppTabs from '../shared/AppTabs.vue'
import AppEmptyState from '../shared/AppEmptyState.vue'
import NovelGridCard from '../cards/NovelGridCard.vue'
import NovelListCard from '../cards/NovelListCard.vue'
import ViewModeToggle from '../shared/ViewModeToggle.vue'
import HeartIcon from '../icons/HeartIcon.vue'
import { mapBookmarkItem } from '../../utils/mapBookmarkItem'

const { user, bookmarks, comments } = useProfile()
const activeTab = ref('teams')
const activeBookmarkId = ref(bookmarks.value[0]?.id || null)
const viewMode = ref('list')

const tabs = computed(() => [
  { key: 'teams', label: 'Команды', count: user.value?.teams?.length || 0 },
  { key: 'bookmarks', label: 'Закладки', count: user.value?.stats?.bookmarksCount || 0 },
  { key: 'comments', label: 'Комментарии', count: user.value?.stats?.commentsCount || 0 },
])
const bookmarkTabs = computed(() =>
  bookmarks.value.map((item) => ({ key: item.id, label: item.name, count: item.novels.length })),
)
const activeBookmark = computed(
  () => bookmarks.value.find((item) => item.id === activeBookmarkId.value) || null,
)
const mappedNovels = computed(() => (activeBookmark.value?.novels || []).map(mapBookmarkItem))
</script>

<template>
  <div class="glass-panel space-y-5 p-4 sm:p-5">
    <AppTabs v-model:model-value="activeTab" :tabs="tabs" />

    <template v-if="activeTab === 'teams'">
      <div v-if="user?.teams?.length" class="grid gap-3 sm:grid-cols-2 xl:grid-cols-4">
        <TeamCard v-for="team in user.teams" :id="team.id" :key="team.id" :name="team.name" />
      </div>
      <AppEmptyState v-else compact>Пользователь не состоит в командах.</AppEmptyState>
    </template>

    <template v-if="activeTab === 'bookmarks'">
      <div v-if="bookmarks.length" class="flex flex-wrap items-center justify-between gap-3">
        <AppTabs v-model:model-value="activeBookmarkId" :tabs="bookmarkTabs" />
        <ViewModeToggle v-model="viewMode" />
      </div>
      <AppEmptyState v-if="!activeBookmark">Нет активной закладки.</AppEmptyState>
      <AppEmptyState v-else-if="!activeBookmark.novels.length"
        >В этой закладке пока нет новел.</AppEmptyState
      >
      <template v-else>
        <div v-if="viewMode === 'list'" class="space-y-3">
          <NovelListCard
            v-for="(item, idx) in mappedNovels"
            :key="activeBookmark.novels[idx]?.id || idx"
            :novel="item"
          />
        </div>
        <div v-else class="novel-grid">
          <NovelGridCard
            v-for="(item, idx) in mappedNovels"
            :key="activeBookmark.novels[idx]?.id || idx"
            :novel="item"
          />
        </div>
      </template>
    </template>

    <template v-if="activeTab === 'comments'">
      <div v-if="comments.length" class="grid gap-3 lg:grid-cols-2">
        <article v-for="comment in comments" :key="comment.id" class="glass-row p-4">
          <div class="flex flex-wrap items-center gap-2 text-[10px] text-hint">
            <span>{{ new Date(comment.date).toLocaleDateString('ru-RU') }}</span
            ><span>·</span>
            <span class="text-accent">{{ comment.novelTitle }}</span>
          </div>
          <p class="mt-2 text-[13px] leading-relaxed text-soft">{{ comment.text }}</p>
          <div
            class="mt-3 inline-flex items-center gap-1.5 rounded-full border border-[var(--rg-border)] bg-[var(--rg-surface)] px-2.5 py-1 text-[10px] text-accent"
          >
            <HeartIcon class="h-3 w-3" />{{ comment.likes }}
          </div>
        </article>
      </div>
      <AppEmptyState v-else compact>Комментариев пока нет.</AppEmptyState>
    </template>
  </div>
</template>
