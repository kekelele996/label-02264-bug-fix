/**
 * 格式化价格为人民币格式
 * @param {number|string} price - 价格
 * @returns {string} 格式化后的价格字符串，如 ¥99.00
 */
export function formatPrice(price) {
  const num = Number(price)
  if (isNaN(num)) return '¥0.00'
  return `¥${num.toFixed(2)}`
}

/**
 * 格式化日期字符串
 * @param {string|Date} date - 日期
 * @param {string} format - 格式模板，默认 'YYYY-MM-DD HH:mm:ss'
 * @returns {string} 格式化后的日期字符串
 */
export function formatDate(date, format = 'YYYY-MM-DD HH:mm:ss') {
  if (!date) return ''
  const d = new Date(date)
  if (isNaN(d.getTime())) return ''

  const year = d.getFullYear()
  const month = String(d.getMonth() + 1).padStart(2, '0')
  const day = String(d.getDate()).padStart(2, '0')
  const hours = String(d.getHours()).padStart(2, '0')
  const minutes = String(d.getMinutes()).padStart(2, '0')
  const seconds = String(d.getSeconds()).padStart(2, '0')

  return format
    .replace('YYYY', year)
    .replace('MM', month)
    .replace('DD', day)
    .replace('HH', hours)
    .replace('mm', minutes)
    .replace('ss', seconds)
}

/**
 * 生成订单编号
 * 格式: FS + 时间戳 + 4位随机数
 * @returns {string} 订单编号
 */
export function generateOrderNo() {
  const now = new Date()
  const year = now.getFullYear()
  const month = String(now.getMonth() + 1).padStart(2, '0')
  const day = String(now.getDate()).padStart(2, '0')
  const hours = String(now.getHours()).padStart(2, '0')
  const minutes = String(now.getMinutes()).padStart(2, '0')
  const seconds = String(now.getSeconds()).padStart(2, '0')
  const random = String(Math.floor(Math.random() * 10000)).padStart(4, '0')

  return `FS${year}${month}${day}${hours}${minutes}${seconds}${random}`
}
