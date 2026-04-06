<template>
  <div class="flower-list-page">
    <div class="page-card">
      <div class="card-header">
        <h2>商品管理</h2>
        <div class="header-actions">
          <el-input
            v-model="keyword"
            placeholder="搜索商品名"
            clearable
            class="search-input"
            @keyup.enter="loadFlowers"
          />
          <el-select
            v-model="statusFilter"
            placeholder="上架状态"
            clearable
            class="status-select"
            @change="loadFlowers"
          >
            <el-option label="全部" :value="null" />
            <el-option label="已上架" :value="1" />
            <el-option label="已下架" :value="0" />
          </el-select>
          <el-button type="primary" @click="loadFlowers">查询</el-button>
        </div>
      </div>

      <el-table v-loading="loading" :data="flowers" stripe class="flower-table">
        <el-table-column label="图片" width="80">
          <template #default="{ row }">
            <div class="thumb-wrap">
              <el-image
                :src="row.image || '/placeholder-flower.png'"
                fit="cover"
              >
                <template #error>
                  <div class="img-error">
                    <el-icon><PictureFilled /></el-icon>
                  </div>
                </template>
              </el-image>
            </div>
          </template>
        </el-table-column>
        <el-table-column prop="name" label="商品名称" min-width="140" />
        <el-table-column prop="category" label="分类" width="100" />
        <el-table-column prop="price" label="价格" width="90">
          <template #default="{ row }">
            <span class="price-cell">¥{{ Number(row.price).toFixed(2) }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="stock" label="库存" width="80" />
        <el-table-column prop="sales" label="销量" width="80" />
        <el-table-column prop="status" label="状态" width="90">
          <template #default="{ row }">
            <el-tag :type="row.status === 1 ? 'success' : 'info'" size="small" effect="light">
              {{ row.status === 1 ? '已上架' : '已下架' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" fixed="right" width="120">
          <template #default="{ row }">
            <el-button
              v-if="row.status === 1"
              type="warning"
              size="small"
              plain
              :loading="toggleId === row.id"
              @click="handleToggleStatus(row, 0)"
            >
              下架
            </el-button>
            <el-button
              v-else
              type="success"
              size="small"
              :loading="toggleId === row.id"
              @click="handleToggleStatus(row, 1)"
            >
              上架
            </el-button>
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
          @current-change="loadFlowers"
        />
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { getAdminFlowers, updateFlowerStatus } from '@/api/admin'
import { PictureFilled } from '@element-plus/icons-vue'

const loading = ref(false)
const flowers = ref([])
const page = ref(1)
const pageSize = ref(12)
const total = ref(0)
const keyword = ref('')
const statusFilter = ref(null)
const toggleId = ref(null)

onMounted(() => loadFlowers())

async function loadFlowers() {
  loading.value = true
  try {
    const res = await getAdminFlowers({
      page: page.value,
      page_size: pageSize.value,
      keyword: keyword.value || undefined,
      status: statusFilter.value ?? undefined
    })
    flowers.value = res.list || []
    total.value = res.total || 0
  } catch (e) {
    console.error(e)
  } finally {
    loading.value = false
  }
}

async function handleToggleStatus(row, newStatus) {
  toggleId.value = row.id
  try {
    await updateFlowerStatus(row.id, newStatus)
    ElMessage.success(newStatus === 1 ? '已上架' : '已下架')
    await loadFlowers()
  } catch (e) {
    console.error(e)
  } finally {
    toggleId.value = null
  }
}
</script>

<style scoped lang="scss">
.flower-list-page {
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
    flex-wrap: wrap;
    gap: var(--space-3);

    h2 {
      font-family: var(--font-heading);
      font-size: var(--text-xl);
      font-weight: var(--font-semibold);
      color: var(--color-text-primary);
    }

    .header-actions {
      display: flex;
      align-items: center;
      gap: var(--space-3);
    }

    .search-input {
      width: 200px;
    }

    .status-select {
      width: 120px;
    }
  }

  .thumb-wrap {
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

  .flower-table {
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
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(12px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>
