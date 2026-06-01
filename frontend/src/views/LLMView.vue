<template>
  <div class="p-6">
    <div class="flex justify-between items-center mb-4">
      <h2 class="text-xl font-bold">LLM Configuration</h2>
      <el-button type="primary" @click="openCreateDialog">Create Config</el-button>
    </div>

    <el-table :data="configs" border stripe>
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="provider" label="Provider" />
      <el-table-column prop="model" label="Model" />
      <el-table-column label="Actions" width="180">
        <template #default="{ row }">
          <el-button size="small" @click="openEditDialog(row)">Edit</el-button>
          <el-button size="small" type="danger" @click="deleteConfig(row.id)">Delete</el-button>
        </template>
      </el-table-column>
    </el-table>

    <!-- Create / Edit Dialog -->
    <el-dialog
      v-model="dialogVisible"
      :title="isEditing ? 'Edit LLM Config' : 'Create LLM Config'"
      width="450px"
    >
      <el-form :model="form" label-width="100px">
        <el-form-item label="Provider">
          <el-select v-model="form.provider" placeholder="Select provider">
            <el-option label="OpenAI" value="openai" />
            <el-option label="Anthropic" value="anthropic" />
            <el-option label="Google" value="google" />
            <el-option label="Azure" value="azure" />
          </el-select>
        </el-form-item>
        <el-form-item label="Model">
          <el-input v-model="form.model" placeholder="e.g. gpt-4, claude-3" />
        </el-form-item>
        <el-form-item label="API Key">
          <el-input v-model="form.api_key" type="password" show-password placeholder="Enter API key" />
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

interface LLMConfig {
  id: number
  provider: string
  model: string
  api_key?: string
}

const configs = ref<LLMConfig[]>([])
const dialogVisible = ref(false)
const isEditing = ref(false)
const editingId = ref<number | null>(null)

const form = ref({
  provider: '',
  model: '',
  api_key: '',
})

const fetchConfigs = async () => {
  try {
    const { data } = await axios.get('/api/llm/configs')
    configs.value = data
  } catch (err) {
    ElMessage.error('Failed to fetch LLM configs')
  }
}

const openCreateDialog = () => {
  isEditing.value = false
  editingId.value = null
  form.value = { provider: '', model: '', api_key: '' }
  dialogVisible.value = true
}

const openEditDialog = (config: LLMConfig) => {
  isEditing.value = true
  editingId.value = config.id
  form.value = { provider: config.provider, model: config.model, api_key: '' }
  dialogVisible.value = true
}

const submitForm = async () => {
  try {
    if (isEditing.value && editingId.value !== null) {
      await axios.put(`/api/llm/configs/${editingId.value}`, form.value)
      ElMessage.success('Config updated')
    } else {
      await axios.post('/api/llm/configs', form.value)
      ElMessage.success('Config created')
    }
    dialogVisible.value = false
    fetchConfigs()
  } catch (err) {
    ElMessage.error('Failed to save config')
  }
}

const deleteConfig = async (id: number) => {
  try {
    await ElMessageBox.confirm('Delete this LLM config?', 'Confirm', { type: 'warning' })
    await axios.delete(`/api/llm/configs/${id}`)
    ElMessage.success('Config deleted')
    fetchConfigs()
  } catch (err) {
    // user cancelled or error
  }
}

onMounted(fetchConfigs)
</script>
