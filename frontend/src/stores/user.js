import { defineStore } from 'pinia'
import { ref } from 'vue'
import { userApi } from '../api'

export const useUserStore = defineStore('user', () => {
  const userInfo = ref(null)
  const role = ref(localStorage.getItem('role') || 'user')

  async function fetchProfile() {
    try {
      const res = await userApi.getProfile()
      userInfo.value = res.data
      role.value = res.data.role
    } catch {
      userInfo.value = null
    }
  }

  function logout() {
    localStorage.removeItem('token')
    localStorage.removeItem('role')
    userInfo.value = null
    role.value = 'user'
  }

  return { userInfo, role, fetchProfile, logout }
})
