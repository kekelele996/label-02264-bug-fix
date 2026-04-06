import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import {
  getCart,
  addToCart,
  updateCartItem,
  removeCartItem,
  clearCart
} from '@/api/cart'
import { ElMessage } from 'element-plus'

export const useCartStore = defineStore('cart', () => {
  // State
  const cartItems = ref([])
  const loading = ref(false)

  // Helper: flatten nested flower data onto cart item
  function flattenCartItem(item) {
    const flower = item.flower || {}
    return {
      ...item,
      flower_id: item.flower_id || flower.id,
      name: flower.name || item.name || '',
      price: flower.price || item.price || 0,
      original_price: flower.original_price || item.original_price,
      image: flower.image || item.image || '',
      image_url: flower.image || item.image_url || '',
      stock: flower.stock || item.stock || 999,
      description: flower.description || item.description || '',
    }
  }

  // Getters
  const totalCount = computed(() => {
    return cartItems.value.reduce((sum, item) => sum + (item.quantity || 0), 0)
  })

  const totalPrice = computed(() => {
    return cartItems.value.reduce((sum, item) => {
      return sum + (item.price || 0) * (item.quantity || 0)
    }, 0)
  })

  // Actions
  async function fetchCart() {
    loading.value = true
    try {
      const res = await getCart()
      const rawItems = Array.isArray(res) ? res : (res.items || [])
      cartItems.value = rawItems.map(flattenCartItem)
    } catch (error) {
      console.error('Fetch cart failed:', error)
    } finally {
      loading.value = false
    }
  }

  async function addItem(data) {
    try {
      await addToCart(data)
      ElMessage.success('已添加到购物车')
      await fetchCart()
      return true
    } catch (error) {
      console.error('Add to cart failed:', error)
      return false
    }
  }

  async function updateItem(id, data) {
    try {
      await updateCartItem(id, data)
      await fetchCart()
      return true
    } catch (error) {
      console.error('Update cart item failed:', error)
      return false
    }
  }

  async function removeItem(id) {
    try {
      await removeCartItem(id)
      ElMessage.success('已从购物车移除')
      await fetchCart()
      return true
    } catch (error) {
      console.error('Remove cart item failed:', error)
      return false
    }
  }

  async function clearAll() {
    try {
      await clearCart()
      cartItems.value = []
      ElMessage.success('购物车已清空')
      return true
    } catch (error) {
      console.error('Clear cart failed:', error)
      return false
    }
  }

  return {
    cartItems,
    loading,
    totalCount,
    totalPrice,
    fetchCart,
    addItem,
    updateItem,
    removeItem,
    clearAll
  }
})
