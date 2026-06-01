import { ref } from 'vue'
import { defineStore } from 'pinia'
import workflowApi from '@/api/workflow'

export const useWorkflowStore = defineStore('workflow', () => {
  const workflows = ref<any[]>([])
  const currentWorkflow = ref<any>(null)
  const loading = ref(false)

  async function fetchWorkflows() {
    loading.value = true
    try {
      const res = await workflowApi.list()
      workflows.value = res.data.items
    } finally {
      loading.value = false
    }
  }

  async function fetchWorkflow(id: string) {
    loading.value = true
    try {
      const res = await workflowApi.get(id)
      currentWorkflow.value = res.data
    } finally {
      loading.value = false
    }
  }

  async function createWorkflow(data: Record<string, unknown>) {
    loading.value = true
    try {
      const res = await workflowApi.create(data)
      workflows.value.push(res.data)
      return res.data
    } finally {
      loading.value = false
    }
  }

  async function updateWorkflow(id: string, data: Record<string, unknown>) {
    loading.value = true
    try {
      const res = await workflowApi.update(id, data)
      const idx = workflows.value.findIndex((w: any) => w.id === id)
      if (idx !== -1) workflows.value[idx] = res.data
      if (currentWorkflow.value?.id === id) currentWorkflow.value = res.data
      return res.data
    } finally {
      loading.value = false
    }
  }

  async function deleteWorkflow(id: string) {
    loading.value = true
    try {
      await workflowApi.delete(id)
      workflows.value = workflows.value.filter((w: any) => w.id !== id)
      if (currentWorkflow.value?.id === id) currentWorkflow.value = null
    } finally {
      loading.value = false
    }
  }

  return {
    workflows,
    currentWorkflow,
    loading,
    fetchWorkflows,
    fetchWorkflow,
    createWorkflow,
    updateWorkflow,
    deleteWorkflow,
  }
})
