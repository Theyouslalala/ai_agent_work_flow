import axios from 'axios'

const http = axios.create({ baseURL: '/api/workflows' })

export default {
  list(params?: Record<string, unknown>) {
    return http.get('/', { params })
  },
  get(id: string) {
    return http.get(`/${id}`)
  },
  create(data: Record<string, unknown>) {
    return http.post('/', data)
  },
  update(id: string, data: Record<string, unknown>) {
    return http.put(`/${id}`, data)
  },
  delete(id: string) {
    return http.delete(`/${id}`)
  },
  execute(id: string, data?: Record<string, unknown>) {
    return http.post(`/${id}/execute`, data)
  },
}
