<template>
  <div class="p-6">
    <h2 class="text-xl font-bold mb-4">Execution History</h2>

    <el-table :data="history" border stripe>
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="workflow_id" label="Workflow ID" width="120" />
      <el-table-column label="Status" width="120">
        <template #default="{ row }">
          <el-tag :type="statusType(row.status)">{{ row.status }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="started_at" label="Started At" />
      <el-table-column prop="completed_at" label="Completed At" />
      <el-table-column label="Actions" width="120">
        <template #default="{ row }">
          <el-button size="small" type="danger" @click="deleteHistory(row.id)">Delete</el-button>
        </template>
      </el-table-column>
    </el-table>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { ElMessage, ElMessageBox } from 'element-plus'
import type { TagProps } from 'element-plus'

interface HistoryRecord {
  id: number
  workflow_id: number
  status: string
  started_at: string
  completed_at: string | null
}

const history = ref<HistoryRecord[]>([])

const statusType = (status: string): TagProps['type'] => {
  switch (status) {
    case 'completed': return 'success'
    case 'running': return 'warning'
    case 'failed': return 'danger'
    default: return 'info'
  }
}

const fetchHistory = async () => {
  try {
    const { data } = await axios.get('/api/history')
    history.value = data
  } catch (err) {
    ElMessage.error('Failed to fetch history')
  }
}

const deleteHistory = async (id: number) => {
  try {
    await ElMessageBox.confirm('Delete this execution record?', 'Confirm', { type: 'warning' })
    await axios.delete(`/api/history/${id}`)
    ElMessage.success('Record deleted')
    fetchHistory()
  } catch (err) {
    // user cancelled or error
  }
}

onMounted(fetchHistory)
</script>
