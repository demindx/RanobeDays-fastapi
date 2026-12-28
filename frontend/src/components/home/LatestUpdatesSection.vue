<script setup>
import { computed, ref, watch } from 'vue'
import SectionTitle from '../ui/SectionTitle.vue'
import UpdateRow from '../ui/UpdateRow.vue'
import AppButton from '../shared/AppButton.vue'
import AppEmptyState from '../shared/AppEmptyState.vue'

const props = defineProps({
  updates: { type: Array, default: () => [] },
})

const visibleCount = ref(8)
const visible = computed(() => props.updates.slice(0, visibleCount.value))
const hasMore = computed(() => visibleCount.value < props.updates.length)
watch(
  () => props.updates,
  () => {
    visibleCount.value = 8
  },
)
</script>

<template>
  <section>
    <SectionTitle title="Последние обновления" mobile-title="Последние главы" />
    <AppEmptyState v-if="!props.updates.length" compact class="mt-4">
      Пока нет свежих обновлений.
    </AppEmptyState>
    <template v-else>
      <div class="mt-4 space-y-3">
        <UpdateRow v-for="item in visible" :key="item.id" :update="item" />
      </div>
      <div v-if="hasMore" class="mt-5 flex justify-center">
        <AppButton
          variant="neutral"
          class="w-[180px] text-xs"
          @click="visibleCount = props.updates.length"
        >
          Показать ещё
        </AppButton>
      </div>
    </template>
  </section>
</template>
