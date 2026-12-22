<template>
  <div
    class="grid items-start gap-6 lg:grid-cols-[minmax(0,1fr)_320px] xl:grid-cols-[minmax(0,1fr)_420px]"
  >
    <section class="min-w-0"><slot name="content" /></section>
    <aside class="min-w-0 space-y-5"><slot name="sidebar" /></aside>
  </div>
</template>
