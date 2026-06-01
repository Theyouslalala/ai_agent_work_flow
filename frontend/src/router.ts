import { createRouter, createWebHistory } from 'vue-router'
import HomeView from './views/HomeView.vue'
import WorkflowView from './views/WorkflowView.vue'
import AgentView from './views/AgentView.vue'
import LLMView from './views/LLMView.vue'
import HistoryView from './views/HistoryView.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', name: 'home', component: HomeView },
    { path: '/workflow', name: 'workflow', component: WorkflowView },
    { path: '/agents', name: 'agents', component: AgentView },
    { path: '/llm', name: 'llm', component: LLMView },
    { path: '/history', name: 'history', component: HistoryView },
  ],
})

export default router
