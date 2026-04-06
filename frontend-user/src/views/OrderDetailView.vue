<template>
  <div class="order-detail-page container">
    <!-- Back Link -->
    <div class="page-header">
      <el-button text @click="$router.push('/orders')" class="back-btn">
        <el-icon :size="18"><ArrowLeft /></el-icon>
        返回订单列表
      </el-button>
    </div>

    <!-- Loading Skeleton -->
    <div v-if="loading" class="detail-skeleton">
      <el-skeleton animated>
        <template #template>
          <div class="skeleton-block">
            <el-skeleton-item variant="h1" style="width: 40%; height: 28px" />
            <el-skeleton-item variant="text" style="width: 30%; margin-top: 12px" />
            <el-skeleton-item variant="text" style="width: 60%; margin-top: 20px" />
            <el-skeleton-item variant="text" style="width: 50%; margin-top: 8px" />
            <el-skeleton-item variant="text" style="width: 70%; margin-top: 8px" />
          </div>
        </template>
      </el-skeleton>
    </div>

    <!-- Not Found -->
    <EmptyState
      v-else-if="!order"
      title="订单不存在"
      description="该订单可能已被删除"
      button-text="返回订单列表"
      button-link="/orders"
    />

    <!-- Order Detail Content -->
    <div v-else class="detail-content">
      <!-- Order Status Banner -->
      <div class="status-banner" :class="`status-banner--${getStatusKey(order.status)}`">
        <div class="status-banner__left">
          <el-icon :size="28"><component :is="getStatusIcon(order.status)" /></el-icon>
          <div>
            <h2 class="status-text">{{ getStatusText(order.status) }}</h2>
            <p class="status-desc">{{ getStatusDesc(order.status) }}</p>
          </div>
        </div>
        <div class="status-banner__actions" v-if="order.status === 0">
          <el-button
            type="primary"
            @click="goToPay"
          >
            立即支付
          </el-button>
          <el-button
            type="danger"
            plain
            @click="handleCancel"
            :loading="cancelling"
          >
            取消订单
          </el-button>
        </div>
        <div class="status-banner__actions" v-else-if="order.status === 2">
          <el-button
            type="primary"
            @click="handleConfirm"
            :loading="confirming"
          >
            确认收货
          </el-button>
        </div>
      </div>

      <div class="detail-grid">
        <!-- Left Column -->
        <div class="detail-main">
          <!-- Order Items -->
          <div class="info-card">
            <h3 class="info-card__title">
              <el-icon :size="18"><Goods /></el-icon>
              订单商品
            </h3>
            <div class="items-list">
              <div
                v-for="(item, index) in (order.items || [])"
                :key="item.id || index"
                class="item-row"
              >
                <div class="item-row__image">
                  <el-image
                    :src="item.image_url || item.flower_image || '/placeholder-flower.png'"
                    fit="cover"
                    @click="goToFlower(item)"
                  >
                    <template #error>
                      <div class="img-error">
                        <el-icon :size="20" color="var(--color-neutral-300)"><PictureFilled /></el-icon>
                      </div>
                    </template>
                  </el-image>
                </div>
                <div class="item-row__info">
                  <span class="item-row__name" @click="goToFlower(item)">
                    {{ item.name || item.flower_name || '鲜花' }}
                  </span>
                  <span class="item-row__unit">
                    ¥{{ Number(item.price || item.flower_price || 0).toFixed(2) }} x {{ item.quantity }}
                  </span>
                </div>
                <span class="item-row__subtotal">
                  ¥{{ (Number(item.price || item.flower_price || 0) * item.quantity).toFixed(2) }}
                </span>
              </div>
            </div>
          </div>

          <!-- Receiver Info -->
          <div class="info-card">
            <h3 class="info-card__title">
              <el-icon :size="18"><Location /></el-icon>
              收货信息
            </h3>
            <div class="info-rows">
              <div class="info-row">
                <span class="info-label">
                  <el-icon :size="14"><User /></el-icon>
                  收件人
                </span>
                <span class="info-value">{{ order.receiver_name || '-' }}</span>
              </div>
              <div class="info-row">
                <span class="info-label">
                  <el-icon :size="14"><Phone /></el-icon>
                  手机号
                </span>
                <span class="info-value">{{ order.receiver_phone || '-' }}</span>
              </div>
              <div class="info-row">
                <span class="info-label">
                  <el-icon :size="14"><MapLocation /></el-icon>
                  地址
                </span>
                <span class="info-value">{{ order.receiver_address || '-' }}</span>
              </div>
              <div v-if="order.remark" class="info-row">
                <span class="info-label">
                  <el-icon :size="14"><EditPen /></el-icon>
                  备注
                </span>
                <span class="info-value">{{ order.remark }}</span>
              </div>
            </div>
          </div>
        </div>

        <!-- Right Column: Summary -->
        <div class="detail-sidebar">
          <!-- Order Info -->
          <div class="info-card">
            <h3 class="info-card__title">
              <el-icon :size="18"><Document /></el-icon>
              订单信息
            </h3>
            <div class="info-rows">
              <div class="info-row">
                <span class="info-label">订单编号</span>
                <span class="info-value info-value--mono">{{ order.order_no || `#${order.id}` }}</span>
              </div>
              <div class="info-row">
                <span class="info-label">下单时间</span>
                <span class="info-value">{{ formatDate(order.created_at || order.create_time) }}</span>
              </div>
              <div class="info-row">
                <span class="info-label">订单状态</span>
                <el-tag :type="getStatusType(order.status)" size="small" effect="light">
                  {{ getStatusText(order.status) }}
                </el-tag>
              </div>
            </div>
          </div>

          <!-- Price Summary -->
          <div class="info-card">
            <h3 class="info-card__title">
              <el-icon :size="18"><Wallet /></el-icon>
              价格明细
            </h3>
            <div class="price-rows">
              <div class="price-row">
                <span>商品总计</span>
                <span>¥{{ Number(order.total_amount || order.total_price || computedTotal).toFixed(2) }}</span>
              </div>
              <div class="price-row">
                <span>运费</span>
                <span class="text-success">免运费</span>
              </div>
              <div class="price-row price-row--total">
                <span>实付金额</span>
                <span class="price-final">¥{{ Number(order.total_amount || order.total_price || computedTotal).toFixed(2) }}</span>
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
import { getOrderDetail, cancelOrder, confirmOrder } from '@/api/order'
import { formatDate } from '@/utils'
import EmptyState from '@/components/ui/EmptyState.vue'
import {
  ArrowLeft,
  Goods,
  Location,
  User,
  Phone,
  MapLocation,
  EditPen,
  Document,
  Wallet,
  PictureFilled,
  Clock,
  CircleCheckFilled,
  Promotion,
  SuccessFilled,
  CircleCloseFilled
} from '@element-plus/icons-vue'

const route = useRoute()
const router = useRouter()

const order = ref(null)
const loading = ref(true)
const cancelling = ref(false)
const confirming = ref(false)

const statusConfig = {
  0: { key: 'pending', text: '待付款', type: 'warning', desc: '请尽快完成支付', icon: Clock },
  1: { key: 'paid', text: '已付款', type: '', desc: '等待商家发货', icon: CircleCheckFilled },
  2: { key: 'shipped', text: '已发货', type: 'info', desc: '鲜花正在配送途中', icon: Promotion },
  3: { key: 'completed', text: '已完成', type: 'success', desc: '感谢您的购买', icon: SuccessFilled },
  4: { key: 'cancelled', text: '已取消', type: 'danger', desc: '订单已取消', icon: CircleCloseFilled }
}

function getStatusKey(status) {
  return statusConfig[status]?.key || 'pending'
}

function getStatusText(status) {
  return statusConfig[status]?.text || `状态${status}` || '未知'
}

function getStatusType(status) {
  return statusConfig[status]?.type || 'info'
}

function getStatusDesc(status) {
  return statusConfig[status]?.desc || ''
}

function getStatusIcon(status) {
  return statusConfig[status]?.icon || Document
}

const computedTotal = computed(() => {
  if (!order.value?.items) return 0
  return order.value.items.reduce(
    (sum, item) => sum + Number(item.price || item.flower_price || 0) * item.quantity,
    0
  )
})

onMounted(() => {
  loadOrder()
})

async function loadOrder() {
  loading.value = true
  try {
    const res = await getOrderDetail(route.params.id)
    order.value = res
  } catch (e) {
    console.error('Failed to load order:', e)
    order.value = null
  } finally {
    loading.value = false
  }
}

async function goToPay() {
  router.push(`/payment/${order.value.id}`)
}

async function handleConfirm() {
  if (!order.value) return
  confirming.value = true
  try {
    await confirmOrder(order.value.id)
    ElMessage.success('确认收货成功')
    await loadOrder()
  } catch (e) {
    console.error('Confirm failed:', e)
  } finally {
    confirming.value = false
  }
}

async function handleCancel() {
  try {
    await ElMessageBox.confirm(
      '确定要取消此订单吗? 此操作不可撤销。',
      '取消订单',
      {
        confirmButtonText: '确定取消',
        cancelButtonText: '暂不取消',
        type: 'warning'
      }
    )
    cancelling.value = true
    await cancelOrder(order.value.id)
    ElMessage.success('订单已取消')
    await loadOrder()
  } catch (e) {
    if (e !== 'cancel') {
      console.error('Cancel order failed:', e)
    }
  } finally {
    cancelling.value = false
  }
}

function goToFlower(item) {
  const id = item.flower_id || item.id
  if (id) {
    router.push(`/flower/${id}`)
  }
}
</script>

<style scoped lang="scss">
.order-detail-page {
  padding-top: var(--space-6);
  padding-bottom: var(--space-12);
  min-height: 60vh;
}

/* ========== Header ========== */
.page-header {
  margin-bottom: var(--space-4);
  animation: fadeIn 0.4s var(--ease-out);
}

.back-btn {
  font-size: var(--text-sm);
  color: var(--color-text-secondary);
  padding: var(--space-1) 0;
}

/* ========== Skeleton ========== */
.skeleton-block {
  background: var(--color-bg-elevated);
  border-radius: var(--radius-xl);
  padding: var(--space-6);
}

/* ========== Status Banner ========== */
.status-banner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: var(--space-6);
  border-radius: var(--radius-xl);
  margin-bottom: var(--space-6);
  animation: fadeIn 0.5s var(--ease-out);

  &--pending {
    background: linear-gradient(135deg, rgba(232, 168, 124, 0.12) 0%, rgba(232, 168, 124, 0.04) 100%);
    border: 1px solid rgba(232, 168, 124, 0.2);
    color: var(--color-accent-darker);
  }

  &--paid {
    background: linear-gradient(135deg, rgba(212, 114, 106, 0.1) 0%, rgba(212, 114, 106, 0.03) 100%);
    border: 1px solid rgba(212, 114, 106, 0.15);
    color: var(--color-primary-dark);
  }

  &--shipped {
    background: linear-gradient(135deg, rgba(107, 155, 210, 0.1) 0%, rgba(107, 155, 210, 0.03) 100%);
    border: 1px solid rgba(107, 155, 210, 0.15);
    color: var(--color-info);
  }

  &--completed {
    background: linear-gradient(135deg, rgba(91, 140, 90, 0.1) 0%, rgba(91, 140, 90, 0.03) 100%);
    border: 1px solid rgba(91, 140, 90, 0.15);
    color: var(--color-secondary-dark);
  }

  &--cancelled {
    background: linear-gradient(135deg, rgba(220, 68, 70, 0.08) 0%, rgba(220, 68, 70, 0.02) 100%);
    border: 1px solid rgba(220, 68, 70, 0.12);
    color: var(--color-error);
  }
}

.status-banner__left {
  display: flex;
  align-items: center;
  gap: var(--space-4);
}

.status-banner__actions {
  display: flex;
  align-items: center;
  gap: var(--space-3);
}

.status-text {
  font-family: var(--font-heading);
  font-size: var(--text-xl);
  font-weight: var(--font-bold);
  margin-bottom: 2px;
}

.status-desc {
  font-size: var(--text-sm);
  opacity: 0.8;
}

/* ========== Grid ========== */
.detail-grid {
  display: grid;
  grid-template-columns: 1fr 360px;
  gap: var(--space-6);
  align-items: start;
}

/* ========== Info Card ========== */
.info-card {
  background: var(--color-bg-elevated);
  border-radius: var(--radius-xl);
  border: 1px solid var(--color-border-light);
  box-shadow: var(--shadow-sm);
  padding: var(--space-6);
  margin-bottom: var(--space-5);
  animation: fadeIn 0.5s var(--ease-out);
}

.info-card__title {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  font-family: var(--font-heading);
  font-size: var(--text-base);
  font-weight: var(--font-semibold);
  color: var(--color-text-primary);
  margin-bottom: var(--space-4);
  padding-bottom: var(--space-3);
  border-bottom: 1px solid var(--color-border-light);
}

/* Items List */
.items-list {
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
}

.item-row {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  padding: var(--space-2) 0;

  &:not(:last-child) {
    border-bottom: 1px dashed var(--color-border-light);
    padding-bottom: var(--space-3);
  }
}

.item-row__image {
  width: 64px;
  height: 64px;
  border-radius: var(--radius-md);
  overflow: hidden;
  flex-shrink: 0;
  background: var(--color-bg-sunken);
  cursor: pointer;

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

.item-row__info {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 2px;
  min-width: 0;
}

.item-row__name {
  font-size: var(--text-sm);
  font-weight: var(--font-medium);
  color: var(--color-text-primary);
  cursor: pointer;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;

  &:hover {
    color: var(--color-primary);
  }
}

.item-row__unit {
  font-size: var(--text-xs);
  color: var(--color-text-tertiary);
}

.item-row__subtotal {
  font-weight: var(--font-semibold);
  color: var(--color-text-primary);
  flex-shrink: 0;
}

/* Info Rows */
.info-rows {
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
}

.info-row {
  display: flex;
  align-items: flex-start;
  gap: var(--space-3);
}

.info-label {
  display: flex;
  align-items: center;
  gap: var(--space-1);
  font-size: var(--text-sm);
  color: var(--color-text-tertiary);
  flex-shrink: 0;
  min-width: 80px;
}

.info-value {
  font-size: var(--text-sm);
  color: var(--color-text-primary);
  word-break: break-all;

  &--mono {
    font-family: var(--font-mono);
    font-size: var(--text-xs);
  }
}

/* Price Rows */
.price-rows {
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
}

.price-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: var(--text-sm);
  color: var(--color-text-secondary);

  &--total {
    padding-top: var(--space-3);
    border-top: 1px dashed var(--color-border);
    margin-top: var(--space-1);
  }
}

.text-success {
  color: var(--color-secondary);
}

.price-final {
  font-family: var(--font-heading);
  font-size: var(--text-xl);
  font-weight: var(--font-bold);
  color: var(--color-primary);
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(12px); }
  to { opacity: 1; transform: translateY(0); }
}

/* ========== Responsive ========== */
@media (max-width: 1024px) {
  .detail-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 768px) {
  .status-banner {
    flex-direction: column;
    gap: var(--space-4);
    text-align: center;

    .status-banner__left {
      flex-direction: column;
    }
  }
}
</style>
