<template>
  <div class="empty-state">
    <div class="empty-state__icon">
      <el-icon :size="64" color="var(--color-neutral-300)">
        <component :is="icon" />
      </el-icon>
    </div>
    <h3 class="empty-state__title">{{ title }}</h3>
    <p v-if="description" class="empty-state__desc">{{ description }}</p>
    <div v-if="buttonText" class="empty-state__action">
      <el-button
        type="primary"
        round
        size="large"
        @click="handleClick"
      >
        {{ buttonText }}
      </el-button>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { ShoppingBag } from '@element-plus/icons-vue'

const props = defineProps({
  icon: {
    type: [Object, String],
    default: () => ShoppingBag
  },
  title: {
    type: String,
    default: '暂无数据'
  },
  description: {
    type: String,
    default: ''
  },
  buttonText: {
    type: String,
    default: ''
  },
  buttonLink: {
    type: String,
    default: ''
  }
})

const router = useRouter()

function handleClick() {
  if (props.buttonLink) {
    router.push(props.buttonLink)
  }
}
</script>

<style scoped lang="scss">
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: var(--space-16) var(--space-4);
  text-align: center;
  animation: fadeIn 0.5s var(--ease-out);
}

.empty-state__icon {
  margin-bottom: var(--space-6);
  opacity: 0.6;
}

.empty-state__title {
  font-family: var(--font-heading);
  font-size: var(--text-xl);
  font-weight: var(--font-semibold);
  color: var(--color-text-secondary);
  margin-bottom: var(--space-2);
}

.empty-state__desc {
  font-size: var(--text-sm);
  color: var(--color-text-tertiary);
  max-width: 320px;
  line-height: var(--leading-relaxed);
  margin-bottom: var(--space-6);
}

.empty-state__action {
  margin-top: var(--space-2);
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(12px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>
