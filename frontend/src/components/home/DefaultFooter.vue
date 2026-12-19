<template>
  <footer class="rounded-2xl border border-line/70 bg-surface/80 p-4 sm:p-5">
    <div class="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
      <div>
        <h3 class="text-sm font-semibold text-ink">RanobeDays</h3>
        <p class="mt-1 text-xs text-muted">Читай любимые новелы каждый день.</p>
      </div>

      <div>
        <p class="text-xs font-semibold uppercase tracking-wide text-muted-soft">Навигация</p>
        <div class="mt-2 space-y-1 text-sm text-ink-secondary">
          <a href="#" class="block transition hover:text-ink">Главная</a>
          <a href="#" class="block transition hover:text-ink">Каталог</a>
          <a href="#" class="block transition hover:text-ink">Закладки</a>
        </div>
      </div>

      <div>
        <p class="text-xs font-semibold uppercase tracking-wide text-muted-soft">Поддержка</p>
        <div class="mt-2 space-y-1 text-sm text-ink-secondary">
          <a href="#" class="block transition hover:text-ink">FAQ</a>
          <a href="#" class="block transition hover:text-ink">Контакты</a>
          <a href="#" class="block transition hover:text-ink">Политика</a>
        </div>
      </div>

      <div class="sm:col-span-2 lg:col-span-1">
        <p class="text-xs font-semibold uppercase tracking-wide text-muted-soft">Соцсети</p>
        <div class="mt-2 flex gap-2 text-sm text-ink-secondary">
          <a
            href="#"
            class="rounded-md border border-line px-2 py-1 transition hover:bg-surface-soft hover:text-ink"
            >TG</a
          >
          <a
            href="#"
            class="rounded-md border border-line px-2 py-1 transition hover:bg-surface-soft hover:text-ink"
            >VK</a
          >
          <a
            href="#"
            class="rounded-md border border-line px-2 py-1 transition hover:bg-surface-soft hover:text-ink"
            >YT</a
          >
        </div>
      </div>
    </div>

    <div class="mt-5 border-t border-line-subtle pt-3 text-center text-xs text-muted-soft">
      © {{ new Date().getFullYear() }} RanobeDays. Все права защищены.
    </div>
  </footer>
</template>
