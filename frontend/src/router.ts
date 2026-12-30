import { createRouter, createWebHistory } from 'vue-router'
import { get } from './api'
import type { AppState } from './types'
import File from './pages/File.vue'
import Files from './pages/Files.vue'
import Period from './pages/Period.vue'

export const router = createRouter({
  history: createWebHistory(),
  scrollBehavior: (to, from, saved) => saved ?? (to.path === from.path ? undefined : { top: 0 }),
  routes: [
    { path: '/', component: Period, beforeEnter: async () => ({ path: '/periods/' + (await get<AppState>('/state')).start, replace: true }) },
    { path: '/periods/:month', component: Period },
    { path: '/files', component: Files },
    { path: '/files/:id', component: File },
    { path: '/:rest(.*)', redirect: '/' },
  ],
})
