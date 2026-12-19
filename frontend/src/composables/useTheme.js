import { computed, ref } from 'vue'

const THEME_KEY = 'ranobe-theme'
const theme = ref('dark')
let initialized = false

const readSavedTheme = () => {
  if (typeof window === 'undefined') return null
  try {
    const saved = window.localStorage.getItem(THEME_KEY)
    return saved === 'light' || saved === 'dark' ? saved : null
  } catch {
    return null
  }
}

const persistTheme = (nextTheme) => {
  if (typeof window === 'undefined') return
  try {
    window.localStorage.setItem(THEME_KEY, nextTheme)
  } catch {
    // Theme switching must still work when storage is unavailable.
  }
}

const applyTheme = (nextTheme) => {
  const resolved = nextTheme === 'light' ? 'light' : 'dark'
  theme.value = resolved
  if (typeof document !== 'undefined') {
    document.documentElement.setAttribute('data-theme', resolved)
  }
  persistTheme(resolved)
}

const initTheme = () => {
  if (initialized || typeof window === 'undefined') return
  const savedTheme = readSavedTheme()
  applyTheme(savedTheme ?? 'dark')
  initialized = true
}

export const resetThemeForTests = () => {
  initialized = false
  theme.value = 'dark'
}

export const useTheme = () => {
  initTheme()
  const isDark = computed(() => theme.value === 'dark')
  const toggleTheme = () => applyTheme(isDark.value ? 'light' : 'dark')
  return { theme, isDark, toggleTheme, setTheme: applyTheme }
}
