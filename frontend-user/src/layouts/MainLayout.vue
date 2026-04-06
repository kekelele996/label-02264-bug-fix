<template>
  <div class="main-layout">
    <!-- Header -->
    <header class="header">
      <div class="header__inner container">
        <!-- Logo -->
        <router-link to="/" class="header__logo">
          <span class="logo-icon">
            <el-icon :size="24"><Cherry /></el-icon>
          </span>
          <span class="logo-text">花语轩</span>
        </router-link>

        <!-- Navigation -->
        <nav class="header__nav">
          <router-link to="/" class="nav-link" active-class="nav-link--active" exact>
            <el-icon :size="16"><HomeFilled /></el-icon>
            <span>首页</span>
          </router-link>
          <router-link to="/search" class="nav-link" active-class="nav-link--active">
            <el-icon :size="16"><Search /></el-icon>
            <span>搜索</span>
          </router-link>
        </nav>

        <!-- Right Actions -->
        <div class="header__actions">
          <!-- Cart -->
          <router-link to="/cart" class="action-btn cart-btn">
            <el-badge :value="cartStore.totalCount" :hidden="cartStore.totalCount === 0" :max="99">
              <el-icon :size="22"><ShoppingCart /></el-icon>
            </el-badge>
          </router-link>

          <!-- User dropdown (logged in) -->
          <el-dropdown v-if="userStore.isLoggedIn" trigger="click" @command="handleUserCommand">
            <div class="user-trigger">
              <el-avatar :size="32" class="user-avatar">
                <el-icon :size="18"><UserFilled /></el-icon>
              </el-avatar>
              <span class="user-name">{{ userStore.userInfo?.nickname || userStore.userInfo?.username || '用户' }}</span>
              <el-icon :size="12"><ArrowDown /></el-icon>
            </div>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="orders">
                  <el-icon><List /></el-icon>
                  我的订单
                </el-dropdown-item>
                <el-dropdown-item command="cart">
                  <el-icon><ShoppingCart /></el-icon>
                  购物车
                </el-dropdown-item>
                <el-dropdown-item divided command="logout">
                  <el-icon><SwitchButton /></el-icon>
                  退出登录
                </el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>

          <!-- Not logged in -->
          <div v-else class="auth-buttons">
            <el-button type="primary" plain size="small" round @click="$router.push('/login')">
              登录
            </el-button>
            <el-button type="primary" size="small" round @click="$router.push('/register')">
              注册
            </el-button>
          </div>
        </div>
      </div>
    </header>

    <!-- Main Content -->
    <main class="main-content">
      <router-view v-slot="{ Component, route }">
        <transition name="fade-slide" mode="out-in">
          <component :is="Component" :key="route.path" />
        </transition>
      </router-view>
    </main>

    <!-- Footer -->
    <footer class="footer">
      <div class="footer__inner container">
        <div class="footer__brand">
          <div class="footer__logo">
            <el-icon :size="20"><Cherry /></el-icon>
            <span>花语轩鲜花商城</span>
          </div>
          <p class="footer__slogan">让每朵花传递心意</p>
        </div>
        <div class="footer__links">
          <div class="footer__group">
            <h4>快速导航</h4>
            <router-link to="/">首页</router-link>
            <router-link to="/search">所有鲜花</router-link>
            <router-link to="/cart">购物车</router-link>
          </div>
          <div class="footer__group">
            <h4>客户服务</h4>
            <a href="javascript:void(0)">配送说明</a>
            <a href="javascript:void(0)">售后服务</a>
            <a href="javascript:void(0)">联系我们</a>
          </div>
        </div>
        <div class="footer__bottom">
          <p>&copy; 2026 花语轩鲜花商城 · 用心传递每份花语</p>
        </div>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'
import { useCartStore } from '@/stores/cart'
import {
  Cherry,
  HomeFilled,
  Search,
  ShoppingCart,
  UserFilled,
  ArrowDown,
  List,
  SwitchButton
} from '@element-plus/icons-vue'

const router = useRouter()
const userStore = useUserStore()
const cartStore = useCartStore()

onMounted(() => {
  if (userStore.isLoggedIn) {
    cartStore.fetchCart()
    if (!userStore.userInfo) {
      userStore.fetchProfile()
    }
  }
})

function handleUserCommand(command) {
  switch (command) {
    case 'orders':
      router.push('/orders')
      break
    case 'cart':
      router.push('/cart')
      break
    case 'logout':
      userStore.logout()
      break
  }
}
</script>

<style scoped lang="scss">
.main-layout {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
}

/* ========== Header ========== */
.header {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  height: var(--header-height);
  z-index: var(--z-fixed);
  background: linear-gradient(135deg,
    rgba(251, 247, 244, 0.97) 0%,
    rgba(248, 242, 237, 0.97) 50%,
    rgba(251, 247, 244, 0.97) 100%
  );
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-bottom: 1px solid rgba(212, 114, 106, 0.1);
  box-shadow: 0 1px 12px rgba(212, 114, 106, 0.06);
}

.header__inner {
  display: flex;
  align-items: center;
  height: 100%;
  gap: var(--space-8);
}

.header__logo {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  text-decoration: none;
  flex-shrink: 0;

  .logo-icon {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 40px;
    height: 40px;
    border-radius: var(--radius-lg);
    background: linear-gradient(135deg, var(--color-primary) 0%, var(--color-primary-dark) 100%);
    color: white;
    box-shadow: var(--shadow-primary);
  }

  .logo-text {
    font-family: var(--font-heading);
    font-size: var(--text-2xl);
    font-weight: var(--font-bold);
    color: var(--color-text-primary);
    letter-spacing: var(--tracking-wide);
  }
}

.header__nav {
  display: flex;
  align-items: center;
  gap: var(--space-1);
  flex: 1;
}

.nav-link {
  display: flex;
  align-items: center;
  gap: var(--space-1);
  padding: var(--space-2) var(--space-4);
  font-size: var(--text-sm);
  font-weight: var(--font-medium);
  color: var(--color-text-secondary);
  text-decoration: none;
  border-radius: var(--radius-md);
  transition: all var(--duration-fast) var(--ease-default);

  &:hover {
    color: var(--color-primary);
    background: rgba(212, 114, 106, 0.06);
  }

  &--active {
    color: var(--color-primary);
    background: rgba(212, 114, 106, 0.1);
  }
}

.header__actions {
  display: flex;
  align-items: center;
  gap: var(--space-4);
  flex-shrink: 0;
}

.action-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  border-radius: var(--radius-md);
  color: var(--color-text-secondary);
  transition: all var(--duration-fast) var(--ease-default);
  text-decoration: none;

  &:hover {
    color: var(--color-primary);
    background: rgba(212, 114, 106, 0.06);
  }
}

.user-trigger {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  cursor: pointer;
  padding: var(--space-1) var(--space-2);
  border-radius: var(--radius-md);
  transition: background var(--duration-fast) var(--ease-default);

  &:hover {
    background: rgba(212, 114, 106, 0.06);
  }
}

.user-avatar {
  background: linear-gradient(135deg, var(--color-primary-light) 0%, var(--color-primary) 100%);
  color: white;
}

.user-name {
  font-size: var(--text-sm);
  font-weight: var(--font-medium);
  color: var(--color-text-primary);
  max-width: 80px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.auth-buttons {
  display: flex;
  gap: var(--space-2);
}

/* ========== Main Content ========== */
.main-content {
  flex: 1;
  margin-top: var(--header-height);
  min-height: calc(100vh - var(--header-height));
}

/* ========== Footer ========== */
.footer {
  background: var(--color-neutral-800);
  color: var(--color-neutral-300);
  padding: var(--space-12) 0 var(--space-6);
  margin-top: var(--space-16);
}

.footer__inner {
  display: flex;
  flex-direction: column;
  gap: var(--space-8);
}

.footer__brand {
  text-align: center;
}

.footer__logo {
  display: inline-flex;
  align-items: center;
  gap: var(--space-2);
  font-family: var(--font-heading);
  font-size: var(--text-xl);
  font-weight: var(--font-bold);
  color: var(--color-neutral-50);
  margin-bottom: var(--space-2);
}

.footer__slogan {
  font-size: var(--text-sm);
  color: var(--color-neutral-400);
  letter-spacing: var(--tracking-wider);
}

.footer__links {
  display: flex;
  justify-content: center;
  gap: var(--space-16);

  .footer__group {
    display: flex;
    flex-direction: column;
    gap: var(--space-2);

    h4 {
      font-family: var(--font-heading);
      font-size: var(--text-sm);
      font-weight: var(--font-semibold);
      color: var(--color-neutral-100);
      margin-bottom: var(--space-1);
    }

    a {
      font-size: var(--text-sm);
      color: var(--color-neutral-400);
      text-decoration: none;
      transition: color var(--duration-fast) var(--ease-default);

      &:hover {
        color: var(--color-primary-light);
      }
    }
  }
}

.footer__bottom {
  text-align: center;
  padding-top: var(--space-6);
  border-top: 1px solid var(--color-neutral-700);

  p {
    font-size: var(--text-xs);
    color: var(--color-neutral-500);
    letter-spacing: var(--tracking-wide);
  }
}

/* ========== Responsive ========== */
@media (max-width: 768px) {
  .header__nav {
    display: none;
  }

  .user-name {
    display: none;
  }

  .footer__links {
    gap: var(--space-8);
  }

  .auth-buttons .el-button span {
    font-size: var(--text-xs);
  }
}
</style>
