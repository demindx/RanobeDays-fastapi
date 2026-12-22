<script setup>
import { reactive, ref, watch } from 'vue'
import { useBookmarks } from '../../composables/useBookmarks'
import AppInput from '../shared/AppInput.vue'
import AppButton from '../shared/AppButton.vue'
import AppModal from '../shared/AppModal.vue'

const props = defineProps({ open: { type: Boolean, default: false } })
const emit = defineEmits(['close'])

const { bookmarks, renameBookmark, createBookmark, togglePrivacy } = useBookmarks()
const createName = ref('')
const createError = ref('')
const drafts = reactive({})
const errors = reactive({})

const syncDrafts = () => {
  bookmarks.value.forEach((bookmark) => {
    drafts[bookmark.id] = bookmark.name
  })
}
syncDrafts()

watch(
  () => props.open,
  (next) => {
    if (next) return
    createName.value = ''
    createError.value = ''
    syncDrafts()
  },
)

const handleSave = (id) => {
  const result = renameBookmark(id, drafts[id])
  errors[id] = result.ok ? '' : result.error
}
const handleCreate = () => {
  const result = createBookmark(createName.value)
  createError.value = result.ok ? '' : result.error
  if (result.ok) {
    createName.value = ''
    syncDrafts()
  }
}
</script>

<template>
  <AppModal :open="props.open" @close="emit('close')">
    <div class="mb-4 flex items-start justify-between gap-3">
      <div>
        <h3 class="text-lg font-medium text-[var(--rg-text)]">Настройки закладок</h3>
        <p class="mt-1 text-xs text-hint">Управляйте названиями и видимостью.</p>
      </div>
      <AppButton variant="neutral" size="sm" @click="emit('close')">Закрыть</AppButton>
    </div>

    <div class="space-y-2.5">
      <div v-for="bookmark in bookmarks" :key="bookmark.id" class="glass-row p-3.5">
        <div class="flex items-center gap-2.5">
          <AppInput v-model="drafts[bookmark.id]" type="text" class="flex-1" />
          <span
            class="shrink-0 rounded-full border border-[var(--rg-border)] bg-[var(--rg-surface)] px-2.5 py-1 text-[10px] text-muted"
          >
            {{ bookmark.items.length }}
          </span>
        </div>
        <p v-if="errors[bookmark.id]" class="mt-1.5 text-[11px] text-[#ff9e9e]">
          {{ errors[bookmark.id] }}
        </p>
        <div class="mt-3 flex items-center justify-between gap-2">
          <button
            type="button"
            :class="[
              'cursor-pointer rounded-full border px-3 py-1 text-[11px] font-medium transition active:scale-95',
              bookmark.isPublic
                ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-accent'
                : 'border-[#ff9e9e66] bg-[#ff9e9e14] text-[#ff9e9e]',
            ]"
            @click="togglePrivacy(bookmark.id)"
          >
            {{ bookmark.isPublic ? 'Публичная' : 'Приватная' }}
          </button>
          <AppButton
            variant="neutral"
            size="sm"
            :disabled="drafts[bookmark.id] === bookmark.name"
            @click="handleSave(bookmark.id)"
          >
            Сохранить
          </AppButton>
        </div>
      </div>
    </div>

    <div class="mt-4 space-y-2.5 border-t border-[var(--rg-border)] pt-4">
      <p class="text-xs text-muted">Новая закладка</p>
      <div class="flex gap-2">
        <AppInput
          v-model="createName"
          type="text"
          placeholder="Название"
          class="flex-1"
          @keyup.enter="handleCreate"
        />
        <AppButton variant="primary" size="sm" class="shrink-0 px-4" @click="handleCreate"
          >Создать</AppButton
        >
      </div>
      <p v-if="createError" class="text-[11px] text-[#ff9e9e]">{{ createError }}</p>
    </div>
  </AppModal>
</template>
