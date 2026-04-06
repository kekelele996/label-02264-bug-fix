<template>
  <div class="search-page container">
    <!-- Search Header -->
    <div class="search-header">
      <h1 class="search-header__title">探索鲜花</h1>
      <div class="search-bar">
        <el-input
          v-model="keyword"
          placeholder="搜索你喜欢的鲜花..."
          size="large"
          :prefix-icon="Search"
          clearable
          @keyup.enter="handleSearch"
          @clear="handleSearch"
          class="search-input"
        />
        <el-button
          type="primary"
          size="large"
          :icon="Search"
          @click="handleSearch"
          class="search-btn"
        >
          搜索
        </el-button>
      </div>
    </div>

    <!-- Category Tabs -->
    <div class="category-tabs">
      <div
        class="category-tab"
        :class="{ 'category-tab--active': selectedCategory === '' }"
        @click="selectCategory('')"
      >
        全部
      </div>
      <div
        v-for="cat in categories"
        :key="cat"
        class="category-tab"
        :class="{ 'category-tab--active': selectedCategory === cat }"
        @click="selectCategory(cat)"
      >
        {{ cat }}
      </div>
    </div>

    <!-- Sort Options -->
    <div class="sort-bar">
      <span class="sort-bar__label">排序:</span>
      <div class="sort-options">
        <div
          v-for="opt in sortOptions"
          :key="opt.value"
          class="sort-option"
          :class="{ 'sort-option--active': currentSort === opt.value }"
          @click="selectSort(opt.value)"
        >
          {{ opt.label }}
          <el-icon v-if="opt.icon" :size="14"><component :is="opt.icon" /></el-icon>
        </div>
      </div>
      <div class="sort-bar__count">
        共 <span class="count-num">{{ total }}</span> 款鲜花
      </div>
    </div>

    <!-- Loading Skeletons -->
    <div v-if="loading" class="product-grid">
      <div v-for="i in 8" :key="i" class="skeleton-card">
        <el-skeleton animated>
          <template #template>
            <el-skeleton-item variant="image" style="width: 100%; aspect-ratio: 1/1;" />
            <div style="padding: 12px 16px">
              <el-skeleton-item variant="h3" style="width: 70%" />
              <el-skeleton-item variant="text" style="width: 40%; margin-top: 8px" />
            </div>
          </template>
        </el-skeleton>
      </div>
    </div>

    <!-- Product Grid -->
    <div v-else-if="flowers.length > 0" class="product-grid">
      <FlowerCard
        v-for="(flower, index) in flowers"
        :key="flower.id"
        :flower="flower"
        :delay="index * 0.06"
      />
    </div>

    <!-- Empty State -->
    <EmptyState
      v-else
      :icon="SearchIcon"
      title="未找到相关鲜花"
      description="换个关键词试试，或者浏览其他分类"
      button-text="清除筛选"
      @click="resetFilters"
    />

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
import { ref, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { getFlowers, getCategories } from '@/api/flower'
import FlowerCard from '@/components/ui/FlowerCard.vue'
import EmptyState from '@/components/ui/EmptyState.vue'
import {
  Search,
  Search as SearchIcon,
  SortDown,
  SortUp
} from '@element-plus/icons-vue'

const route = useRoute()
const router = useRouter()

const keyword = ref('')
const selectedCategory = ref('')
const currentSort = ref('')
const currentPage = ref(1)
const pageSize = ref(12)
const total = ref(0)
const flowers = ref([])
const categories = ref([])
const loading = ref(true)

const sortOptions = [
  { label: '默认', value: '', icon: null },
  { label: '价格升序', value: 'price_asc', icon: SortUp },
  { label: '价格降序', value: 'price_desc', icon: SortDown },
  { label: '销量优先', value: 'sales', icon: SortDown }
]

onMounted(async () => {
  // Initialize from query params
  keyword.value = route.query.keyword || ''
  selectedCategory.value = route.query.category || ''
  currentSort.value = route.query.sort || ''
  currentPage.value = Number(route.query.page) || 1

  await loadCategories()
  await loadFlowers()
})

// Watch route query changes
watch(() => route.query, () => {
  keyword.value = route.query.keyword || ''
  selectedCategory.value = route.query.category || ''
  currentSort.value = route.query.sort || ''
  currentPage.value = Number(route.query.page) || 1
  loadFlowers()
}, { deep: true })

async function loadCategories() {
  try {
    const res = await getCategories()
    categories.value = Array.isArray(res) ? res : (res.items || res.list || [])
  } catch (e) {
    console.error('Failed to load categories:', e)
  }
}

async function loadFlowers() {
  loading.value = true
  try {
    const params = {
      page: currentPage.value,
      page_size: pageSize.value
    }
    if (keyword.value) params.keyword = keyword.value
    if (selectedCategory.value) params.category = selectedCategory.value
    if (currentSort.value) params.sort = currentSort.value

    const res = await getFlowers(params)

    if (Array.isArray(res)) {
      flowers.value = res
      total.value = res.length
    } else {
      flowers.value = res.items || res.list || res.results || []
      total.value = res.total || res.count || flowers.value.length
    }
  } catch (e) {
    console.error('Failed to load flowers:', e)
    flowers.value = []
  } finally {
    loading.value = false
  }
}

function updateQuery() {
  const query = {}
  if (keyword.value) query.keyword = keyword.value
  if (selectedCategory.value) query.category = selectedCategory.value
  if (currentSort.value) query.sort = currentSort.value
  if (currentPage.value > 1) query.page = currentPage.value
  router.replace({ query })
}

function handleSearch() {
  currentPage.value = 1
  updateQuery()
  loadFlowers()
}

function selectCategory(cat) {
  selectedCategory.value = cat
  currentPage.value = 1
  updateQuery()
  loadFlowers()
}

function selectSort(sort) {
  currentSort.value = sort
  currentPage.value = 1
  updateQuery()
  loadFlowers()
}

function handlePageChange(page) {
  currentPage.value = page
  updateQuery()
  loadFlowers()
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

function resetFilters() {
  keyword.value = ''
  selectedCategory.value = ''
  currentSort.value = ''
  currentPage.value = 1
  updateQuery()
  loadFlowers()
}
</script>

<style scoped lang="scss">
.search-page {
  padding-top: var(--space-8);
  padding-bottom: var(--space-12);
  min-height: 60vh;
}

/* ========== Search Header ========== */
.search-header {
  margin-bottom: var(--space-6);
  animation: fadeIn 0.5s var(--ease-out);
}

.search-header__title {
  font-family: var(--font-heading);
  font-size: var(--text-3xl);
  font-weight: var(--font-bold);
  color: var(--color-text-primary);
  margin-bottom: var(--space-4);
}

.search-bar {
  display: flex;
  gap: var(--space-3);
  max-width: 600px;
}

.search-input {
  flex: 1;

  :deep(.el-input__wrapper) {
    border-radius: var(--radius-xl) !important;
    padding: 4px 16px;
  }
}

.search-btn {
  border-radius: var(--radius-xl);
  padding: 0 var(--space-6);
}

/* ========== Category Tabs ========== */
.category-tabs {
  display: flex;
  flex-wrap: wrap;
  gap: var(--space-2);
  margin-bottom: var(--space-5);
  padding-bottom: var(--space-4);
  border-bottom: 1px solid var(--color-border-light);
  animation: fadeIn 0.5s var(--ease-out) 0.1s both;
}

.category-tab {
  padding: var(--space-2) var(--space-4);
  font-size: var(--text-sm);
  font-weight: var(--font-medium);
  color: var(--color-text-secondary);
  border-radius: var(--radius-full);
  cursor: pointer;
  transition: all var(--duration-fast) var(--ease-default);
  border: 1px solid transparent;

  &:hover {
    color: var(--color-primary);
    background: rgba(212, 114, 106, 0.06);
  }

  &--active {
    color: white;
    background: var(--color-primary);
    border-color: var(--color-primary);

    &:hover {
      color: white;
      background: var(--color-primary-dark);
    }
  }
}

/* ========== Sort Bar ========== */
.sort-bar {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  margin-bottom: var(--space-6);
  animation: fadeIn 0.5s var(--ease-out) 0.2s both;
}

.sort-bar__label {
  font-size: var(--text-sm);
  color: var(--color-text-tertiary);
  flex-shrink: 0;
}

.sort-options {
  display: flex;
  gap: var(--space-1);
}

.sort-option {
  display: flex;
  align-items: center;
  gap: 4px;
  padding: var(--space-1) var(--space-3);
  font-size: var(--text-sm);
  color: var(--color-text-secondary);
  border-radius: var(--radius-md);
  cursor: pointer;
  transition: all var(--duration-fast) var(--ease-default);

  &:hover {
    color: var(--color-primary);
    background: rgba(212, 114, 106, 0.06);
  }

  &--active {
    color: var(--color-primary);
    font-weight: var(--font-medium);
    background: rgba(212, 114, 106, 0.08);
  }
}

.sort-bar__count {
  margin-left: auto;
  font-size: var(--text-sm);
  color: var(--color-text-tertiary);

  .count-num {
    font-weight: var(--font-semibold);
    color: var(--color-primary);
  }
}

/* ========== Product Grid ========== */
.product-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: var(--space-4);
}

/* ========== Skeleton ========== */
.skeleton-card {
  background: var(--color-bg-elevated);
  border-radius: var(--radius-lg);
  overflow: hidden;
  border: 1px solid var(--color-border-light);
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

/* ========== Responsive ========== */
@media (max-width: 1024px) {
  .product-grid {
    grid-template-columns: repeat(3, 1fr);
  }
}

@media (max-width: 768px) {
  .product-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: var(--space-3);
  }

  .search-bar {
    max-width: 100%;
  }

  .sort-bar {
    flex-wrap: wrap;
  }

  .sort-bar__count {
    width: 100%;
    margin-left: 0;
    margin-top: var(--space-1);
  }
}
</style>
