<template>
  <div class="register-page">
    <!-- Decorative Background -->
    <div class="register-bg">
      <div class="bg-circle bg-circle--1"></div>
      <div class="bg-circle bg-circle--2"></div>
      <div class="bg-circle bg-circle--3"></div>
    </div>

    <!-- Register Card -->
    <div class="register-card">
      <!-- Brand Header -->
      <div class="register-card__header">
        <div class="brand-icon">
          <el-icon :size="32"><Cherry /></el-icon>
        </div>
        <h1 class="brand-title">加入花语轩</h1>
        <p class="brand-slogan">开启您的鲜花之旅</p>
      </div>

      <!-- Register Form -->
      <el-form
        ref="formRef"
        :model="form"
        :rules="rules"
        class="register-form"
        label-position="top"
        @submit.prevent="handleRegister"
      >
        <el-form-item prop="username" label="用户名">
          <el-input
            v-model="form.username"
            placeholder="请输入用户名"
            size="large"
            :prefix-icon="User"
            clearable
          />
        </el-form-item>

        <el-form-item prop="nickname" label="昵称">
          <el-input
            v-model="form.nickname"
            placeholder="请输入昵称（选填）"
            size="large"
            :prefix-icon="EditPen"
            clearable
          />
        </el-form-item>

        <el-form-item prop="phone" label="手机号">
          <el-input
            v-model="form.phone"
            placeholder="请输入手机号"
            size="large"
            :prefix-icon="Phone"
            clearable
          />
        </el-form-item>

        <el-form-item prop="password" label="密码">
          <el-input
            v-model="form.password"
            type="password"
            placeholder="请输入密码（至少6位）"
            size="large"
            :prefix-icon="Lock"
            show-password
          />
        </el-form-item>

        <el-form-item prop="confirmPassword" label="确认密码">
          <el-input
            v-model="form.confirmPassword"
            type="password"
            placeholder="请再次输入密码"
            size="large"
            :prefix-icon="Lock"
            show-password
            @keyup.enter="handleRegister"
          />
        </el-form-item>

        <el-form-item class="form-action">
          <el-button
            type="primary"
            size="large"
            class="register-btn"
            :loading="loading"
            @click="handleRegister"
          >
            {{ loading ? '注册中...' : '立即注册' }}
          </el-button>
        </el-form-item>
      </el-form>

      <!-- Footer Links -->
      <div class="register-card__footer">
        <span class="footer-text">已有账号?</span>
        <router-link to="/login" class="footer-link">立即登录</router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useUserStore } from '@/stores/user'
import { Cherry, User, Lock, Phone, EditPen } from '@element-plus/icons-vue'

const router = useRouter()
const route = useRoute()
const userStore = useUserStore()

const formRef = ref(null)
const loading = ref(false)

const form = reactive({
  username: '',
  nickname: '',
  phone: '',
  password: '',
  confirmPassword: ''
})

const validateConfirmPassword = (rule, value, callback) => {
  if (value === '') {
    callback(new Error('请再次输入密码'))
  } else if (value !== form.password) {
    callback(new Error('两次输入的密码不一致'))
  } else {
    callback()
  }
}

const validatePhone = (rule, value, callback) => {
  if (!value) {
    callback()
    return
  }
  const phoneReg = /^1[3-9]\d{9}$/
  if (!phoneReg.test(value)) {
    callback(new Error('请输入有效的手机号码'))
  } else {
    callback()
  }
}

const rules = reactive({
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' },
    { min: 2, max: 20, message: '用户名长度为 2-20 个字符', trigger: 'blur' }
  ],
  nickname: [
    { max: 20, message: '昵称最多 20 个字符', trigger: 'blur' }
  ],
  phone: [
    { validator: validatePhone, trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, max: 20, message: '密码长度为 6-20 个字符', trigger: 'blur' }
  ],
  confirmPassword: [
    { required: true, message: '请再次输入密码', trigger: 'blur' },
    { validator: validateConfirmPassword, trigger: 'blur' }
  ]
})

async function handleRegister() {
  if (!formRef.value) return
  try {
    await formRef.value.validate()
  } catch {
    return
  }

  loading.value = true
  try {
    const success = await userStore.register({
      username: form.username,
      password: form.password,
      nickname: form.nickname || undefined,
      phone: form.phone || undefined
    })
    if (success) {
      const redirect = route.query.redirect || '/'
      router.push(redirect)
    }
  } finally {
    loading.value = false
  }
}
</script>

<style scoped lang="scss">
.register-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: var(--space-6) var(--space-4);
  position: relative;
  overflow: hidden;
  background:
    radial-gradient(ellipse at 80% 50%, rgba(212, 114, 106, 0.08) 0%, transparent 60%),
    radial-gradient(ellipse at 20% 20%, rgba(232, 168, 124, 0.1) 0%, transparent 50%),
    radial-gradient(ellipse at 50% 80%, rgba(91, 140, 90, 0.06) 0%, transparent 50%),
    linear-gradient(160deg, #FBF7F4 0%, #F5EFE9 50%, #FBF7F4 100%);
}

/* Decorative circles */
.bg-circle {
  position: absolute;
  border-radius: 50%;
  opacity: 0.5;

  &--1 {
    width: 350px;
    height: 350px;
    top: -80px;
    left: -80px;
    background: radial-gradient(circle, rgba(91, 140, 90, 0.12) 0%, transparent 70%);
    animation: floatSlow 22s ease-in-out infinite;
  }

  &--2 {
    width: 280px;
    height: 280px;
    bottom: -60px;
    right: -60px;
    background: radial-gradient(circle, rgba(212, 114, 106, 0.12) 0%, transparent 70%);
    animation: floatSlow 20s ease-in-out infinite reverse;
  }

  &--3 {
    width: 180px;
    height: 180px;
    top: 50%;
    right: 20%;
    background: radial-gradient(circle, rgba(232, 168, 124, 0.1) 0%, transparent 70%);
    animation: floatSlow 15s ease-in-out infinite 3s;
  }
}

@keyframes floatSlow {
  0%, 100% { transform: translate(0, 0); }
  33% { transform: translate(15px, -15px); }
  66% { transform: translate(-10px, 10px); }
}

/* Card */
.register-card {
  width: 100%;
  max-width: 440px;
  background: rgba(255, 255, 255, 0.85);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border-radius: var(--radius-2xl);
  padding: var(--space-8) var(--space-8) var(--space-6);
  box-shadow:
    var(--shadow-xl),
    0 0 0 1px rgba(212, 114, 106, 0.08);
  position: relative;
  z-index: 1;
  animation: cardAppear 0.6s var(--ease-out);
}

@keyframes cardAppear {
  from {
    opacity: 0;
    transform: translateY(24px) scale(0.98);
  }
  to {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
}

.register-card__header {
  text-align: center;
  margin-bottom: var(--space-6);
  animation: fadeInDown 0.6s var(--ease-out) 0.15s both;
}

@keyframes fadeInDown {
  from { opacity: 0; transform: translateY(-12px); }
  to { opacity: 1; transform: translateY(0); }
}

.brand-icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 56px;
  height: 56px;
  border-radius: var(--radius-xl);
  background: linear-gradient(135deg, var(--color-secondary) 0%, var(--color-secondary-dark) 100%);
  color: white;
  margin-bottom: var(--space-3);
  box-shadow: 0 4px 14px rgba(91, 140, 90, 0.2);
}

.brand-title {
  font-family: var(--font-heading);
  font-size: var(--text-2xl);
  font-weight: var(--font-bold);
  color: var(--color-text-primary);
  margin-bottom: var(--space-1);
}

.brand-slogan {
  font-size: var(--text-sm);
  color: var(--color-text-tertiary);
  letter-spacing: var(--tracking-wider);
}

/* Form */
.register-form {
  animation: fadeInUp 0.6s var(--ease-out) 0.3s both;

  :deep(.el-form-item) {
    margin-bottom: var(--space-4);
  }

  :deep(.el-form-item__label) {
    font-size: var(--text-sm);
    font-weight: var(--font-medium);
    color: var(--color-text-secondary);
    padding-bottom: 4px;
  }

  :deep(.el-input__wrapper) {
    padding: 4px 14px;
  }
}

@keyframes fadeInUp {
  from { opacity: 0; transform: translateY(12px); }
  to { opacity: 1; transform: translateY(0); }
}

.form-action {
  margin-top: var(--space-4);
  margin-bottom: 0;
}

.register-btn {
  width: 100%;
  height: 48px;
  font-size: var(--text-base);
  font-weight: var(--font-semibold);
  border-radius: var(--radius-xl);
  letter-spacing: var(--tracking-wider);
}

/* Footer */
.register-card__footer {
  text-align: center;
  margin-top: var(--space-5);
  animation: fadeInUp 0.6s var(--ease-out) 0.45s both;
}

.footer-text {
  font-size: var(--text-sm);
  color: var(--color-text-tertiary);
}

.footer-link {
  font-size: var(--text-sm);
  font-weight: var(--font-medium);
  color: var(--color-primary);
  margin-left: var(--space-1);
  text-decoration: none;

  &:hover {
    color: var(--color-primary-dark);
    text-decoration: underline;
  }
}
</style>
