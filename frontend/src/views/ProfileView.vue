<script setup>
import { computed, onBeforeUnmount, watch } from 'vue'
import { useRoute } from 'vue-router'
import { useAuth } from '../composables/useAuth'
import ProfileHeader from '../components/profile/ProfileHeader.vue'
import ReadingCalendar from '../components/profile/ReadingCalendar.vue'
import ProfileTabs from '../components/profile/ProfileTabs.vue'
import ProfileSettings from '../components/profile/ProfileSettings.vue'
import { useProfile } from '../composables/useProfile'

const route = useRoute()
const { user } = useAuth()
const { isSettingsOpen, openSettings, closeSettings, loadTeams } = useProfile()
const showCalendar = computed(() => !['bookmarks', 'comments'].includes(route.query.tab))
const hideMobileHeader = computed(() => isSettingsOpen.value || !showCalendar.value)

watch(
  () => user.value?.email,
  () => {
    loadTeams()
  },
  { immediate: true },
)

const toggleSettings = () => {
  if (isSettingsOpen.value) closeSettings()
  else openSettings()
}

onBeforeUnmount(() => {
  closeSettings()
})
</script>

<template>
  <div class="flex flex-col gap-6 md:gap-7">
    <ProfileHeader
      :class="hideMobileHeader ? 'hidden md:block' : ''"
      :settings-open="isSettingsOpen"
      @open-settings="toggleSettings"
    />

    <ProfileSettings v-if="isSettingsOpen" @close="closeSettings" />

    <template v-else>
      <ReadingCalendar v-if="showCalendar" />
      <ProfileTabs />
    </template>
  </div>
</template>
