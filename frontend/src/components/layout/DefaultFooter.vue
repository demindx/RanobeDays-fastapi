<script setup>
import { RouterLink } from 'vue-router'
</script>

<template>
  <footer class="glass-panel p-5 sm:p-6">
    <div class="grid gap-5 sm:grid-cols-2 lg:grid-cols-4">
      <div>
        <h3 class="text-sm font-medium text-[var(--rg-text)]">RanobeDays</h3>
        <p class="mt-1 text-xs leading-relaxed text-muted">Читай любимые новелы каждый день.</p>
      </div>
      <div>
        <p class="text-[11px] font-medium uppercase tracking-wide text-hint">Навигация</p>
        <div class="mt-2.5 space-y-1.5 text-[13px] text-soft">
          <RouterLink to="/" class="block transition hover:text-[var(--rg-text)]"
            >Главная</RouterLink
          >
          <RouterLink to="/catalog" class="block transition hover:text-[var(--rg-text)]"
            >Каталог</RouterLink
          >
          <RouterLink to="/bookmarks" class="block transition hover:text-[var(--rg-text)]"
            >Закладки</RouterLink
          >
        </div>
      </div>
      <div>
        <p class="text-[11px] font-medium uppercase tracking-wide text-hint">Поддержка</p>
        <div class="mt-2.5 space-y-1.5 text-[13px] text-soft">
          <a href="#" class="block transition hover:text-[var(--rg-text)]">FAQ</a>
          <a href="#" class="block transition hover:text-[var(--rg-text)]">Контакты</a>
          <a href="#" class="block transition hover:text-[var(--rg-text)]">Политика</a>
        </div>
      </div>
      <div class="sm:col-span-2 lg:col-span-1">
        <p class="text-[11px] font-medium uppercase tracking-wide text-hint">Соцсети</p>
        <div class="mt-2.5 flex gap-2 text-xs text-soft">
          <a
            v-for="network in ['TG', 'VK', 'YT']"
            :key="network"
            href="#"
            class="glass-control inline-flex h-8 min-w-9 items-center justify-center rounded-xl px-2.5 transition hover:border-[var(--rg-border-2)] hover:bg-[var(--rg-surface-2)]"
          >
            {{ network }}
          </a>
        </div>
      </div>
    </div>
    <div class="mt-5 border-t border-[var(--rg-border)] pt-3 text-center text-xs text-hint">
      © {{ new Date().getFullYear() }} RanobeDays. Все права защищены.
    </div>
  </footer>
</template>
