import axios from 'axios'

const api = axios.create({ baseURL: '/api' })

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) config.headers.Authorization = `Bearer ${token}`
  return config
})

api.interceptors.response.use(
  (res) => res,
  (err) => {
    if (err.response?.status === 401) {
      localStorage.removeItem('token')
      localStorage.removeItem('role')
      window.location.href = '/login'
    }
    return Promise.reject(err)
  }
)

export const authApi = {
  login: (data) => api.post('/auth/login', data),
  register: (data) => api.post('/auth/register', data),
}

export const userApi = {
  getProfile: () => api.get('/users/me'),
  updateProfile: (data) => api.put('/users/me', data),
}

export const reportApi = {
  list: (userId) => api.get('/reports/', { params: userId ? { user_id: userId } : {} }),
  detail: (id) => api.get(`/reports/${id}`),
  create: (data) => api.post('/reports/', data),
  delete: (id) => api.delete(`/reports/${id}`),
}

export const familyApi = {
  list: () => api.get('/family/'),
  pending: () => api.get('/family/pending'),
  create: (data) => api.post('/family/', data),
  accept: (id) => api.put(`/family/${id}/accept`),
  reject: (id) => api.put(`/family/${id}/reject`),
  delete: (id) => api.delete(`/family/${id}`),
}

export const vizApi = {
  categories: () => api.get('/visualization/categories'),
  items: (categoryId) => api.get('/visualization/items', { params: categoryId ? { category_id: categoryId } : {} }),
  trend: (itemId, userId) => api.get(`/visualization/trend/${itemId}`, { params: userId ? { user_id: userId } : {} }),
}

export const adminApi = {
  stats: () => api.get('/admin/stats'),
  listUsers: (keyword) => api.get('/admin/users', { params: keyword ? { keyword } : {} }),
  updateUser: (id, role) => api.put(`/admin/users/${id}`, null, { params: { role } }),
  deleteUser: (id) => api.delete(`/admin/users/${id}`),
  resetPassword: (id) => api.post('/admin/users/reset-password', null, { params: { user_id: id } }),
  listInstitutions: () => api.get('/admin/institutions'),
  createInstitution: (data) => api.post('/admin/institutions', data),
  updateInstitution: (id, data) => api.put(`/admin/institutions/${id}`, data),
  deleteInstitution: (id) => api.delete(`/admin/institutions/${id}`),
  listCategories: () => api.get('/admin/categories'),
  listItems: (categoryId) => api.get('/admin/items', { params: categoryId ? { category_id: categoryId } : {} }),
  createItem: (data) => api.post('/admin/items', data),
  updateItem: (id, data) => api.put(`/admin/items/${id}`, data),
  deleteItem: (id) => api.delete(`/admin/items/${id}`),
}

export const institutionApi = {
  list: () => api.get('/institutions/'),
}

export default api
