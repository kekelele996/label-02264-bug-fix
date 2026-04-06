<template>
  <div class="order-detail-page">
    <div class="page-header">
      <el-button text @click="$router.push('/orders')" class="back-btn">
        <el-icon :size="18"><ArrowLeft /></el-icon>
        返回订单列表
      </el-button>
    </div>

    <div v-if="loading" class="detail-skeleton">
      <el-skeleton animated>
        <template #template>
          <div class="skeleton-block">
            <el-skeleton-item variant="h1" style="width: 40%; height: 28px" />
            <el-skeleton-item variant="text" style="width: 80%; margin-top: 16px" />
          </div>
        </template>
      </el-skeleton>
    </div>

    <div v-else-if="!order" class="empty-state">
      <p>订单不存在</p>
      <el-button type="primary" @click="$router.push('/orders')">返回订单列表</el-button>
    </div>

    <div v-else class="detail-content">
      <div class="status-banner" :class="`status-banner--${getStatusKey(order.status)}`">
        <div class="status-banner__left">
          <el-icon :size="24"><Document /></el-icon>
          <div>
            <h2 class="status-text">{{ getStatusText(order.status) }}</h2>
            <p class="status-desc">订单号：{{ order.order_no }}</p>
          </div>
        </div>
        <el-button
          v-if="order.status === 1"
          type="primary"
          size="large"
          class="ship-btn"
          :loading="shipping"
          @click="handleShip"
        >
          发货
        </el-button>
      </div>

      <div class="detail-grid">
        <div class="detail-main">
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
                  >
                    <template #error>
                      <div class="img-error"><el-icon><PictureFilled /></el-icon></div>
                    </template>
                  </el-image>
                </div>
                <div class="item-row__info">
                  <span class="item-row__name">{{ item.name || item.flower_name || '鲜花' }}</span>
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

          <div class="info-card">
            <h3 class="info-card__title">
              <el-icon :size="18"><Location /></el-icon>
              收货信息
            </h3>
            <div class="info-rows">
              <div class="info-row">
                <span class="info-label">收件人</span>
                <span class="info-value">{{ order.receiver_name || '-' }}</span>
              </div>
              <div class="info-row">
                <span class="info-label">手机号</span>
                <span class="info-value">{{ order.receiver_phone || '-' }}</span>
              </div>
              <div class="info-row">
                <span class="info-label">地址</span>
                <span class="info-value">{{ order.receiver_address || '-' }}</span>
              </div>
              <div v-if="order.remark" class="info-row">
                <span class="info-label">备注</span>
                <span class="info-value">{{ order.remark }}</span>
              </div>
            </div>
          </div>
        </div>

        <div class="detail-sidebar">
          <div class="info-card">
            <h3 class="info-card__title">
              <el-icon :size="18"><Document /></el-icon>
              订单信息
            </h3>
            <div class="info-rows">
              <div class="info-row">
                <span class="info-label">订单编号</span>
                <span class="info-value info-value--mono">{{ order.order_no }}</span>
              </div>
              <div class="info-row">
                <span class="info-label">用户ID</span>
                <span class="info-value">{{ order.user_id }}</span>
              </div>
              <div class="info-row">
                <span class="info-label">下单时间</span>
                <span class="info-value">{{ formatDate(order.created_at) }}</span>
              </div>
              <div class="info-row">
                <span class="info-label">订单状态</span>
                <el-tag :type="getStatusType(order.status)" size="small" effect="light">
                  {{ getStatusText(order.status) }}
                </el-tag>
              </div>
            </div>
          </div>

          <div class="info-card">
            <h3 class="info-card__title">
              <el-icon :size="18"><Wallet /></el-icon>
              价格明细
            </h3>
            <div class="price-rows">
              <div class="price-row">
                <span>商品总计</span>
                <span>¥{{ Number(order.total_amount || 0).toFixed(2) }}</span>
              </div>
              <div class="price-row">
                <span>运费</span>
                <span class="text-success">免运费</span>
              </div>
              <div class="price-row price-row--total">
                <span>实付金额</span>
                <span class="price-final">¥{{ Number(order.total_amount || 0).toFixed(2) }}</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { getAdminOrderDetail, adminShipOrder } from '@/api/admin'
import { ArrowLeft, Document, Goods, Location, Wallet, PictureFilled } from '@element-plus/icons-vue'

const route = useRoute()
const router = useRouter()
const order = ref(null)
const loading = ref(true)
const shipping = ref(false)

const statusConfig = {
  0: { key: 'pending', text: '待付款', type: 'warning' },
  1: { key: 'paid', text: '已付款', type: '', desc: '待发货' },
  2: { key: 'shipped', text: '已发货', type: 'info' },
  3: { key: 'completed', text: '已完成', type: 'success' },
  4: { key: 'cancelled', text: '已取消', type: 'danger' }
}

function getStatusKey(s) {
  return statusConfig[s]?.key || 'pending'
}

function getStatusText(s) {
  return statusConfig[s]?.text || '-'
}

function getStatusType(s) {
  return statusConfig[s]?.type || 'info'
}

function formatDate(val) {
  if (!val) return '-'
  return new Date(val).toLocaleString('zh-CN')
}

onMounted(() => loadOrder())

async function loadOrder() {
  loading.value = true
  try {
    const res = await getAdminOrderDetail(route.params.id)
    order.value = res
  } catch (e) {
    console.error(e)
    order.value = null
  } finally {
    loading.value = false
  }
}

async function handleShip() {
  shipping.value = true
  try {
    await adminShipOrder(order.value.id)
    ElMessage.success('发货成功')
    await loadOrder()
  } catch (e) {
    console.error(e)
  } finally {
    shipping.value = false
  }
}
</script>

<style scoped lang="scss">
.order-detail-page {
  .page-header {
    margin-bottom: var(--space-5);
    animation: fadeIn 0.4s var(--ease-out);
  }

  .back-btn {
    font-size: var(--text-base);
    font-weight: var(--font-medium);
    color: var(--color-text-primary);
    transition: color var(--duration-fast) var(--ease-default);

    &:hover {
      color: var(--color-primary);
    }
  }

  .detail-skeleton .skeleton-block {
    background: var(--color-bg-elevated);
    border-radius: var(--radius-xl);
    padding: var(--space-6);
    border: 1px solid var(--color-border-light);
  }

  .empty-state {
    text-align: center;
    padding: var(--space-16);
    background: var(--color-bg-elevated);
    border-radius: var(--radius-xl);
    border: 1px solid var(--color-border-light);

    p {
      margin-bottom: var(--space-4);
      color: var(--color-text-tertiary);
    }

    .el-button--primary {
      font-size: var(--text-base);
      font-weight: var(--font-semibold);
      padding: 12px 24px;
    }
  }

  .ship-btn {
    min-width: 120px;
    height: 44px;
    font-size: var(--text-base) !important;
    font-weight: var(--font-bold) !important;
    color: #fff !important;
    background-color: var(--color-primary-dark) !important;
    border-color: var(--color-primary-dark) !important;
    box-shadow: var(--shadow-sm);

    &:hover {
      background-color: var(--color-primary-darker) !important;
      border-color: var(--color-primary-darker) !important;
      color: #fff !important;
    }
  }

  .detail-content {
    animation: fadeIn 0.5s var(--ease-out);

    .status-banner {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: var(--space-5) var(--space-6);
      border-radius: var(--radius-xl);
      margin-bottom: var(--space-5);
      border: 1px solid var(--color-border-light);
      transition: all var(--duration-normal) var(--ease-default);

      &--pending {
        background: linear-gradient(135deg, rgba(232, 168, 124, 0.12) 0%, rgba(232, 168, 124, 0.04) 100%);
        border-color: rgba(232, 168, 124, 0.2);
      }
      &--paid {
        background: linear-gradient(135deg, rgba(212, 114, 106, 0.1) 0%, rgba(212, 114, 106, 0.03) 100%);
        border-color: rgba(212, 114, 106, 0.15);
      }
      &--shipped {
        background: linear-gradient(135deg, rgba(107, 155, 210, 0.1) 0%, rgba(107, 155, 210, 0.03) 100%);
        border-color: rgba(107, 155, 210, 0.15);
      }
      &--completed {
        background: linear-gradient(135deg, rgba(91, 140, 90, 0.1) 0%, rgba(91, 140, 90, 0.03) 100%);
        border-color: rgba(91, 140, 90, 0.15);
      }
      &--cancelled {
        background: linear-gradient(135deg, rgba(220, 68, 70, 0.08) 0%, rgba(220, 68, 70, 0.02) 100%);
        border-color: rgba(220, 68, 70, 0.12);
      }
    }

    .status-banner__left {
      display: flex;
      align-items: center;
      gap: var(--space-4);
      color: var(--color-text-primary);
    }

    .status-text {
      font-family: var(--font-heading);
      font-size: var(--text-xl);
      font-weight: var(--font-bold);
      margin-bottom: var(--space-1);
    }

    .status-desc {
      font-size: var(--text-sm);
      color: var(--color-text-tertiary);
    }

    .detail-grid {
      display: grid;
      grid-template-columns: 1fr 360px;
      gap: var(--space-6);
    }

    .info-card {
      background: var(--color-bg-elevated);
      border-radius: var(--radius-xl);
      padding: var(--space-6);
      margin-bottom: var(--space-5);
      border: 1px solid var(--color-border-light);
      box-shadow: var(--shadow-sm);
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

    .items-list {
      display: flex;
      flex-direction: column;
      gap: var(--space-3);
    }

    .item-row {
      display: flex;
      align-items: center;
      gap: var(--space-3);
      padding: var(--space-3) 0;
      border-bottom: 1px dashed var(--color-border-light);

      &:last-child {
        border-bottom: none;
      }
    }

    .item-row__image {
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
        color: var(--color-neutral-300);
      }
    }

    .item-row__info {
      flex: 1;
      min-width: 0;
    }

    .item-row__name {
      display: block;
      font-size: var(--text-sm);
      font-weight: var(--font-medium);
      color: var(--color-text-primary);
      margin-bottom: var(--space-1);
    }

    .item-row__unit {
      font-size: var(--text-xs);
      color: var(--color-text-tertiary);
    }

    .item-row__subtotal {
      font-weight: var(--font-semibold);
      color: var(--color-text-primary);
    }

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
      font-size: var(--text-sm);
      color: var(--color-text-tertiary);
      min-width: 70px;
    }

    .info-value {
      font-size: var(--text-sm);
      color: var(--color-text-primary);
      word-break: break-all;

      &--mono {
        font-family: monospace;
        font-size: var(--text-xs);
      }
    }

    .price-rows {
      display: flex;
      flex-direction: column;
      gap: var(--space-2);
    }

    .price-row {
      display: flex;
      justify-content: space-between;
      font-size: var(--text-sm);
      color: var(--color-text-secondary);

      &--total {
        padding-top: var(--space-3);
        margin-top: var(--space-2);
        border-top: 1px dashed var(--color-border);
      }
    }

    .text-success {
      color: var(--color-secondary);
    }

    .price-final {
      font-size: var(--text-xl);
      font-weight: var(--font-bold);
      color: var(--color-primary);
    }
  }

  @media (max-width: 1024px) {
    .detail-content .detail-grid {
      grid-template-columns: 1fr;
    }
  }
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(12px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>
