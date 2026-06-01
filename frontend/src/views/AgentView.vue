<template>
  <div class="p-6">
    <div class="flex justify-between items-center mb-4">
      <h2 class="text-xl font-bold">Agent Manager</h2>
      <el-button type="primary" @click="openCreateDialog">Create Agent</el-button>
    </div>

    <el-table :data="agents" border stripe>
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="name" label="Name" />
      <el-table-column prop="agent_type" label="Type" />
      <el-table-column label="Actions" width="180">
        <template #default="{ row }">
          <el-button size="small" @click="openEditDialog(row)">Edit</el-button>
          <el-button size="small" type="danger" @click="deleteAgent(row.id)">Delete</el-button>
        </template>
      </el-table-column>
    </el-table>

    <!-- Create / Edit Dialog -->
    <el-dialog
      v-model="dialogVisible"
      :title="isEditing ? 'Edit Agent' : 'Create Agent'"
      width="400px"
    >
      <el-form :model="form" label-width="80px">
        <el-form-item label="Name">
          <el-input v-model="form.name" placeholder="Agent name" />
        </el-form-item>
        <el-form-item label="Type">
          <el-select v-model="form.agent_type" placeholder="Select type">
            <el-option label="LLM Agent" value="llm" />
            <el-option label="Tool Agent" value="tool" />
            <el-option label="Sequential" value="sequential" />
            <el-option label="Parallel" value="parallel" />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">Cancel</el-button>
        <el-button type="primary" @click="submitForm">Save</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { ElMessage, ElMessageBox } from 'element-plus'

interface Agent {
  id: number
  name: string
  agent_type: string
}

const agents = ref<Agent[]>([])
const dialogVisible = ref(false)
const isEditing = ref(false)
const editingId = ref<number | null>(null)

const form = ref({
  name: '',
  agent_type: '',
})

const fetchAgents = async () => {
  try {
    const { data } = await axios.get('/api/agents/')
    agents.value = data
  } catch (err) {
    ElMessage.error('Failed to fetch agents')
  }
}

const openCreateDialog = () => {
  isEditing.value = false
  editingId.value = null
  form.value = { name: '', agent_type: '' }
  dialogVisible.value = true
}

const openEditDialog = (agent: Agent) => {
  isEditing.value = true
  editingId.value = agent.id
  form.value = { name: agent.name, agent_type: agent.agent_type }
  dialogVisible.value = true
}

const submitForm = async () => {
  try {
    if (isEditing.value && editingId.value !== null) {
      await axios.put(`/api/agents/${editingId.value}`, form.value)
      ElMessage.success('Agent updated')
    } else {
      await axios.post('/api/agents/', form.value)
      ElMessage.success('Agent created')
    }
    dialogVisible.value = false
    fetchAgents()
  } catch (err) {
    ElMessage.error('Failed to save agent')
  }
}

const deleteAgent = async (id: number) => {
  try {
    await ElMessageBox.confirm('Delete this agent?', 'Confirm', { type: 'warning' })
    await axios.delete(`/api/agents/${id}`)
    ElMessage.success('Agent deleted')
    fetchAgents()
  } catch (err) {
    // user cancelled or error
  }
}

onMounted(fetchAgents)
</script>
