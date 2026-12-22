<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import AppTabs from '../components/shared/AppTabs.vue'
import AppPanel from '../components/shared/AppPanel.vue'
import AppChip from '../components/shared/AppChip.vue'
import AppEmptyState from '../components/shared/AppEmptyState.vue'
import AppLoading from '../components/shared/AppLoading.vue'
import AppSectionSwitchTransition from '../components/shared/AppSectionSwitchTransition.vue'
import NovelGridCard from '../components/cards/NovelGridCard.vue'
import { useTeamPage } from '../composables/useTeamPage'

const route = useRoute()
const teamId = computed(() => String(route.params.id || 'team-1'))
const { team, members, novels, tabs, activeTab, loading, error, roleLabel } = useTeamPage(teamId)
const roleClass = (role) => {
  if (role === 'creator')
    return 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-accent'
  if (role === 'manager') return 'border-[var(--rg-border-2)] bg-[var(--rg-surface-2)] text-soft'
  return 'border-[var(--rg-border)] bg-[var(--rg-surface)] text-muted'
}
</script>

<template>
  <div class="space-y-5">
    <AppLoading v-if="loading" label="Загрузка команды..." />
    <AppEmptyState v-else-if="error">{{ error }}</AppEmptyState>
    <AppEmptyState v-else-if="!team">Команда не найдена.</AppEmptyState>
    <template v-else>
      <section class="glass-panel relative overflow-hidden p-5 sm:p-6 lg:p-7">
        <div
          class="pointer-events-none absolute -right-24 -top-36 h-[360px] w-[360px] rounded-full bg-[var(--rg-glow)] blur-3xl"
        />
        <div class="relative flex flex-col items-start gap-5 sm:flex-row sm:items-center">
          <div
            class="flex h-20 w-20 shrink-0 items-center justify-center rounded-full border-2 border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-3xl font-medium text-accent"
          >
            {{ team.name.slice(0, 1).toUpperCase() }}
          </div>
          <div class="min-w-0">
            <div class="flex flex-wrap items-center gap-2.5">
              <h1
                class="text-[26px] font-medium leading-tight text-[var(--rg-text)] sm:text-[32px]"
              >
                {{ team.name }}
              </h1>
              <AppChip :label="team.typeLabel" active />
            </div>
            <p v-if="team.shortDescription" class="mt-2 text-[13px] text-soft">
              {{ team.shortDescription }}
            </p>
            <p class="mt-2.5 text-[11px] text-muted sm:text-xs">
              {{ team.stats.membersCount }} участников · {{ team.stats.novelsCount }} новелл ·
              {{ team.stats.chaptersTotal }} глав
            </p>
          </div>
        </div>
      </section>

      <AppTabs v-model:model-value="activeTab" :tabs="tabs" />

      <AppSectionSwitchTransition>
        <template v-if="activeTab === 'about'">
          <AppPanel key="about" as="section" class="space-y-4 p-5 sm:p-6">
            <h3 class="text-[17px] font-medium text-[var(--rg-text)]">О команде</h3>
            <p
              v-if="team.description"
              class="whitespace-pre-line text-[13px] leading-7 text-soft sm:text-sm"
            >
              {{ team.description }}
            </p>
            <p v-else class="text-[13px] text-muted">Описание команды пока не заполнено.</p>
            <div class="flex flex-wrap gap-2">
              <AppChip v-if="team.createdAt" :label="`Создана: ${team.createdAt}`" size="sm" />
              <AppChip :label="`Тип: ${team.typeLabel}`" size="sm" />
            </div>
          </AppPanel>
        </template>

        <template v-else-if="activeTab === 'members'">
          <div key="members">
            <AppEmptyState v-if="!members.length" compact
              >В команде пока нет участников.</AppEmptyState
            >
            <div v-else class="grid gap-3 sm:grid-cols-2 lg:grid-cols-4 xl:grid-cols-5">
              <div
                v-for="member in members"
                :key="member.id"
                class="glass-row flex flex-col items-center gap-2 p-4 text-center"
              >
                <div
                  class="flex h-12 w-12 items-center justify-center rounded-full border border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-lg font-medium text-accent"
                >
                  {{ member.nickname.slice(0, 1).toUpperCase() }}
                </div>
                <span class="text-[13px] font-medium text-[var(--rg-text)]">{{
                  member.nickname
                }}</span>
                <span
                  :class="[
                    'rounded-full border px-2.5 py-1 text-[10px] leading-none',
                    roleClass(member.role),
                  ]"
                >
                  {{ roleLabel(member.role) }}
                </span>
              </div>
            </div>
          </div>
        </template>

        <template v-else-if="activeTab === 'novels'">
          <div key="novels">
            <AppEmptyState v-if="!novels.length" compact>У команды пока нет новелл.</AppEmptyState>
            <div v-else class="novel-grid">
              <NovelGridCard v-for="item in novels" :key="item.id" :novel="item" />
            </div>
          </div>
        </template>
      </AppSectionSwitchTransition>
    </template>
  </div>
</template>
