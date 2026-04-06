import request from './index'

/**
 * 获取鲜花列表
 * @param {Object} params - { page, pageSize, category, keyword, sort }
 * @returns {Promise}
 */
export function getFlowers(params) {
  return request({
    url: '/api/flowers',
    method: 'get',
    params
  })
}

/**
 * 获取鲜花详情
 * @param {number|string} id - 鲜花ID
 * @returns {Promise}
 */
export function getFlowerDetail(id) {
  return request({
    url: `/api/flowers/${id}`,
    method: 'get'
  })
}

/**
 * 获取鲜花分类列表
 * @returns {Promise}
 */
export function getCategories() {
  return request({
    url: '/api/flowers/categories/list',
    method: 'get'
  })
}

/**
 * 获取热门鲜花
 * @returns {Promise}
 */
export function getHotFlowers() {
  return request({
    url: '/api/flowers/hot/list',
    method: 'get'
  })
}

/**
 * 获取推荐鲜花
 * @returns {Promise}
 */
export function getRecommendFlowers() {
  return request({
    url: '/api/flowers/recommend/list',
    method: 'get'
  })
}
