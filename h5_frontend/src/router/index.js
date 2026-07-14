import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  { path: '/', name: 'Home', component: () => import('../views/Home.vue') },
  { path: '/login', name: 'Login', component: () => import('../views/Login.vue') },
  { path: '/analysis', name: 'Analysis', component: () => import('../views/Analysis.vue') },
  { path: '/cat-audio', name: 'CatAudio', component: () => import('../views/CatAudio.vue') },
  { path: '/game', name: 'Game', component: () => import('../views/Game.vue') },
  { path: '/community', name: 'Community', component: () => import('../views/Community.vue') },
  { path: '/test', name: 'Test', component: () => import('../views/Test.vue') },
  { path: '/profile', name: 'Profile', component: () => import('../views/Profile.vue') },
]

const router = createRouter({ history: createWebHistory(), routes })

export default router
