import { ref } from 'vue'
import { defineStore } from 'pinia'
import llmApi from '@/api/llm'

export const useLlmStore = defineStore('llm', () => {
  const configs = ref<any[]>([])
  const loading = ref(false)

  async function fetchConfigs() {
    loading.value = true
    try {
      const res = await llmApi.listConfigs()
      configs.value = res.data.items
    } finally {
      loading.value = false
    }
  }

  async function createConfig(data: Record<string, unknown>) {
    loading.value = true
    try {
      const res = await llmApi.createConfig(data)
      configs.value.push(res.data)
      return res.data
    } finally {
      loading.value = false
    }
  }

  async function updateConfig(id: string, data: Record<string, unknown>) {
    loading.value = true
    try {
      const res = await llmApi.updateConfig(id, data)
      const idx = configs.value.findIndex((c: any) => c.id === id)
      if (idx !== -1) configs.value[idx] = res.data
      return res.data
    } finally {
      loading.value = false
    }
  }

  async function deleteConfig(id: string) {
    loading.value = true
    try {
      await llmApi.deleteConfig(id)
      configs.value = configs.value.filter((c: any) => c.id !== id)
    } finally {
      loading.value = false
    }
  }

  return {
    configs,
    loading,
    fetchConfigs,
    createConfig,
    updateConfig,
    deleteConfig,
  }
})
