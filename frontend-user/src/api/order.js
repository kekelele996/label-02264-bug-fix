import request from './index'

/**
 * 创建订单
 * @param {Object} data - { items, addressId, remark }
 * @returns {Promise}
 */
export function createOrder(data) {
  return request({
    url: '/api/orders',
    method: 'post',
    data
  })
}

/**
 * 获取订单列表
 * @param {Object} params - { page, pageSize, status }
 * @returns {Promise}
 */
export function getOrders(params) {
  return request({
    url: '/api/orders',
    method: 'get',
    params
  })
}

/**
 * 获取订单详情
 * @param {number|string} id - 订单ID
 * @returns {Promise}
 */
export function getOrderDetail(id) {
  return request({
    url: `/api/orders/${id}`,
    method: 'get'
  })
}

/**
 * 支付订单
 * @param {number|string} id - 订单ID
 * @returns {Promise}
 */
export function payOrder(id) {
  return request({
    url: `/api/orders/${id}/pay`,
    method: 'put'
  })
}

/**
 * 发货
 * @param {number|string} id - 订单ID
 * @returns {Promise}
 */
export function shipOrder(id) {
  return request({
    url: `/api/orders/${id}/ship`,
    method: 'put'
  })
}

/**
 * 确认收货
 * @param {number|string} id - 订单ID
 * @returns {Promise}
 */
export function confirmOrder(id) {
  return request({
    url: `/api/orders/${id}/confirm`,
    method: 'put'
  })
}

/**
 * 取消订单
 * @param {number|string} id - 订单ID
 * @returns {Promise}
 */
export function cancelOrder(id) {
  return request({
    url: `/api/orders/${id}/cancel`,
    method: 'put'
  })
}
