<template>
  <div class="cart-page container">
    <!-- Page Header -->
    <div class="page-header">
      <h1 class="page-title">我的购物车</h1>
      <span v-if="cartStore.cartItems.length > 0" class="item-count">
        共 {{ cartStore.cartItems.length }} 件商品
      </span>
    </div>

    <!-- Loading State -->
    <div v-if="cartStore.loading" class="cart-loading">
      <el-skeleton animated v-for="i in 3" :key="i">
        <template #template>
          <div class="cart-skeleton-row">
            <el-skeleton-item variant="image" style="width: 100px; height: 100px; border-radius: 8px;" />
            <div style="flex: 1; padding: 0 16px">
              <el-skeleton-item variant="h3" style="width: 60%" />
              <el-skeleton-item variant="text" style="width: 30%; margin-top: 12px" />
            </div>
            <el-skeleton-item variant="text" style="width: 80px" />
          </div>
        </template>
      </el-skeleton>
    </div>

    <!-- Empty Cart -->
    <EmptyState
      v-else-if="cartStore.cartItems.length === 0"
      :icon="ShoppingCartIcon"
      title="购物车是空的"
      description="快去挑选心仪的鲜花吧"
      button-text="去逛逛"
      button-link="/search"
    />

    <!-- Cart Content -->
    <div v-else class="cart-content">
      <!-- Select All -->
      <div class="cart-toolbar">
        <el-checkbox
          v-model="selectAll"
          :indeterminate="isIndeterminate"
          @change="handleSelectAll"
        >
          全选
        </el-checkbox>
        <el-button
          v-if="selectedItems.length > 0"
          type="danger"
          text
          size="small"
          @click="handleBatchRemove"
        >
          <el-icon><Delete /></el-icon>
          删除选中 ({{ selectedItems.length }})
        </el-button>
      </div>

      <!-- Cart Items -->
      <div class="cart-list">
        <div
          v-for="(item, index) in cartStore.cartItems"
          :key="item.id"
          class="cart-item"
          :style="{ animationDelay: `${index * 0.06}s` }"
        >
          <el-checkbox
            v-model="item._selected"
            @change="handleItemSelect"
            class="cart-item__checkbox"
          />

          <!-- Flower Image -->
          <div class="cart-item__image" @click="goToFlower(item)">
            <el-image
              :src="item.image_url || item.flower_image || '/placeholder-flower.png'"
              fit="cover"
              lazy
            >
              <template #error>
                <div class="img-error">
                  <el-icon :size="24" color="var(--color-neutral-300)"><PictureFilled /></el-icon>
                </div>
              </template>
            </el-image>
          </div>

          <!-- Item Info -->
          <div class="cart-item__info">
            <h3 class="item-name" @click="goToFlower(item)">
              {{ item.name || item.flower_name || '鲜花' }}
            </h3>
            <span class="item-price">¥{{ Number(item.price || item.flower_price || 0).toFixed(2) }}</span>
          </div>

          <!-- Quantity -->
          <div class="cart-item__quantity">
            <el-input-number
              :model-value="item.quantity"
              :min="1"
              :max="item.stock || 999"
              size="default"
              @change="(val) => handleQuantityChange(item, val)"
            />
          </div>

          <!-- Subtotal -->
          <div class="cart-item__subtotal">
            ¥{{ (Number(item.price || item.flower_price || 0) * item.quantity).toFixed(2) }}
          </div>

          <!-- Delete -->
          <el-button
            type="danger"
            text
            circle
            class="cart-item__delete"
            @click="handleRemove(item)"
          >
            <el-icon :size="18"><Delete /></el-icon>
          </el-button>
        </div>
      </div>

      <!-- Bottom Bar -->
      <div class="cart-bottom">
        <div class="cart-bottom__summary">
          <div class="summary-row">
            <span class="summary-label">已选 <strong>{{ selectedCount }}</strong> 件</span>
            <span class="summary-divider"></span>
            <span class="summary-label">合计:</span>
            <span class="summary-total">¥{{ selectedTotal.toFixed(2) }}</span>
          </div>
        </div>
        <el-button
          type="primary"
          size="large"
          round
          class="checkout-btn"
          :disabled="selectedCount === 0"
          @click="goToCheckout"
        >
          去结算 ({{ selectedCount }})
        </el-button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessageBox, ElMessage } from 'element-plus'
import { useCartStore } from '@/stores/cart'
import EmptyState from '@/components/ui/EmptyState.vue'
import {
  ShoppingCart as ShoppingCartIcon,
  Delete,
  PictureFilled
} from '@element-plus/icons-vue'

const router = useRouter()
const cartStore = useCartStore()

const selectAll = ref(false)
const isIndeterminate = ref(false)

onMounted(async () => {
  await cartStore.fetchCart()
  // Initialize selection
  cartStore.cartItems.forEach(item => {
    if (item._selected === undefined) {
      item._selected = true
    }
  })
  updateSelectAllState()
})

// Selected items
const selectedItems = computed(() =>
  cartStore.cartItems.filter(item => item._selected)
)

const selectedCount = computed(() =>
  selectedItems.value.reduce((sum, item) => sum + item.quantity, 0)
)

const selectedTotal = computed(() =>
  selectedItems.value.reduce(
    (sum, item) => sum + Number(item.price || item.flower_price || 0) * item.quantity,
    0
  )
)

function updateSelectAllState() {
  const items = cartStore.cartItems
  const allSelected = items.length > 0 && items.every(i => i._selected)
  const someSelected = items.some(i => i._selected)
  selectAll.value = allSelected
  isIndeterminate.value = someSelected && !allSelected
}

function handleSelectAll(val) {
  cartStore.cartItems.forEach(item => {
    item._selected = val
  })
  isIndeterminate.value = false
}

function handleItemSelect() {
  updateSelectAllState()
}

async function handleQuantityChange(item, val) {
  if (val === null || val === undefined) return
  await cartStore.updateItem(item.id, { quantity: val })
}

async function handleRemove(item) {
  try {
    await ElMessageBox.confirm(
      `确定要将 "${item.name || item.flower_name || '此商品'}" 从购物车中移除吗?`,
      '确认删除',
      {
        confirmButtonText: '确定删除',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    await cartStore.removeItem(item.id)
  } catch {
    // cancelled
  }
}

async function handleBatchRemove() {
  const count = selectedItems.value.length
  try {
    await ElMessageBox.confirm(
      `确定要删除选中的 ${count} 件商品吗?`,
      '批量删除',
      {
        confirmButtonText: '确定删除',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    for (const item of selectedItems.value) {
      await cartStore.removeItem(item.id)
    }
    ElMessage.success('已删除选中商品')
  } catch {
    // cancelled
  }
}

function goToFlower(item) {
  const flowerId = item.flower_id || item.id
  router.push(`/flower/${flowerId}`)
}

function goToCheckout() {
  if (selectedCount.value === 0) return
  const selectedItemIds = selectedItems.value.map(item => item.id)
  router.push({
    path: '/checkout',
    query: { items: selectedItemIds.join(',') }
  })
}

// Watch for cart items changes to update selection state
watch(() => cartStore.cartItems.length, () => {
  cartStore.cartItems.forEach(item => {
    if (item._selected === undefined) {
      item._selected = true
    }
  })
  updateSelectAllState()
})
</script>

<style scoped lang="scss">
.cart-page {
  padding-top: var(--space-8);
  padding-bottom: var(--space-20);
  min-height: 60vh;
}

/* ========== Page Header ========== */
.page-header {
  display: flex;
  align-items: baseline;
  gap: var(--space-3);
  margin-bottom: var(--space-6);
  animation: fadeIn 0.4s var(--ease-out);
}

.page-title {
  font-family: var(--font-heading);
  font-size: var(--text-3xl);
  font-weight: var(--font-bold);
  color: var(--color-text-primary);
}

.item-count {
  font-size: var(--text-sm);
  color: var(--color-text-tertiary);
}

/* ========== Loading ========== */
.cart-loading {
  display: flex;
  flex-direction: column;
  gap: var(--space-4);
}

.cart-skeleton-row {
  display: flex;
  align-items: center;
  padding: var(--space-4);
  background: var(--color-bg-elevated);
  border-radius: var(--radius-lg);
}

/* ========== Toolbar ========== */
.cart-toolbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: var(--space-3) var(--space-4);
  background: var(--color-bg-elevated);
  border-radius: var(--radius-lg) var(--radius-lg) 0 0;
  border: 1px solid var(--color-border-light);
  border-bottom: none;
}

/* ========== Cart Items ========== */
.cart-list {
  display: flex;
  flex-direction: column;
}

.cart-item {
  display: flex;
  align-items: center;
  gap: var(--space-4);
  padding: var(--space-4);
  background: var(--color-bg-elevated);
  border: 1px solid var(--color-border-light);
  border-top: none;
  transition: background var(--duration-fast) var(--ease-default);
  opacity: 0;
  animation: slideIn 0.4s var(--ease-out) forwards;

  &:last-child {
    border-radius: 0 0 var(--radius-lg) var(--radius-lg);
  }

  &:hover {
    background: var(--color-bg-sunken);
  }
}

@keyframes slideIn {
  from { opacity: 0; transform: translateX(-12px); }
  to { opacity: 1; transform: translateX(0); }
}

.cart-item__checkbox {
  flex-shrink: 0;
}

.cart-item__image {
  flex-shrink: 0;
  width: 100px;
  height: 100px;
  border-radius: var(--radius-md);
  overflow: hidden;
  cursor: pointer;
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
    background: var(--color-bg-sunken);
  }
}

.cart-item__info {
  flex: 1;
  min-width: 0;
}

.item-name {
  font-family: var(--font-heading);
  font-size: var(--text-base);
  font-weight: var(--font-semibold);
  color: var(--color-text-primary);
  cursor: pointer;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  margin-bottom: var(--space-2);
  transition: color var(--duration-fast) var(--ease-default);

  &:hover {
    color: var(--color-primary);
  }
}

.item-price {
  font-size: var(--text-sm);
  color: var(--color-text-tertiary);
}

.cart-item__quantity {
  flex-shrink: 0;
}

.cart-item__subtotal {
  flex-shrink: 0;
  width: 100px;
  text-align: right;
  font-family: var(--font-heading);
  font-size: var(--text-lg);
  font-weight: var(--font-bold);
  color: var(--color-primary);
}

.cart-item__delete {
  flex-shrink: 0;
  opacity: 0.5;
  transition: opacity var(--duration-fast) var(--ease-default);

  &:hover {
    opacity: 1;
  }
}

/* ========== Bottom Bar ========== */
.cart-bottom {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  z-index: var(--z-sticky);
  display: flex;
  align-items: center;
  justify-content: flex-end;
  gap: var(--space-6);
  padding: var(--space-4) var(--space-6);
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-top: 1px solid var(--color-border-light);
  box-shadow: 0 -4px 12px rgba(0, 0, 0, 0.04);
}

.cart-bottom__summary {
  text-align: right;
}

.summary-row {
  display: flex;
  align-items: baseline;
  gap: var(--space-3);
}

.summary-label {
  font-size: var(--text-sm);
  color: var(--color-text-secondary);

  strong {
    color: var(--color-primary);
    font-weight: var(--font-bold);
  }
}

.summary-divider {
  width: 1px;
  height: 16px;
  background: var(--color-border);
}

.summary-total {
  font-family: var(--font-heading);
  font-size: var(--text-2xl);
  font-weight: var(--font-bold);
  color: var(--color-primary);
}

.checkout-btn {
  height: 48px;
  padding: 0 var(--space-8);
  font-size: var(--text-base);
  font-weight: var(--font-semibold);
  letter-spacing: var(--tracking-wide);
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(12px); }
  to { opacity: 1; transform: translateY(0); }
}

/* ========== Responsive ========== */
@media (max-width: 768px) {
  .cart-item {
    flex-wrap: wrap;
    gap: var(--space-3);
  }

  .cart-item__image {
    width: 80px;
    height: 80px;
  }

  .cart-item__subtotal {
    width: auto;
  }

  .cart-item__quantity {
    order: 5;
    width: 100%;
    padding-left: calc(80px + var(--space-3) + 24px);
  }

  .cart-bottom {
    flex-direction: column;
    gap: var(--space-3);
    padding: var(--space-3) var(--space-4);
  }

  .checkout-btn {
    width: 100%;
  }
}
</style>
