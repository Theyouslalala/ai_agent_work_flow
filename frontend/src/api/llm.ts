import axios from 'axios'

const http = axios.create({ baseURL: '/api/llm' })

export default {
  listConfigs(params?: Record<string, unknown>) {
    return http.get('/configs', { params })
  },
  getConfig(id: string) {
    return http.get(`/configs/${id}`)
  },
  createConfig(data: Record<string, unknown>) {
    return http.post('/configs', data)
  },
  updateConfig(id: string, data: Record<string, unknown>) {
    return http.put(`/configs/${id}`, data)
  },
  deleteConfig(id: string) {
    return http.delete(`/configs/${id}`)
  },
  chat(data: Record<string, unknown>) {
    return http.post('/chat', data)
  },
}
