import { ref } from 'vue'
import { defineStore } from 'pinia'
import agentApi from '@/api/agent'

export const useAgentStore = defineStore('agent', () => {
  const agents = ref<any[]>([])
  const loading = ref(false)

  async function fetchAgents() {
    loading.value = true
    try {
      const res = await agentApi.list()
      agents.value = res.data.items
    } finally {
      loading.value = false
    }
  }

  async function createAgent(data: Record<string, unknown>) {
    loading.value = true
    try {
      const res = await agentApi.create(data)
      agents.value.push(res.data)
      return res.data
    } finally {
      loading.value = false
    }
  }

  async function updateAgent(id: string, data: Record<string, unknown>) {
    loading.value = true
    try {
      const res = await agentApi.update(id, data)
      const idx = agents.value.findIndex((a: any) => a.id === id)
      if (idx !== -1) agents.value[idx] = res.data
      return res.data
    } finally {
      loading.value = false
    }
  }

  async function deleteAgent(id: string) {
    loading.value = true
    try {
      await agentApi.delete(id)
      agents.value = agents.value.filter((a: any) => a.id !== id)
    } finally {
      loading.value = false
    }
  }

  return {
    agents,
    loading,
    fetchAgents,
    createAgent,
    updateAgent,
    deleteAgent,
  }
})
