import request from './index'

/**
 * 获取购物车列表
 * @returns {Promise}
 */
export function getCart() {
  return request({
    url: '/api/cart',
    method: 'get'
  })
}

/**
 * 添加商品到购物车
 * @param {Object} data - { flowerId, quantity }
 * @returns {Promise}
 */
export function addToCart(data) {
  return request({
    url: '/api/cart',
    method: 'post',
    data
  })
}

/**
 * 更新购物车商品
 * @param {number|string} id - 购物车项ID
 * @param {Object} data - { quantity }
 * @returns {Promise}
 */
export function updateCartItem(id, data) {
  return request({
    url: `/api/cart/${id}`,
    method: 'put',
    data
  })
}

/**
 * 删除购物车商品
 * @param {number|string} id - 购物车项ID
 * @returns {Promise}
 */
export function removeCartItem(id) {
  return request({
    url: `/api/cart/${id}`,
    method: 'delete'
  })
}

/**
 * 清空购物车
 * @returns {Promise}
 */
export function clearCart() {
  return request({
    url: '/api/cart/clear/all',
    method: 'delete'
  })
}
