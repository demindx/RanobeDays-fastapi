<script setup>
import { nextTick, onMounted, ref, watch } from 'vue'

const props = defineProps({
  tabs: {
    type: Array,
    default: () => [],
  },
  modelValue: {
    type: [String, Number],
    default: '',
  },
})

const emit = defineEmits(['update:modelValue'])

const barRef = ref(null)
const labelRefs = ref({})
const indicatorLeft = ref(0)
const indicatorWidth = ref(0)

const setLabelRef = (key) => (el) => {
  if (el) labelRefs.value[key] = el
}

const recalcIndicator = () => {
  requestAnimationFrame(() => {
    const bar = barRef.value
    const label = labelRefs.value[props.modelValue]
    if (!bar || !label) return

    const barRect = bar.getBoundingClientRect()
    const labelRect = label.getBoundingClientRect()
    indicatorLeft.value = labelRect.left - barRect.left
    indicatorWidth.value = labelRect.width
  })
}

const select = (key) => {
  emit('update:modelValue', key)
  nextTick(recalcIndicator)
}

onMounted(() => {
  recalcIndicator()
})

watch(
  () => props.tabs,
  () => {
    nextTick(recalcIndicator)
  },
  { deep: true },
)
</script>

<template>
  <div ref="barRef" class="relative flex overflow-x-auto border-b border-line-subtle">
    <button
      v-for="tab in props.tabs"
      :key="tab.key"
      type="button"
      :class="[
        'shrink-0 px-5 py-3 text-sm font-medium transition-colors',
        tab.key === props.modelValue
          ? 'text-accent-content'
          : 'text-muted hover:text-ink-secondary',
      ]"
      @click="select(tab.key)"
    >
      <span :ref="setLabelRef(tab.key)" class="inline-flex items-center">
        {{ tab.label }}
        <span
          v-if="tab.count != null"
          class="ml-1.5 rounded-full px-1.5 py-0.5 text-xs"
          :class="
            tab.key === props.modelValue
              ? 'bg-accent/15 text-accent-content'
              : 'bg-surface-soft text-muted'
          "
        >
          {{ tab.count }}
        </span>
      </span>
    </button>

    <span
      class="absolute bottom-0 h-0.5 rounded-full bg-accent transition-all duration-300 ease-out"
      :style="{
        left: indicatorLeft + 'px',
        width: indicatorWidth + 'px',
      }"
    />
  </div>
</template>
