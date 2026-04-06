<template>
  <div class="orders-page container">
    <!-- Page Header -->
    <div class="page-header">
      <h1 class="page-title">我的订单</h1>
    </div>

    <!-- Loading State -->
    <div v-if="loading" class="orders-loading">
      <div v-for="i in 3" :key="i" class="order-skeleton">
        <el-skeleton animated>
          <template #template>
            <div style="padding: 20px">
              <div style="display: flex; justify-content: space-between; margin-bottom: 16px">
                <el-skeleton-item variant="text" style="width: 200px" />
                <el-skeleton-item variant="text" style="width: 80px" />
              </div>
              <el-skeleton-item variant="text" style="width: 60%" />
              <div style="display: flex; justify-content: space-between; margin-top: 16px">
                <el-skeleton-item variant="text" style="width: 120px" />
                <el-skeleton-item variant="text" style="width: 100px" />
              </div>
            </div>
          </template>
        </el-skeleton>
      </div>
    </div>

    <!-- Empty State -->
    <EmptyState
      v-else-if="orders.length === 0"
      :icon="DocumentIcon"
      title="暂无订单"
      description="快去选购心仪的鲜花吧"
      button-text="去逛逛"
      button-link="/search"
    />

    <!-- Order List -->
    <div v-else class="order-list">
      <div
        v-for="(order, index) in orders"
        :key="order.id"
        class="order-card"
        :style="{ animationDelay: `${index * 0.08}s` }"
        @click="goToDetail(order)"
      >
        <!-- Order Header -->
        <div class="order-card__header">
          <div class="order-no">
            <el-icon :size="16" color="var(--color-text-tertiary)"><Document /></el-icon>
            <span>{{ order.order_no || `#${order.id}` }}</span>
          </div>
          <el-tag
            :type="getStatusType(order.status)"
            size="small"
            effect="light"
          >
            {{ getStatusText(order.status) }}
          </el-tag>
        </div>

        <!-- Order Body -->
        <div class="order-card__body">
          <div class="order-items-preview">
            <div
              v-for="item in (order.items || []).slice(0, 3)"
              :key="item.id"
              class="preview-image"
            >
              <el-image
                :src="item.image_url || item.flower_image || '/placeholder-flower.png'"
                fit="cover"
              >
                <template #error>
                  <div class="img-error">
                    <el-icon :size="16"><PictureFilled /></el-icon>
                  </div>
                </template>
              </el-image>
            </div>
            <div v-if="(order.items || []).length > 3" class="preview-more">
              +{{ (order.items || []).length - 3 }}
            </div>
          </div>

          <div class="order-summary">
            <span class="order-count">共 {{ order.total_count || (order.items || []).length }} 件</span>
          </div>
        </div>

        <!-- Order Footer -->
        <div class="order-card__footer">
          <span class="order-date">
            <el-icon :size="14"><Clock /></el-icon>
            {{ formatDate(order.created_at || order.create_time) }}
          </span>
          <span class="order-total">
            合计: <em>¥{{ Number(order.total_amount || order.total_price || 0).toFixed(2) }}</em>
          </span>
        </div>

        <!-- Hover Arrow -->
        <div class="order-card__arrow">
          <el-icon :size="16"><ArrowRight /></el-icon>
        </div>
      </div>
    </div>

    <!-- Pagination -->
    <div v-if="total > pageSize" class="pagination-wrap">
      <el-pagination
        v-model:current-page="currentPage"
        :page-size="pageSize"
        :total="total"
        layout="prev, pager, next"
        background
        @current-change="handlePageChange"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { getOrders } from '@/api/order'
import { formatDate } from '@/utils'
import EmptyState from '@/components/ui/EmptyState.vue'
import {
  Document,
  Document as DocumentIcon,
  Clock,
  ArrowRight,
  PictureFilled
} from '@element-plus/icons-vue'

const router = useRouter()

const orders = ref([])
const loading = ref(true)
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(0)

const statusMap = {
  0: { text: '待付款', type: 'warning' },
  1: { text: '已付款', type: '' },
  2: { text: '已发货', type: 'info' },
  3: { text: '已完成', type: 'success' },
  4: { text: '已取消', type: 'danger' }
}

function getStatusText(status) {
  return statusMap[status]?.text || `状态${status}` || '未知'
}

function getStatusType(status) {
  return statusMap[status]?.type || 'info'
}

onMounted(() => {
  loadOrders()
})

async function loadOrders() {
  loading.value = true
  try {
    const res = await getOrders({
      page: currentPage.value,
      page_size: pageSize.value
    })

    if (Array.isArray(res)) {
      orders.value = res
      total.value = res.length
    } else {
      orders.value = res.items || res.list || res.results || []
      total.value = res.total || res.count || orders.value.length
    }
  } catch (e) {
    console.error('Failed to load orders:', e)
  } finally {
    loading.value = false
  }
}

function handlePageChange(page) {
  currentPage.value = page
  loadOrders()
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

function goToDetail(order) {
  router.push(`/orders/${order.id}`)
}
</script>

<style scoped lang="scss">
.orders-page {
  padding-top: var(--space-8);
  padding-bottom: var(--space-12);
  min-height: 60vh;
}

/* ========== Header ========== */
.page-header {
  margin-bottom: var(--space-6);
  animation: fadeIn 0.4s var(--ease-out);
}

.page-title {
  font-family: var(--font-heading);
  font-size: var(--text-3xl);
  font-weight: var(--font-bold);
  color: var(--color-text-primary);
}

/* ========== Loading ========== */
.orders-loading {
  display: flex;
  flex-direction: column;
  gap: var(--space-4);
}

.order-skeleton {
  background: var(--color-bg-elevated);
  border-radius: var(--radius-xl);
  border: 1px solid var(--color-border-light);
}

/* ========== Order List ========== */
.order-list {
  display: flex;
  flex-direction: column;
  gap: var(--space-4);
}

.order-card {
  position: relative;
  background: var(--color-bg-elevated);
  border-radius: var(--radius-xl);
  border: 1px solid var(--color-border-light);
  box-shadow: var(--shadow-sm);
  padding: var(--space-5) var(--space-6);
  cursor: pointer;
  transition: all var(--duration-normal) var(--ease-out);
  opacity: 0;
  animation: cardSlideIn 0.5s var(--ease-out) forwards;

  &:hover {
    box-shadow: var(--shadow-md);
    border-color: var(--color-primary-lighter);
    transform: translateY(-2px);

    .order-card__arrow {
      opacity: 1;
      transform: translateX(0);
    }
  }
}

@keyframes cardSlideIn {
  from { opacity: 0; transform: translateY(16px); }
  to { opacity: 1; transform: translateY(0); }
}

/* Order Header */
.order-card__header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--space-3);
}

.order-no {
  display: flex;
  align-items: center;
  gap: var(--space-1);
  font-size: var(--text-sm);
  font-weight: var(--font-medium);
  color: var(--color-text-secondary);
  font-family: var(--font-mono);
}

/* Order Body */
.order-card__body {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: var(--space-3);
  padding-bottom: var(--space-3);
  border-bottom: 1px solid var(--color-border-light);
}

.order-items-preview {
  display: flex;
  gap: var(--space-2);
}

.preview-image {
  width: 56px;
  height: 56px;
  border-radius: var(--radius-md);
  overflow: hidden;
  background: var(--color-bg-sunken);
  border: 1px solid var(--color-border-light);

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

.preview-more {
  width: 56px;
  height: 56px;
  border-radius: var(--radius-md);
  background: var(--color-bg-sunken);
  border: 1px solid var(--color-border-light);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: var(--text-xs);
  color: var(--color-text-tertiary);
  font-weight: var(--font-medium);
}

.order-count {
  font-size: var(--text-sm);
  color: var(--color-text-tertiary);
}

/* Order Footer */
.order-card__footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.order-date {
  display: flex;
  align-items: center;
  gap: var(--space-1);
  font-size: var(--text-xs);
  color: var(--color-text-tertiary);
}

.order-total {
  font-size: var(--text-sm);
  color: var(--color-text-secondary);

  em {
    font-style: normal;
    font-family: var(--font-heading);
    font-size: var(--text-lg);
    font-weight: var(--font-bold);
    color: var(--color-primary);
  }
}

/* Arrow */
.order-card__arrow {
  position: absolute;
  right: var(--space-5);
  top: 50%;
  transform: translate(4px, -50%);
  color: var(--color-text-disabled);
  opacity: 0;
  transition: all var(--duration-fast) var(--ease-out);
}

/* ========== Pagination ========== */
.pagination-wrap {
  display: flex;
  justify-content: center;
  margin-top: var(--space-10);
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(12px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>
