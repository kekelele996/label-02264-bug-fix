<template>
  <div class="login-page">
    <!-- Decorative Background -->
    <div class="login-bg">
      <div class="bg-circle bg-circle--1"></div>
      <div class="bg-circle bg-circle--2"></div>
      <div class="bg-circle bg-circle--3"></div>
    </div>

    <!-- Login Card -->
    <div class="login-card">
      <!-- Brand Header -->
      <div class="login-card__header">
        <div class="brand-icon">
          <el-icon :size="32"><Cherry /></el-icon>
        </div>
        <h1 class="brand-title">花语轩</h1>
        <p class="brand-slogan">让每朵花传递心意</p>
      </div>

      <!-- Login Form -->
      <el-form
        ref="formRef"
        :model="form"
        :rules="rules"
        class="login-form"
        @submit.prevent="handleLogin"
      >
        <el-form-item prop="username">
          <el-input
            v-model="form.username"
            placeholder="请输入用户名"
            size="large"
            :prefix-icon="User"
            clearable
          />
        </el-form-item>

        <el-form-item prop="password">
          <el-input
            v-model="form.password"
            type="password"
            placeholder="请输入密码"
            size="large"
            :prefix-icon="Lock"
            show-password
            @keyup.enter="handleLogin"
          />
        </el-form-item>

        <el-form-item class="form-action">
          <el-button
            type="primary"
            size="large"
            class="login-btn"
            :loading="loading"
            @click="handleLogin"
          >
            {{ loading ? '登录中...' : '登 录' }}
          </el-button>
        </el-form-item>
      </el-form>

      <!-- Footer Links -->
      <div class="login-card__footer">
        <span class="footer-text">还没有账号?</span>
        <router-link to="/register" class="footer-link">立即注册</router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useUserStore } from '@/stores/user'
import { Cherry, User, Lock } from '@element-plus/icons-vue'

const router = useRouter()
const route = useRoute()
const userStore = useUserStore()

const formRef = ref(null)
const loading = ref(false)

const form = reactive({
  username: '',
  password: ''
})

const rules = reactive({
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' },
    { min: 2, max: 20, message: '用户名长度为 2-20 个字符', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, max: 20, message: '密码长度为 6-20 个字符', trigger: 'blur' }
  ]
})

async function handleLogin() {
  if (!formRef.value) return
  try {
    await formRef.value.validate()
  } catch {
    return
  }

  loading.value = true
  try {
    const success = await userStore.login({
      username: form.username,
      password: form.password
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
.login-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: var(--space-4);
  position: relative;
  overflow: hidden;
  background:
    radial-gradient(ellipse at 20% 50%, rgba(212, 114, 106, 0.08) 0%, transparent 60%),
    radial-gradient(ellipse at 80% 20%, rgba(232, 168, 124, 0.1) 0%, transparent 50%),
    radial-gradient(ellipse at 50% 80%, rgba(91, 140, 90, 0.06) 0%, transparent 50%),
    linear-gradient(160deg, #FBF7F4 0%, #F5EFE9 50%, #FBF7F4 100%);
}

/* Decorative circles */
.bg-circle {
  position: absolute;
  border-radius: 50%;
  opacity: 0.5;

  &--1 {
    width: 400px;
    height: 400px;
    top: -100px;
    right: -100px;
    background: radial-gradient(circle, rgba(212, 114, 106, 0.12) 0%, transparent 70%);
    animation: floatSlow 20s ease-in-out infinite;
  }

  &--2 {
    width: 300px;
    height: 300px;
    bottom: -50px;
    left: -80px;
    background: radial-gradient(circle, rgba(91, 140, 90, 0.1) 0%, transparent 70%);
    animation: floatSlow 25s ease-in-out infinite reverse;
  }

  &--3 {
    width: 200px;
    height: 200px;
    top: 40%;
    left: 15%;
    background: radial-gradient(circle, rgba(232, 168, 124, 0.1) 0%, transparent 70%);
    animation: floatSlow 18s ease-in-out infinite 2s;
  }
}

@keyframes floatSlow {
  0%, 100% { transform: translate(0, 0); }
  33% { transform: translate(20px, -20px); }
  66% { transform: translate(-15px, 15px); }
}

/* Card */
.login-card {
  width: 100%;
  max-width: 420px;
  background: rgba(255, 255, 255, 0.85);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border-radius: var(--radius-2xl);
  padding: var(--space-10) var(--space-8);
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

.login-card__header {
  text-align: center;
  margin-bottom: var(--space-8);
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
  width: 64px;
  height: 64px;
  border-radius: var(--radius-xl);
  background: linear-gradient(135deg, var(--color-primary) 0%, var(--color-primary-dark) 100%);
  color: white;
  margin-bottom: var(--space-4);
  box-shadow: var(--shadow-primary-lg);
}

.brand-title {
  font-family: var(--font-heading);
  font-size: var(--text-3xl);
  font-weight: var(--font-bold);
  color: var(--color-text-primary);
  margin-bottom: var(--space-2);
  letter-spacing: var(--tracking-wide);
}

.brand-slogan {
  font-size: var(--text-sm);
  color: var(--color-text-tertiary);
  letter-spacing: var(--tracking-wider);
}

/* Form */
.login-form {
  animation: fadeInUp 0.6s var(--ease-out) 0.3s both;

  :deep(.el-form-item) {
    margin-bottom: var(--space-5);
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
  margin-top: var(--space-2);
  margin-bottom: 0;
}

.login-btn {
  width: 100%;
  height: 48px;
  font-size: var(--text-base);
  font-weight: var(--font-semibold);
  border-radius: var(--radius-xl);
  letter-spacing: var(--tracking-wider);
}

/* Footer */
.login-card__footer {
  text-align: center;
  margin-top: var(--space-6);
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
