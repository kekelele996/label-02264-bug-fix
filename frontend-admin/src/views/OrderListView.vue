<template>
  <div class="order-list-page">
    <div class="page-card">
      <div class="card-header">
        <h2>订单列表</h2>
        <el-select
          v-model="statusFilter"
          placeholder="订单状态"
          clearable
          class="status-select"
          @change="loadOrders"
        >
          <el-option label="全部" :value="null" />
          <el-option label="待付款" :value="0" />
          <el-option label="已付款" :value="1" />
          <el-option label="已发货" :value="2" />
          <el-option label="已完成" :value="3" />
          <el-option label="已取消" :value="4" />
        </el-select>
      </div>

      <el-table v-loading="loading" :data="orders" stripe class="order-table">
        <el-table-column prop="order_no" label="订单号" width="180" />
        <el-table-column prop="user_id" label="用户ID" width="80" />
        <el-table-column prop="receiver_name" label="收件人" width="100" />
        <el-table-column prop="receiver_phone" label="手机号" width="120" />
        <el-table-column prop="total_amount" label="金额" width="100">
          <template #default="{ row }">
            <span class="price-cell">¥{{ Number(row.total_amount).toFixed(2) }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)" size="small" effect="light">
              {{ getStatusText(row.status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="下单时间" width="180">
          <template #default="{ row }">
            {{ formatDate(row.created_at) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" fixed="right" width="200">
          <template #default="{ row }">
            <div class="action-btns">
              <el-button type="default" size="small" class="action-btn detail-btn" @click="goToDetail(row)">
                查看详情
              </el-button>
              <el-button
                v-if="row.status === 1"
                type="primary"
                size="small"
                class="action-btn ship-btn"
                :loading="shippingId === row.id"
                @click.stop="handleShip(row)"
              >
                发货
              </el-button>
            </div>
          </template>
        </el-table-column>
      </el-table>

      <div class="pagination-wrap">
        <el-pagination
          v-model:current-page="page"
          :page-size="pageSize"
          :total="total"
          layout="total, prev, pager, next"
          background
          @current-change="loadOrders"
        />
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { getAdminOrders, adminShipOrder } from '@/api/admin'

const router = useRouter()
const loading = ref(false)
const orders = ref([])
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)
const statusFilter = ref(null)
const shippingId = ref(null)

const statusMap = {
  0: { text: '待付款', type: 'warning' },
  1: { text: '已付款', type: '' },
  2: { text: '已发货', type: 'info' },
  3: { text: '已完成', type: 'success' },
  4: { text: '已取消', type: 'danger' }
}

function getStatusText(s) {
  return statusMap[s]?.text || '-'
}

function getStatusType(s) {
  return statusMap[s]?.type || 'info'
}

function formatDate(val) {
  if (!val) return '-'
  const d = new Date(val)
  return d.toLocaleString('zh-CN')
}

onMounted(() => loadOrders())

function goToDetail(row) {
  router.push(`/orders/${row.id}`)
}

async function loadOrders() {
  loading.value = true
  try {
    const res = await getAdminOrders({
      page: page.value,
      page_size: pageSize.value,
      status: statusFilter.value ?? undefined
    })
    orders.value = res.list || []
    total.value = res.total || 0
  } catch (e) {
    console.error(e)
  } finally {
    loading.value = false
  }
}

async function handleShip(row) {
  shippingId.value = row.id
  try {
    await adminShipOrder(row.id)
    ElMessage.success('发货成功')
    await loadOrders()
  } catch (e) {
    console.error(e)
  } finally {
    shippingId.value = null
  }
}
</script>

<style scoped lang="scss">
.order-list-page {
  .page-card {
    background: var(--color-bg-elevated);
    border-radius: var(--radius-xl);
    padding: var(--space-6);
    border: 1px solid var(--color-border-light);
    box-shadow: var(--shadow-sm);
    animation: fadeIn 0.4s var(--ease-out);
  }

  .card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: var(--space-5);

    h2 {
      font-family: var(--font-heading);
      font-size: var(--text-xl);
      font-weight: var(--font-semibold);
      color: var(--color-text-primary);
    }

    .status-select {
      width: 140px;
    }
  }

  .order-table {
    border-radius: var(--radius-lg);
    overflow: hidden;

    :deep(.el-table__header th) {
      background: var(--color-bg-sunken) !important;
      color: var(--color-text-secondary);
      font-weight: var(--font-semibold);
    }
  }

  .price-cell {
    font-weight: var(--font-semibold);
    color: var(--color-primary);
  }

  .pagination-wrap {
    margin-top: var(--space-5);
    display: flex;
    justify-content: flex-end;
  }

  .action-btns {
    display: flex;
    flex-direction: row;
    align-items: center;
    gap: var(--space-3);
  }

  .action-btn {
    width: 88px;
    height: 32px;
    padding: 0;
    font-size: var(--text-sm) !important;
    font-weight: var(--font-medium) !important;
  }

  .detail-btn {
    color: var(--color-primary-dark);
    border-color: var(--color-primary-light);
    background: rgba(212, 114, 106, 0.08);

    &:hover {
      color: #fff;
      background: var(--color-primary);
      border-color: var(--color-primary);
    }
  }

  .ship-btn {
    font-weight: var(--font-semibold) !important;
  }
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(12px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>
