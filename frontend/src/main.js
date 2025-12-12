import { createApp } from 'vue'
import './style.css'
import App from './App.vue'
import router from './router'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import { createPinia } from 'pinia'
import * as ElementPlusIconsVue from '@element-plus/icons-vue'

const app = createApp(App)

for (const [key, component] of Object.entries(ElementPlusIconsVue)) {
  app.component(key, component)
}

// 创建并注册pinia
const pinia = createPinia()
app.use(pinia)
app.use(router)
app.use(ElementPlus)

// 应用启动时，检查是否有存储的token，如果有，自动获取用户信息
import { useAuthStore } from './stores/authStore'
const authStore = useAuthStore()
const token = localStorage.getItem('token')
if (token) {
  authStore.fetchCurrentUser()
}

app.mount('#app')
