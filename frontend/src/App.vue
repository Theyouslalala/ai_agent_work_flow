<template>
  <el-container class="h-screen">
    <el-header class="bg-gray-800 text-white flex items-center justify-between px-6">
      <h1 class="text-xl font-bold">AI Agent Workflow Platform</h1>
      <el-menu
        :default-active="currentRoute"
        mode="horizontal"
        :ellipsis="false"
        class="bg-transparent border-none"
        @select="handleMenuSelect"
      >
        <el-menu-item index="/">Home</el-menu-item>
        <el-menu-item index="/workflow">Workflow</el-menu-item>
        <el-menu-item index="/agents">Agents</el-menu-item>
        <el-menu-item index="/llm">LLM Config</el-menu-item>
        <el-menu-item index="/history">History</el-menu-item>
      </el-menu>
    </el-header>
    <el-main class="bg-gray-100">
      <router-view />
    </el-main>
  </el-container>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'

const router = useRouter()
const route = useRoute()

const currentRoute = computed(() => route.path)

const handleMenuSelect = (index: string) => {
  router.push(index)
}
</script>

<style>
body {
  margin: 0;
  padding: 0;
}
</style>
