import { createApp } from 'vue'
import App from './App.vue'
import router from './router'
import { useTheme } from './composables/useTheme'
import './assets/main.css'

if (!import.meta.env.VITE_API_BASE_URL) {
  console.warn('[RanobeDays] Missing VITE_API_BASE_URL. Using default.')
}

const app = createApp(App)
app.config.errorHandler = (err, instance, info) => {
  console.error('[RanobeDays]', err, info)
}
app.use(router)
useTheme()
app.mount('#app')
