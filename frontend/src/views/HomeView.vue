<template>
  <div class="p-8">
    <h2 class="text-2xl font-bold mb-6 text-center">Welcome to AI Agent Workflow Platform</h2>
    <p class="text-gray-600 text-center mb-10">Build, configure, and execute AI agent workflows with ease.</p>
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 max-w-5xl mx-auto">
      <el-card
        v-for="item in menuItems"
        :key="item.route"
        class="cursor-pointer hover:shadow-lg transition-shadow"
        @click="router.push(item.route)"
      >
        <div class="text-center py-4">
          <el-icon :size="48" class="text-blue-500 mb-4">
            <component :is="item.icon" />
          </el-icon>
          <h3 class="text-lg font-semibold mb-2">{{ item.title }}</h3>
          <p class="text-gray-500 text-sm">{{ item.description }}</p>
        </div>
      </el-card>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router'
import { Connection, UserFilled, Setting, Timer } from '@element-plus/icons-vue'

const router = useRouter()

const menuItems = [
  {
    title: 'Workflow Editor',
    description: 'Design and build AI agent workflows with a visual drag-and-drop editor.',
    route: '/workflow',
    icon: Connection,
  },
  {
    title: 'Agent Manager',
    description: 'Create and manage AI agents with different types and configurations.',
    route: '/agents',
    icon: UserFilled,
  },
  {
    title: 'LLM Config',
    description: 'Configure LLM providers, models, and API keys for your agents.',
    route: '/llm',
    icon: Setting,
  },
  {
    title: 'Execution History',
    description: 'View workflow execution history, status, and results.',
    route: '/history',
    icon: Timer,
  },
]
</script>
