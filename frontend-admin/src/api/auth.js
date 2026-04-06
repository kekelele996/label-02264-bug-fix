import request from './index'

export function login(data) {
  return request({
    url: '/api/auth/login',
    method: 'post',
    data
  })
}

export function getProfile() {
  return request({
    url: '/api/auth/profile',
    method: 'get'
  })
}
