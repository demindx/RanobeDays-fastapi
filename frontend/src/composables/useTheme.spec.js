import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { resetThemeForTests, useTheme } from './useTheme'

describe('useTheme', () => {
  beforeEach(() => {
    window.localStorage.clear()
    document.documentElement.removeAttribute('data-theme')
    resetThemeForTests()
  })

  afterEach(() => {
    vi.restoreAllMocks()
  })

  it('defaults to dark theme and sets data-theme attribute', () => {
    const { theme, isDark } = useTheme()

    expect(theme.value).toBe('dark')
    expect(isDark.value).toBe(true)
    expect(document.documentElement.getAttribute('data-theme')).toBe('dark')
  })

  it('restores saved light theme from localStorage', () => {
    window.localStorage.setItem('ranobe-theme', 'light')

    const { theme, isDark } = useTheme()

    expect(theme.value).toBe('light')
    expect(isDark.value).toBe(false)
    expect(document.documentElement.getAttribute('data-theme')).toBe('light')
  })

  it('falls back to dark theme when stored value is invalid', () => {
    window.localStorage.setItem('ranobe-theme', 'sepia')

    const { theme, isDark } = useTheme()

    expect(theme.value).toBe('dark')
    expect(isDark.value).toBe(true)
    expect(document.documentElement.getAttribute('data-theme')).toBe('dark')
  })

  it('toggles theme and persists the change', () => {
    const { theme, isDark, toggleTheme } = useTheme()

    toggleTheme()
    expect(theme.value).toBe('light')
    expect(isDark.value).toBe(false)
    expect(document.documentElement.getAttribute('data-theme')).toBe('light')
    expect(window.localStorage.getItem('ranobe-theme')).toBe('light')

    toggleTheme()
    expect(theme.value).toBe('dark')
    expect(isDark.value).toBe(true)
    expect(document.documentElement.getAttribute('data-theme')).toBe('dark')
    expect(window.localStorage.getItem('ranobe-theme')).toBe('dark')
  })

  it('handles localStorage errors gracefully', () => {
    vi.spyOn(Storage.prototype, 'getItem').mockImplementation(() => {
      throw new Error('storage blocked')
    })
    vi.spyOn(Storage.prototype, 'setItem').mockImplementation(() => {
      throw new Error('storage blocked')
    })

    const { theme, toggleTheme } = useTheme()
    expect(theme.value).toBe('dark')

    expect(() => toggleTheme()).not.toThrow()
    expect(theme.value).toBe('light')
    expect(document.documentElement.getAttribute('data-theme')).toBe('light')
  })
})
