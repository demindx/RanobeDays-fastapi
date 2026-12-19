<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import SectionTitle from '../ui/SectionTitle.vue'
import AppEmptyState from '../shared/AppEmptyState.vue'

const props = defineProps({
  items: {
    type: Array,
    default: () => [],
  },
})

const resolvedItems = computed(() =>
  props.items.map((item) => ({
    ...item,
    href: item.href && item.href !== '#' ? item.href : `/novel/${item.novelId || item.id}`,
  })),
)
</script>

<template>
  <section class="space-y-4">
    <SectionTitle title="Вам может понравиться" subtitle="Персональные рекомендации" />

    <AppEmptyState v-if="!props.items.length" compact> Пока нет рекомендаций. </AppEmptyState>

    <div v-else class="space-y-2">
      <component
        :is="item.href.startsWith('/') ? RouterLink : 'a'"
        v-for="(item, index) in resolvedItems"
        :key="item.id"
        :to="item.href.startsWith('/') ? item.href : undefined"
        :href="item.href.startsWith('/') ? undefined : item.href"
        :class="[
          'block rounded-xl border border-line/70 bg-surface/70 p-3 transition card-interactive',
          index % 3 === 0
            ? 'hover:border-success/60'
            : index % 3 === 1
              ? 'hover:border-accent/60'
              : 'hover:border-success/60',
        ]"
      >
        <h3 class="line-clamp-2 text-sm font-semibold text-ink">{{ item.title }}</h3>
        <p class="mt-1 text-xs text-muted">{{ item.genre }} • ★ {{ item.rating }}</p>
      </component>
    </div>
  </section>
</template>
