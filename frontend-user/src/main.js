import { createApp } from 'vue'
import { createPinia } from 'pinia'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import * as ElementPlusIconsVue from '@element-plus/icons-vue'

import App from './App.vue'
import router from './router'
import './styles/global.css'

try {
  const app = createApp(App)

  // Register all Element Plus icons globally
  for (const [key, component] of Object.entries(ElementPlusIconsVue)) {
    app.component(key, component)
  }

  app.use(createPinia())
  app.use(router)
  app.use(ElementPlus, { locale: undefined })

  app.mount('#app')
} catch (err) {
  console.error('App init error:', err)
  document.getElementById('app').innerHTML = (
    '<div style="padding:2rem;text-align:center;font-family:sans-serif;">' +
    '<h2 style="color:#dc4446;">加载失败</h2>' +
    '<p style="color:#666;margin:1rem 0;">' + (err.message || String(err)) + '</p>' +
    '<p style="font-size:12px;color:#999;">请打开开发者工具(F12)查看控制台错误</p>' +
    '</div>'
  )
}
