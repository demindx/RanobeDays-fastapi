<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'

const props = defineProps({
  update: {
    type: Object,
    required: true,
  },
})

const updateHref = computed(() =>
  props.update.href && props.update.href !== '#'
    ? props.update.href
    : `/novel/${props.update.novelId || props.update.id}`,
)

const isInternalLink = computed(() => updateHref.value.startsWith('/'))
</script>

<template>
  <component
    :is="isInternalLink ? RouterLink : 'a'"
    :to="isInternalLink ? updateHref : undefined"
    :href="isInternalLink ? undefined : updateHref"
    class="flex flex-col gap-2 rounded-xl border border-line/70 bg-surface/70 px-3 py-3 transition odd:hover:border-success/60 even:hover:border-accent/60 card-interactive sm:flex-row sm:items-center sm:justify-between sm:gap-3 sm:px-4"
  >
    <div class="min-w-0">
      <p class="truncate text-sm font-medium text-ink">{{ props.update.novelTitle }}</p>
      <p class="text-xs text-muted">{{ props.update.chapter }}</p>
    </div>
    <span class="shrink-0 text-xs text-muted-soft">{{ props.update.timeAgo }}</span>
  </component>
</template>
