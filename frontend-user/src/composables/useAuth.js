import { computed } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'

/**
 * Auth composable
 * Provides authentication state and utilities
 */
export function useAuth() {
  const router = useRouter()
  const userStore = useUserStore()

  const isAuthenticated = computed(() => userStore.isLoggedIn)
  const currentUser = computed(() => userStore.userInfo)
  const token = computed(() => userStore.token)

  /**
   * Check if user is authenticated, redirect to login if not
   * @param {string} redirectPath - Optional path to redirect to after login
   * @returns {boolean} Whether user is authenticated
   */
  function requireAuth(redirectPath) {
    if (!isAuthenticated.value) {
      router.push({
        path: '/login',
        query: { redirect: redirectPath || router.currentRoute.value.fullPath }
      })
      return false
    }
    return true
  }

  /**
   * Login and redirect to intended page
   * @param {Object} credentials - { username, password }
   * @returns {Promise<boolean>}
   */
  async function login(credentials) {
    const success = await userStore.login(credentials)
    if (success) {
      const redirect = router.currentRoute.value.query.redirect || '/'
      router.push(redirect)
    }
    return success
  }

  /**
   * Register and redirect to intended page
   * @param {Object} data - Registration data
   * @returns {Promise<boolean>}
   */
  async function register(data) {
    const success = await userStore.register(data)
    if (success) {
      const redirect = router.currentRoute.value.query.redirect || '/'
      router.push(redirect)
    }
    return success
  }

  /**
   * Logout and redirect to login page
   */
  function logout() {
    userStore.logout()
  }

  return {
    isAuthenticated,
    currentUser,
    token,
    requireAuth,
    login,
    register,
    logout
  }
}
