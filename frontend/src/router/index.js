import { createRouter, createWebHistory } from 'vue-router'
import Auth from '../views/Auth.vue'
import Tools from '../views/Tools.vue'
import WorkRecord from '../views/WorkRecord.vue'
import ComingSoon from '../views/ComingSoon.vue'
import Admin from '../views/Admin.vue'

const routes = [
  {
    path: '/',
    redirect: '/auth'
  },
  {
    path: '/auth',
    name: 'Auth',
    component: Auth
  },
  {
    path: '/tools',
    name: 'Tools',
    component: Tools,
    meta: { requiresAuth: true }
  },
  {
    path: '/tool/work-record',
    name: 'WorkRecord',
    component: WorkRecord,
    meta: { requiresAuth: true }
  },
  {
    path: '/tool/coming-soon',
    name: 'ComingSoon',
    component: ComingSoon,
    meta: { requiresAuth: true }
  },
  {
    path: '/admin',
    name: 'Admin',
    component: Admin,
    meta: { requiresAuth: true }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 路由守卫
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  if (to.matched.some(record => record.meta.requiresAuth)) {
    if (!token) {
      next('/auth')
    } else {
      next()
    }
  } else {
    next()
  }
})

export default router
