<script setup>
const props = defineProps({
  coverUrl: { type: String, default: '' },
  coverStyle: { type: String, default: 'from-lime-300 to-emerald-500' },
  title: { type: String, default: '' },
  roundedClass: { type: String, default: 'rounded-xl' },
})
</script>

<template>
  <div
    :class="[
      'relative aspect-[2/3] w-full overflow-hidden bg-gradient-to-br',
      props.roundedClass,
      props.coverStyle || 'from-lime-300 to-emerald-500',
    ]"
  >
    <img
      v-if="props.coverUrl"
      :src="props.coverUrl"
      :alt="props.title"
      loading="lazy"
      class="absolute inset-0 h-full w-full object-cover"
    />
    <div
      class="pointer-events-none absolute inset-0 bg-gradient-to-tr from-black/10 via-transparent to-white/15"
    />
  </div>
</template>
