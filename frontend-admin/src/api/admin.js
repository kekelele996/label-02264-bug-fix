import request from './index'

// 订单
export function getAdminOrders(params) {
  return request({
    url: '/api/admin/orders',
    method: 'get',
    params
  })
}

export function getAdminOrderDetail(id) {
  return request({
    url: `/api/admin/orders/${id}`,
    method: 'get'
  })
}

export function adminShipOrder(id) {
  return request({
    url: `/api/admin/orders/${id}/ship`,
    method: 'put'
  })
}

// 商品
export function getAdminFlowers(params) {
  return request({
    url: '/api/admin/flowers',
    method: 'get',
    params
  })
}

export function getAdminFlowerDetail(id) {
  return request({
    url: `/api/admin/flowers/${id}`,
    method: 'get'
  })
}

export function updateFlowerStatus(id, status) {
  return request({
    url: `/api/admin/flowers/${id}/status`,
    method: 'put',
    params: { status }
  })
}

export function updateFlower(id, data) {
  return request({
    url: `/api/admin/flowers/${id}`,
    method: 'put',
    data
  })
}

export function createFlower(data) {
  return request({
    url: '/api/admin/flowers',
    method: 'post',
    data
  })
}
