import { createRouter, createWebHistory } from 'vue-router'
import AppMainLayout from '../layouts/AppMainLayout.vue'
import ChapterLayout from '../layouts/ChapterLayout.vue'

const routes = [
  {
    path: '/novel/:id/chapter/:chapterId',
    component: ChapterLayout,
    children: [
      {
        path: '',
        name: 'chapter',
        component: () => import('../views/ChapterView.vue'),
      },
    ],
  },
  {
    path: '/',
    component: AppMainLayout,
    children: [
      { path: '', name: 'home', component: () => import('../views/HomeView.vue') },
      { path: 'catalog', name: 'catalog', component: () => import('../views/CatalogView.vue') },
      {
        path: 'bookmarks',
        name: 'bookmarks',
        component: () => import('../views/BookmarksView.vue'),
      },
      { path: 'novel/:id', name: 'novel', component: () => import('../views/NovelView.vue') },
      { path: 'profile', name: 'profile', component: () => import('../views/ProfileView.vue') },
      {
        path: 'notifications',
        name: 'notifications',
        component: () => import('../views/NotificationsView.vue'),
      },
      { path: 'team/:id', name: 'team', component: () => import('../views/TeamView.vue') },
    ],
  },
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
  scrollBehavior() {
    return { top: 0 }
  },
})

export default router
