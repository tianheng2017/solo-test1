import { createRouter, createWebHistory } from 'vue-router'
import axios from 'axios'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      redirect: '/dashboard'
    },
    {
      path: '/login',
      name: 'Login',
      component: () => import('../views/Login.vue'),
      meta: { requiresAuth: false }
    },
    {
      path: '/dashboard',
      name: 'Dashboard',
      component: () => import('../views/dashboard/index.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/user',
      name: 'User',
      component: () => import('../views/user/index.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/role',
      name: 'Role',
      component: () => import('../views/role/index.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/menu',
      name: 'Menu',
      component: () => import('../views/menu/index.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/log',
      name: 'Log',
      component: () => import('../views/log/index.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/config',
      name: 'Config',
      component: () => import('../views/config/index.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/:pathMatch(.*)*',
      name: 'NotFound',
      component: () => import('../views/NotFound.vue')
    }
  ]
})

// 路由守卫
router.beforeEach(async (to, from, next) => {
  const requiresAuth = to.meta.requiresAuth !== false
  const token = localStorage.getItem('token')

  if (requiresAuth && !token) {
    next('/login')
  } else if (requiresAuth && token) {
    // 验证 token 有效性
    try {
      // 这里可以添加验证 token 的 API 调用
      // const response = await axios.get('/api/validate-token', {
      //   headers: {
      //     Authorization: `Bearer ${token}`
      //   }
      // })
      // if (response.data.valid) {
      //   next()
      // } else {
      //   localStorage.removeItem('token')
      //   next('/login')
      // }
      next()
    } catch (error) {
      localStorage.removeItem('token')
      next('/login')
    }
  } else {
    next()
  }
})

export default router