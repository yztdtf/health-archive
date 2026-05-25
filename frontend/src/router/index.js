import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  { path: '/login', name: 'Login', component: () => import('../views/Login.vue') },
  { path: '/register', name: 'Register', component: () => import('../views/Register.vue') },
  {
    path: '/',
    component: () => import('../views/Layout.vue'),
    redirect: '/home',
    meta: { requiresAuth: true },
    children: [
      { path: 'home', name: 'Home', component: () => import('../views/Home.vue') },
      { path: 'reports', name: 'Reports', component: () => import('../views/Reports.vue') },
      { path: 'reports/:id', name: 'ReportDetail', component: () => import('../views/ReportDetail.vue') },
      { path: 'add-report', name: 'AddReport', component: () => import('../views/AddReport.vue') },
      { path: 'visualization', name: 'Visualization', component: () => import('../views/Visualization.vue') },
      { path: 'family', name: 'Family', component: () => import('../views/Family.vue') },
      { path: 'profile', name: 'Profile', component: () => import('../views/Profile.vue') },
      { path: 'admin/users', name: 'AdminUsers', component: () => import('../views/admin/Users.vue'), meta: { requiresAdmin: true } },
      { path: 'admin/institutions', name: 'AdminInstitutions', component: () => import('../views/admin/Institutions.vue'), meta: { requiresAdmin: true } },
      { path: 'admin/items', name: 'AdminItems', component: () => import('../views/admin/Items.vue'), meta: { requiresAdmin: true } },
    ],
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  const role = localStorage.getItem('role')

  if (to.meta.requiresAuth && !token) {
    next('/login')
  } else if (to.meta.requiresAdmin && role !== 'admin') {
    next('/home')
  } else {
    next()
  }
})

export default router
