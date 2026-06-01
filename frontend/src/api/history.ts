import axios from 'axios'

const http = axios.create({ baseURL: '/api/history' })

export default {
  list(params?: Record<string, unknown>) {
    return http.get('/', { params })
  },
  get(id: string) {
    return http.get(`/${id}`)
  },
  delete(id: string) {
    return http.delete(`/${id}`)
  },
}
