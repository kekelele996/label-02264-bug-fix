import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { login as loginApi, register as registerApi, getProfile } from '@/api/auth'
import { ElMessage } from 'element-plus'
import router from '@/router'

export const useUserStore = defineStore('user', () => {
  // State
  const token = ref(localStorage.getItem('token') || '')
  const userInfo = ref(JSON.parse(localStorage.getItem('userInfo') || 'null'))

  // Getters
  const isLoggedIn = computed(() => !!token.value)
  const username = computed(() => userInfo.value?.username || '')
  const avatar = computed(() => userInfo.value?.avatar || '')

  // Actions
  async function login(loginData) {
    try {
      const res = await loginApi(loginData)
      token.value = res.token || res.access_token || ''
      localStorage.setItem('token', token.value)

      // Fetch user profile after login
      await fetchProfile()

      ElMessage.success('登录成功')
      return true
    } catch (error) {
      console.error('Login failed:', error)
      return false
    }
  }

  async function register(registerData) {
    try {
      const res = await registerApi(registerData)
      // Auto login after registration if token is returned
      if (res.token || res.access_token) {
        token.value = res.token || res.access_token || ''
        localStorage.setItem('token', token.value)
        await fetchProfile()
      }
      ElMessage.success('注册成功')
      return true
    } catch (error) {
      console.error('Register failed:', error)
      return false
    }
  }

  function logout() {
    token.value = ''
    userInfo.value = null
    localStorage.removeItem('token')
    localStorage.removeItem('userInfo')
    ElMessage.success('已退出登录')
    router.push('/login')
  }

  async function fetchProfile() {
    if (!token.value) return
    try {
      const res = await getProfile()
      userInfo.value = res
      localStorage.setItem('userInfo', JSON.stringify(res))
    } catch (error) {
      console.error('Fetch profile failed:', error)
      // If profile fetch fails with auth error, clear state
      if (error.response?.status === 401) {
        logout()
      }
    }
  }

  return {
    token,
    userInfo,
    isLoggedIn,
    username,
    avatar,
    login,
    register,
    logout,
    fetchProfile
  }
})
