<template>
  <div class="payment-page">
    <div class="payment-inner container">
      <!-- Header -->
      <div class="payment-header">
        <el-button text @click="handleBack" class="back-btn">
          <el-icon :size="18"><ArrowLeft /></el-icon>
          返回
        </el-button>
        <h1 class="payment-title">收银台</h1>
      </div>

      <!-- Loading -->
      <div v-if="loading" class="payment-loading">
        <el-skeleton animated>
          <template #template>
            <div class="skeleton-block">
              <el-skeleton-item variant="h1" style="width: 50%; height: 32px" />
              <el-skeleton-item variant="text" style="width: 80%; margin-top: 16px" />
              <el-skeleton-item variant="text" style="width: 60%; margin-top: 8px" />
              <el-skeleton-item variant="image" style="width: 100%; height: 120px; margin-top: 24px" />
            </div>
          </template>
        </el-skeleton>
      </div>

      <!-- Not Found -->
      <EmptyState
        v-else-if="!order"
        title="订单不存在"
        description="该订单可能已失效或不存在"
        button-text="返回订单列表"
        button-link="/orders"
      />

      <!-- Payment Content -->
      <div v-else class="payment-content">
        <div class="payment-layout">
          <!-- Left: Order Info -->
          <div class="payment-main">
            <div class="order-card">
              <h2 class="order-card__title">
                <el-icon :size="20"><Document /></el-icon>
                订单信息
              </h2>
              <div class="order-no">订单编号：{{ order.order_no || `#${order.id}` }}</div>
              <div class="order-items">
                <div
                  v-for="(item, index) in (order.items || [])"
                  :key="item.id || index"
                  class="order-item"
                >
                  <div class="order-item__image">
                    <el-image
                      :src="item.image_url || item.flower_image || '/placeholder-flower.png'"
                      fit="cover"
                    >
                      <template #error>
                        <div class="img-error">
                          <el-icon :size="20" color="var(--color-neutral-300)"><PictureFilled /></el-icon>
                        </div>
                      </template>
                    </el-image>
                  </div>
                  <div class="order-item__info">
                    <span class="order-item__name">{{ item.name || item.flower_name || '鲜花' }}</span>
                    <span class="order-item__qty">x{{ item.quantity }}</span>
                  </div>
                  <span class="order-item__price">
                    ¥{{ (Number(item.price || item.flower_price || 0) * item.quantity).toFixed(2) }}
                  </span>
                </div>
              </div>
            </div>

          </div>

          <!-- Right: Pay Panel -->
          <div class="payment-sidebar">
            <div class="pay-card">
              <h3 class="pay-card__title">支付金额</h3>
              <div class="pay-amount">
                <span class="pay-currency">¥</span>
                <span class="pay-value">{{ amountDisplay }}</span>
              </div>
              <div class="pay-actions">
                <el-button
                  type="primary"
                  size="large"
                  class="pay-btn"
                  :loading="paying"
                  @click="handlePay"
                >
                  {{ paying ? '支付中...' : '确认支付' }}
                </el-button>
                <el-button
                  type="default"
                  size="large"
                  class="cancel-btn"
                  :disabled="paying"
                  @click="handleCancel"
                >
                  取消订单
                </el-button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessageBox, ElMessage } from 'element-plus'
import { getOrderDetail, payOrder, cancelOrder } from '@/api/order'
import EmptyState from '@/components/ui/EmptyState.vue'
import {
  ArrowLeft,
  Document,
  PictureFilled
} from '@element-plus/icons-vue'

const route = useRoute()
const router = useRouter()

const order = ref(null)
const loading = ref(true)
const paying = ref(false)

const amountDisplay = computed(() => {
  if (!order.value) return '0.00'
  const total = order.value.total_amount ?? order.value.total_price ?? 0
  if (order.value.items?.length) {
    const computed = order.value.items.reduce(
      (sum, item) => sum + Number(item.price || item.flower_price || 0) * item.quantity,
      0
    )
    return (computed || total).toFixed(2)
  }
  return Number(total).toFixed(2)
})

onMounted(() => {
  loadOrder()
})

async function loadOrder() {
  const orderId = route.params.orderId
  if (!orderId) {
    order.value = null
    loading.value = false
    return
  }
  loading.value = true
  try {
    const res = await getOrderDetail(orderId)
    order.value = res
    if (res.status !== 0) {
      ElMessage.info('该订单已支付或已取消，即将跳转订单详情')
      router.replace(`/orders/${orderId}`)
    }
  } catch (e) {
    console.error('Failed to load order:', e)
    order.value = null
  } finally {
    loading.value = false
  }
}

function handleBack() {
  if (order.value?.id) {
    router.push(`/orders/${order.value.id}`)
  } else {
    router.push('/orders')
  }
}

async function handlePay() {
  if (!order.value) return
  paying.value = true
  try {
    await payOrder(order.value.id)
    ElMessage.success('支付成功')
    router.replace(`/orders/${order.value.id}`)
  } catch (e) {
    console.error('Pay failed:', e)
  } finally {
    paying.value = false
  }
}

async function handleCancel() {
  try {
    await ElMessageBox.confirm(
      '确定要取消此订单吗？取消后需重新下单。',
      '取消订单',
      {
        confirmButtonText: '确定取消',
        cancelButtonText: '暂不取消',
        type: 'warning'
      }
    )
    await cancelOrder(order.value.id)
    ElMessage.success('订单已取消')
    router.replace('/orders')
  } catch (e) {
    if (e !== 'cancel') {
      console.error('Cancel failed:', e)
    }
  }
}
</script>

<style scoped lang="scss">
.payment-page {
  min-height: 100vh;
  background:
    radial-gradient(ellipse at 0% 0%, rgba(212, 114, 106, 0.04) 0%, transparent 50%),
    var(--color-bg);
  padding-top: var(--space-6);
  padding-bottom: var(--space-12);
}

.payment-header {
  display: flex;
  align-items: center;
  gap: var(--space-4);
  margin-bottom: var(--space-8);
  animation: fadeIn 0.4s var(--ease-out);
}

.back-btn {
  font-size: var(--text-sm);
  color: var(--color-text-secondary);
}

.payment-title {
  font-family: var(--font-heading);
  font-size: var(--text-3xl);
  font-weight: var(--font-bold);
  color: var(--color-text-primary);
}

.payment-loading {
  .skeleton-block {
    background: var(--color-bg-elevated);
    border-radius: var(--radius-xl);
    padding: var(--space-6);
  }
}

.payment-layout {
  display: grid;
  grid-template-columns: 1fr 360px;
  gap: var(--space-6);
  align-items: start;
}

.order-card {
  background: var(--color-bg-elevated);
  border-radius: var(--radius-xl);
  border: 1px solid var(--color-border-light);
  box-shadow: var(--shadow-sm);
  padding: var(--space-6);
  margin-bottom: var(--space-5);
  animation: fadeIn 0.5s var(--ease-out);
}

.order-card__title {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  font-family: var(--font-heading);
  font-size: var(--text-lg);
  font-weight: var(--font-semibold);
  color: var(--color-text-primary);
  margin-bottom: var(--space-4);
  padding-bottom: var(--space-3);
  border-bottom: 1px solid var(--color-border-light);
}

.order-no {
  font-size: var(--text-sm);
  color: var(--color-text-secondary);
  margin-bottom: var(--space-4);
}

.order-items {
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
}

.order-item {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  padding: var(--space-2) 0;
}

.order-item__image {
  width: 64px;
  height: 64px;
  border-radius: var(--radius-md);
  overflow: hidden;
  flex-shrink: 0;
  background: var(--color-bg-sunken);

  .el-image {
    width: 100%;
    height: 100%;
  }

  .img-error {
    width: 100%;
    height: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
  }
}

.order-item__info {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 2px;
  min-width: 0;
}

.order-item__name {
  font-size: var(--text-sm);
  font-weight: var(--font-medium);
  color: var(--color-text-primary);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.order-item__qty {
  font-size: var(--text-xs);
  color: var(--color-text-tertiary);
}

.order-item__price {
  font-weight: var(--font-semibold);
  color: var(--color-text-primary);
  flex-shrink: 0;
}

.pay-card {
  background: var(--color-bg-elevated);
  border-radius: var(--radius-xl);
  border: 1px solid var(--color-border-light);
  box-shadow: var(--shadow-md);
  padding: var(--space-6);
  position: sticky;
  top: calc(var(--header-height) + var(--space-6));
  animation: fadeIn 0.5s var(--ease-out) 0.2s both;
}

.pay-card__title {
  font-family: var(--font-heading);
  font-size: var(--text-lg);
  font-weight: var(--font-semibold);
  color: var(--color-text-primary);
  margin-bottom: var(--space-5);
  padding-bottom: var(--space-3);
  border-bottom: 1px solid var(--color-border-light);
}

.pay-amount {
  margin-bottom: var(--space-6);
}

.pay-currency {
  font-size: var(--text-xl);
  font-weight: var(--font-semibold);
  color: var(--color-primary);
}

.pay-value {
  font-family: var(--font-heading);
  font-size: var(--text-3xl);
  font-weight: var(--font-bold);
  color: var(--color-primary);
}

.pay-actions {
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
}

.pay-btn,
.cancel-btn {
  width: 100%;
  height: 52px;
  font-size: var(--text-base);
  font-weight: var(--font-semibold);
  border-radius: var(--radius-xl);
  margin: 0;
}

.pay-btn {
  letter-spacing: var(--tracking-wider);
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(12px); }
  to { opacity: 1; transform: translateY(0); }
}

@media (max-width: 1024px) {
  .payment-layout {
    grid-template-columns: 1fr;
  }

  .pay-card {
    position: static;
  }
}
</style>
