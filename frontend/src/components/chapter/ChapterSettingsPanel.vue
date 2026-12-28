<script setup>
import { computed, ref } from 'vue'
import { useClickOutside } from '../../composables/useClickOutside'
import { useChapterSettings } from '../../composables/useChapterSettings'
import AppButton from '../shared/AppButton.vue'
import CloseIcon from '../icons/CloseIcon.vue'

const props = defineProps({ open: { type: Boolean, default: false } })
const emit = defineEmits(['close'])

const rootRef = ref(null)
const {
  settings,
  fontOptions,
  bgPresets,
  widthMin,
  widthMax,
  widthStep,
  currentFont,
  setFont,
  setFontSize,
  setBgColor,
  setContentWidth,
  reset,
} = useChapterSettings()

const close = () => emit('close')
useClickOutside(rootRef, () => props.open, close)

const previewStyle = computed(() => ({
  fontFamily: currentFont()?.family || 'Inter, sans-serif',
  fontSize: `${Math.min(settings.value.fontSize, 20)}px`,
  lineHeight: 1.6,
}))
</script>

<template>
  <Teleport to="body">
    <div
      :class="[
        'fixed inset-0 z-50 transition-opacity duration-300',
        props.open ? 'pointer-events-auto opacity-100' : 'pointer-events-none opacity-0',
      ]"
    >
      <div class="absolute inset-0 bg-black/60 backdrop-blur-sm" @click="close" />
      <aside
        ref="rootRef"
        :class="[
          'glass-sheet absolute inset-x-0 bottom-0 flex max-h-[88vh] flex-col overflow-hidden rounded-t-[24px] transition-transform duration-300 sm:inset-x-auto sm:inset-y-0 sm:right-0 sm:h-full sm:max-h-none sm:w-full sm:max-w-[400px] sm:rounded-none sm:rounded-l-[24px]',
          props.open
            ? 'translate-y-0 sm:translate-x-0'
            : 'translate-y-full sm:translate-y-0 sm:translate-x-full',
        ]"
      >
        <div
          class="flex items-center justify-between gap-3 border-b border-[var(--rg-border)] px-5 py-4"
        >
          <h3 class="text-lg font-medium text-[var(--rg-text)]">Настройки чтения</h3>
          <button
            type="button"
            class="rg-icon-button h-9 w-9 rounded-full"
            aria-label="Закрыть настройки"
            @click="close"
          >
            <CloseIcon class="h-4 w-4" />
          </button>
        </div>

        <div class="min-h-0 flex-1 space-y-6 overflow-y-auto px-5 py-5">
          <div>
            <label class="mb-2.5 block text-xs text-muted">Шрифт</label>
            <div class="grid grid-cols-2 gap-2">
              <button
                v-for="font in fontOptions"
                :key="font.value"
                type="button"
                :class="[
                  'rounded-xl border px-3 py-2.5 text-left text-xs backdrop-blur-md transition',
                  settings.fontFamily === font.value
                    ? 'border-[var(--rg-active-border)] bg-[var(--rg-active-bg)] text-accent'
                    : 'border-[var(--rg-border)] bg-[var(--rg-surface)] text-soft hover:border-[var(--rg-border-2)] hover:bg-[var(--rg-surface-2)]',
                ]"
                :style="{ fontFamily: font.family }"
                @click="setFont(font.value)"
              >
                {{ font.label }}
              </button>
            </div>
          </div>

          <div>
            <div class="mb-2.5 flex items-center justify-between">
              <label class="text-xs text-muted">Размер шрифта</label>
              <span class="text-xs font-medium text-accent">{{ settings.fontSize }} px</span>
            </div>
            <div class="flex items-center gap-2.5">
              <button
                type="button"
                class="rg-icon-button h-9 w-9"
                @click="setFontSize(settings.fontSize - 1)"
              >
                −
              </button>
              <input
                type="range"
                min="12"
                max="28"
                :value="settings.fontSize"
                class="h-1.5 flex-1 cursor-pointer appearance-none rounded-full bg-[var(--rg-surface-3)] accent-[var(--rg-lime)]"
                @input="setFontSize(Number($event.target.value))"
              />
              <button
                type="button"
                class="rg-icon-button h-9 w-9"
                @click="setFontSize(settings.fontSize + 1)"
              >
                +
              </button>
            </div>
          </div>

          <div>
            <div class="mb-2.5 flex items-center justify-between">
              <label class="text-xs text-muted">Ширина текста</label>
              <span class="text-xs font-medium text-accent">{{ settings.contentWidth }} px</span>
            </div>
            <div class="flex items-center gap-2.5">
              <button
                type="button"
                class="rg-icon-button h-9 w-9"
                @click="setContentWidth(settings.contentWidth - widthStep)"
              >
                −
              </button>
              <input
                type="range"
                :min="widthMin"
                :max="widthMax"
                :step="widthStep"
                :value="settings.contentWidth"
                class="h-1.5 flex-1 cursor-pointer appearance-none rounded-full bg-[var(--rg-surface-3)] accent-[var(--rg-lime)]"
                @input="setContentWidth(Number($event.target.value))"
              />
              <button
                type="button"
                class="rg-icon-button h-9 w-9"
                @click="setContentWidth(settings.contentWidth + widthStep)"
              >
                +
              </button>
            </div>
          </div>

          <div>
            <label class="mb-3 block text-xs text-muted">Цвет фона</label>
            <div class="flex items-start gap-4">
              <button
                v-for="preset in bgPresets"
                :key="preset.value"
                type="button"
                class="flex cursor-pointer flex-col items-center gap-1.5"
                @click="setBgColor(preset.value)"
              >
                <span
                  :class="[
                    'flex h-11 w-11 items-center justify-center rounded-full border-2 text-base font-medium transition',
                    settings.bgColor === preset.value
                      ? 'scale-105 border-[var(--rg-lime)]'
                      : 'border-[var(--rg-border-2)] opacity-75 hover:opacity-100',
                  ]"
                  :style="{ backgroundColor: preset.bg, color: preset.text }"
                >
                  A
                </span>
                <span
                  :class="[
                    'text-[10px]',
                    settings.bgColor === preset.value ? 'text-accent' : 'text-hint',
                  ]"
                >
                  {{ preset.label }}
                </span>
              </button>
            </div>
          </div>

          <div class="glass-row flex flex-col p-4">
            <p class="text-[10px] text-hint">Предпросмотр</p>
            <p class="mt-2 min-h-[132px] text-soft" :style="previewStyle">
              Пепел ещё не остыл, а над столицей уже поднимался новый рассвет. Наследник смотрел на
              город и понимал: сегодня всё изменится.
            </p>
            <p class="mt-3 text-[10px] text-hint">
              {{ currentFont()?.label || settings.fontFamily }} · {{ settings.fontSize }} px ·
              {{ settings.contentWidth }} px
            </p>
          </div>
          <p class="-mt-2 text-[10px] text-hint">Изменения сохраняются автоматически</p>
        </div>

        <div class="flex gap-2.5 border-t border-[var(--rg-border)] px-5 py-4">
          <AppButton variant="neutral" block class="h-11 flex-1" @click="reset">Сбросить</AppButton>
          <AppButton variant="primary" block class="h-11 flex-1" @click="close">Готово</AppButton>
        </div>
      </aside>
    </div>
  </Teleport>
</template>
