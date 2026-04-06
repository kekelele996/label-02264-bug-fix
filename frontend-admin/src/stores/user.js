import { defineStore } from 'pinia'
import { login as apiLogin, getProfile } from '@/api/auth'

export const useUserStore = defineStore('user', {
  state: () => ({
    user: null,
    token: localStorage.getItem('token') || ''
  }),
  getters: {
    isLoggedIn: (state) => !!state.token,
    nickname: (state) => state.user?.nickname || state.user?.username || ''
  },
  actions: {
    async login(username, password) {
      const res = await apiLogin({ username, password })
      this.token = res.token
      this.user = res.user
      localStorage.setItem('token', res.token)
      localStorage.setItem('userInfo', JSON.stringify(res.user))
      return res
    },
    async fetchProfile() {
      const res = await getProfile()
      this.user = res
      localStorage.setItem('userInfo', JSON.stringify(res))
      return res
    },
    logout() {
      this.token = ''
      this.user = null
      localStorage.removeItem('token')
      localStorage.removeItem('userInfo')
    }
  }
})
