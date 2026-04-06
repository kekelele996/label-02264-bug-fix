<template>
  <div class="admin-layout">
    <aside class="sidebar">
      <div class="sidebar-header">
        <span class="sidebar-logo">
          <el-icon :size="22"><Cherry /></el-icon>
        </span>
        <span class="sidebar-title">花语轩管理</span>
      </div>
      <el-menu
        :default-active="$route.path"
        router
        class="sidebar-menu"
        background-color="transparent"
        text-color="rgba(255,255,255,0.85)"
        active-text-color="#fff"
      >
        <el-menu-item index="/orders">
          <el-icon><Document /></el-icon>
          <span>订单管理</span>
        </el-menu-item>
        <el-menu-item index="/flowers">
          <el-icon><Goods /></el-icon>
          <span>商品管理</span>
        </el-menu-item>
      </el-menu>
    </aside>
    <div class="main-wrapper">
      <header class="header">
        <h1 class="header-title">{{ $route.meta.title || '管理后台' }}</h1>
        <el-dropdown @command="handleCommand" trigger="click">
          <span class="user-dropdown">
            <el-icon><User /></el-icon>
            {{ userStore.nickname || '管理员' }}
            <el-icon><ArrowDown /></el-icon>
          </span>
          <template #dropdown>
            <el-dropdown-menu>
              <el-dropdown-item command="logout">
                <el-icon><SwitchButton /></el-icon>
                退出登录
              </el-dropdown-item>
            </el-dropdown-menu>
          </template>
        </el-dropdown>
      </header>
      <main class="content">
        <router-view />
      </main>
    </div>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'
import { Cherry, Document, Goods, User, ArrowDown, SwitchButton } from '@element-plus/icons-vue'

const router = useRouter()
const userStore = useUserStore()

onMounted(() => {
  if (!userStore.user && userStore.token) {
    userStore.fetchProfile().catch(() => userStore.logout())
  }
})

function handleCommand(cmd) {
  if (cmd === 'logout') {
    userStore.logout()
    router.push('/login')
  }
}
</script>

<style scoped lang="scss">
.admin-layout {
  display: flex;
  min-height: 100vh;
}

.sidebar {
  width: var(--sidebar-width);
  background: linear-gradient(180deg, var(--color-primary-darker) 0%, var(--color-primary-dark) 50%, var(--color-primary) 100%);
  flex-shrink: 0;
  box-shadow: var(--shadow-md);
}

.sidebar-header {
  height: var(--header-height);
  display: flex;
  align-items: center;
  gap: var(--space-3);
  padding: 0 var(--space-6);
  color: #fff;
}

.sidebar-logo {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 36px;
  height: 36px;
  border-radius: var(--radius-lg);
  background: rgba(255, 255, 255, 0.2);
  color: #fff;
}

.sidebar-title {
  font-family: var(--font-heading);
  font-size: var(--text-lg);
  font-weight: var(--font-bold);
  letter-spacing: 0.02em;
}

.sidebar-menu {
  border: none !important;
  padding: var(--space-2) 0;

  :deep(.el-menu-item) {
    margin: var(--space-1) var(--space-3);
    border-radius: var(--radius-md);
    transition: all var(--duration-fast) var(--ease-default);

    &:hover {
      background: rgba(255, 255, 255, 0.12) !important;
    }

    &.is-active {
      background: rgba(255, 255, 255, 0.2) !important;
      color: #fff !important;
    }
  }
}

.main-wrapper {
  flex: 1;
  display: flex;
  flex-direction: column;
  min-width: 0;
}

.header {
  height: var(--header-height);
  background: var(--color-bg-elevated);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 var(--space-6);
  border-bottom: 1px solid var(--color-border-light);
  box-shadow: var(--shadow-sm);
}

.header-title {
  font-family: var(--font-heading);
  font-size: var(--text-lg);
  font-weight: var(--font-semibold);
  color: var(--color-text-primary);
}

.user-dropdown {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  cursor: pointer;
  padding: var(--space-2) var(--space-3);
  border-radius: var(--radius-md);
  color: var(--color-text-secondary);
  font-size: var(--text-sm);
  transition: all var(--duration-fast) var(--ease-default);

  &:hover {
    color: var(--color-primary);
    background: rgba(212, 114, 106, 0.06);
  }
}

.content {
  flex: 1;
  padding: var(--space-6);
  background:
    radial-gradient(ellipse at 0% 0%, rgba(212, 114, 106, 0.04) 0%, transparent 50%),
    var(--color-bg);
  min-height: calc(100vh - var(--header-height));
}
</style>
