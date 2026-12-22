<script setup>
import ProfileHeader from '../components/profile/ProfileHeader.vue'
import ReadingCalendar from '../components/profile/ReadingCalendar.vue'
import ProfileTabs from '../components/profile/ProfileTabs.vue'
import ProfileSettingsModal from '../components/profile/ProfileSettingsModal.vue'
import { useProfile } from '../composables/useProfile'

const { isSettingsOpen, openSettings, closeSettings } = useProfile()
</script>

<template>
  <div class="flex flex-col gap-6 md:gap-7">
    <ProfileHeader @open-settings="openSettings" />
    <ReadingCalendar />
    <ProfileTabs />
    <ProfileSettingsModal :open="isSettingsOpen" @close="closeSettings" />
  </div>
</template>
