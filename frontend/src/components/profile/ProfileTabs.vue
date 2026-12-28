<script setup>
import { computed, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useProfile } from '../../composables/useProfile'
import { useBookmarks } from '../../composables/useBookmarks'
import TeamCard from './TeamCard.vue'
import ProfileCommentCard from './ProfileCommentCard.vue'
import SectionTitle from '../ui/SectionTitle.vue'
import AppTabs from '../shared/AppTabs.vue'
import AppEmptyState from '../shared/AppEmptyState.vue'
import BookmarksCollection from '../bookmarks/BookmarksCollection.vue'

const route = useRoute()
const router = useRouter()
const { user, comments } = useProfile()
const { bookmarks, allItems } = useBookmarks()

const VALID_TABS = ['teams', 'bookmarks', 'comments']
const tabFromQuery = () => {
  const value = String(route.query.tab || '')
  return VALID_TABS.includes(value) ? value : 'teams'
}
const activeTab = ref(tabFromQuery())

watch(
  () => route.query.tab,
  () => {
    activeTab.value = tabFromQuery()
  },
)

const setTab = (tab) => {
  activeTab.value = tab
  const query = { ...route.query }
  if (tab === 'teams') delete query.tab
  else query.tab = tab
  router.replace({ query })
}

const tabs = computed(() => [
  { key: 'teams', label: 'Команды', count: user.value?.teams?.length || 0 },
  { key: 'bookmarks', label: 'Закладки', count: user.value?.stats?.bookmarksCount || 0 },
  { key: 'comments', label: 'Комментарии', count: user.value?.stats?.commentsCount || 0 },
])

const ownComments = computed(() => comments.value)
const bookmarksSummary = computed(() => {
  const total = allItems.value.length
  const folders = bookmarks.value.length
  return `${total} новелл · ${folders} папки`
})
</script>

<template>
  <div class="space-y-6 md:space-y-7">
    <template v-if="activeTab === 'teams'">
      <section class="glass-panel space-y-5 p-4 sm:p-5">
        <AppTabs :model-value="activeTab" :tabs="tabs" @update:model-value="setTab" />
        <div class="border-t border-[var(--rg-border)] pt-4 sm:pt-5">
          <div v-if="user?.teams?.length" class="grid gap-3 sm:grid-cols-2 xl:grid-cols-4">
            <TeamCard
              v-for="team in user.teams"
              :id="team.id"
              :key="team.id"
              :name="team.name"
              :member-count="team.memberCount || 0"
            />
          </div>
          <AppEmptyState v-else compact>Пользователь не состоит в командах.</AppEmptyState>
        </div>
      </section>

      <section class="space-y-4">
        <SectionTitle title="Последние комментарии" />
        <div v-if="ownComments.length" class="grid gap-4 lg:grid-cols-2">
          <ProfileCommentCard
            v-for="comment in ownComments.slice(0, 2)"
            :key="comment.id"
            :comment="comment"
          />
        </div>
        <AppEmptyState v-else compact>Комментариев пока нет.</AppEmptyState>
      </section>
    </template>

    <template v-else-if="activeTab === 'bookmarks'">
      <div class="space-y-4">
        <div class="hidden md:block">
          <SectionTitle title="Мои закладки" />
        </div>
        <div class="md:hidden">
          <h1 class="text-[26px] font-semibold leading-tight text-[var(--rg-text)]">
            Мои закладки
          </h1>
          <p class="mt-1 text-[11px] text-muted">{{ bookmarksSummary }}</p>
        </div>
        <BookmarksCollection />
      </div>
    </template>

    <template v-else-if="activeTab === 'comments'">
      <div class="space-y-4">
        <div class="hidden md:block">
          <SectionTitle title="Комментарии" />
        </div>
        <div class="md:hidden">
          <h1 class="text-[26px] font-semibold leading-tight text-[var(--rg-text)]">Комментарии</h1>
          <p class="mt-1 text-[11px] text-muted">
            {{ user?.stats?.commentsCount || ownComments.length }} комментария
          </p>
        </div>
        <AppTabs :model-value="activeTab" :tabs="tabs" @update:model-value="setTab" />
        <div v-if="ownComments.length" class="grid gap-4 lg:grid-cols-2">
          <ProfileCommentCard v-for="comment in ownComments" :key="comment.id" :comment="comment" />
        </div>
        <AppEmptyState v-else compact>Комментариев пока нет.</AppEmptyState>
      </div>
    </template>
  </div>
</template>
