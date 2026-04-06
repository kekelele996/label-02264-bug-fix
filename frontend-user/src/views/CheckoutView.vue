<template>
  <div class="checkout-page">
    <div class="checkout-inner container">
      <!-- Header -->
      <div class="checkout-header">
        <el-button text @click="$router.back()" class="back-btn">
          <el-icon :size="18"><ArrowLeft /></el-icon>
          返回
        </el-button>
        <h1 class="checkout-title">确认订单</h1>
      </div>

      <div class="checkout-layout">
        <!-- Left: Form + Items -->
        <div class="checkout-main">
          <!-- Order Items -->
          <div class="section-card">
            <h2 class="section-card__title">
              <el-icon :size="20"><Goods /></el-icon>
              订单商品
            </h2>
            <div class="order-items">
              <div v-for="item in cartItems" :key="item.id" class="order-item">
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

          <!-- Receiver Info -->
          <div class="section-card">
            <h2 class="section-card__title">
              <el-icon :size="20"><Location /></el-icon>
              收货信息
            </h2>
            <el-form
              ref="formRef"
              :model="receiverForm"
              :rules="formRules"
              label-width="80px"
              label-position="left"
              class="receiver-form"
            >
              <el-form-item label="收件人" prop="receiver_name">
                <el-input
                  v-model="receiverForm.receiver_name"
                  placeholder="请输入收件人姓名"
                  :prefix-icon="User"
                  clearable
                />
              </el-form-item>
              <el-form-item label="手机号" prop="receiver_phone">
                <el-input
                  v-model="receiverForm.receiver_phone"
                  placeholder="请输入手机号"
                  :prefix-icon="Phone"
                  clearable
                />
              </el-form-item>
              <el-form-item label="收货地址" prop="receiver_address">
                <el-input
                  v-model="receiverForm.receiver_address"
                  type="textarea"
                  :rows="3"
                  placeholder="请输入详细收货地址"
                />
              </el-form-item>
              <el-form-item label="备注" prop="remark">
                <el-input
                  v-model="receiverForm.remark"
                  type="textarea"
                  :rows="2"
                  placeholder="如有特殊要求请填写（选填）"
                />
              </el-form-item>
            </el-form>
          </div>
        </div>

        <!-- Right: Summary -->
        <div class="checkout-sidebar">
          <div class="summary-card">
            <h3 class="summary-card__title">订单摘要</h3>

            <div class="summary-rows">
              <div class="summary-row">
                <span class="summary-label">商品总数</span>
                <span class="summary-value">{{ totalCount }} 件</span>
              </div>
              <div class="summary-row">
                <span class="summary-label">商品小计</span>
                <span class="summary-value">¥{{ subtotal.toFixed(2) }}</span>
              </div>
              <div class="summary-row">
                <span class="summary-label">运费</span>
                <span class="summary-value summary-value--free">免运费</span>
              </div>
            </div>

            <div class="summary-total">
              <span class="total-label">应付总计</span>
              <span class="total-value">¥{{ subtotal.toFixed(2) }}</span>
            </div>

            <el-button
              type="primary"
              size="large"
              class="submit-btn"
              :loading="submitting"
              :disabled="cartItems.length === 0"
              @click="handleSubmitOrder"
            >
              {{ submitting ? '提交中...' : '提交订单' }}
            </el-button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'
import { createOrder } from '@/api/order'
import { useCartStore } from '@/stores/cart'
import {
  ArrowLeft,
  Goods,
  Location,
  User,
  Phone,
  PictureFilled
} from '@element-plus/icons-vue'

const router = useRouter()
const route = useRoute()
const cartStore = useCartStore()

const formRef = ref(null)
const submitting = ref(false)

const receiverForm = reactive({
  receiver_name: '',
  receiver_phone: '',
  receiver_address: '',
  remark: ''
})

const validatePhone = (rule, value, callback) => {
  if (!value) {
    callback(new Error('请输入手机号'))
    return
  }
  const phoneReg = /^1[3-9]\d{9}$/
  if (!phoneReg.test(value)) {
    callback(new Error('请输入有效的手机号码'))
  } else {
    callback()
  }
}

const formRules = reactive({
  receiver_name: [
    { required: true, message: '请输入收件人姓名', trigger: 'blur' },
    { min: 2, max: 20, message: '姓名长度为 2-20 个字符', trigger: 'blur' }
  ],
  receiver_phone: [
    { required: true, validator: validatePhone, trigger: 'blur' }
  ],
  receiver_address: [
    { required: true, message: '请输入收货地址', trigger: 'blur' },
    { min: 5, max: 200, message: '地址长度为 5-200 个字符', trigger: 'blur' }
  ]
})

// Get selected item IDs from route query
const selectedItemIds = computed(() => {
  const itemsQuery = route.query.items
  if (!itemsQuery) return []
  return itemsQuery.split(',').map(id => Number(id)).filter(id => !isNaN(id))
})

// Filter cart items to only show selected ones
const cartItems = computed(() => {
  const allItems = cartStore.cartItems
  const ids = selectedItemIds.value
  
  if (ids.length === 0) {
    return allItems
  }
  
  return allItems.filter(item => ids.includes(item.id))
})

const totalCount = computed(() =>
  cartItems.value.reduce((sum, item) => sum + item.quantity, 0)
)

const subtotal = computed(() =>
  cartItems.value.reduce(
    (sum, item) => sum + Number(item.price || item.flower_price || 0) * item.quantity,
    0
  )
)

onMounted(() => {
  if (cartStore.cartItems.length === 0) {
    cartStore.fetchCart()
  }
})

async function handleSubmitOrder() {
  if (!formRef.value) return

  try {
    await formRef.value.validate()
  } catch {
    ElMessage.warning('请完善收货信息')
    return
  }

  if (cartItems.value.length === 0) {
    ElMessage.warning('购物车为空')
    return
  }

  submitting.value = true
  try {
    const orderData = {
      receiver_name: receiverForm.receiver_name,
      receiver_phone: receiverForm.receiver_phone,
      receiver_address: receiverForm.receiver_address,
      remark: receiverForm.remark || '',
      items: cartItems.value.map(item => ({
        flower_id: item.flower_id || item.id,
        quantity: item.quantity
      }))
    }

    const res = await createOrder(orderData)
    ElMessage.success('订单提交成功')

    // Clear cart after order
    await cartStore.fetchCart()

    // Navigate to payment page
    const orderId = res.id || res.order_id
    if (orderId) {
      router.push(`/payment/${orderId}`)
    } else {
      router.push('/orders')
    }
  } catch (e) {
    console.error('Submit order failed:', e)
  } finally {
    submitting.value = false
  }
}
</script>

<style scoped lang="scss">
.checkout-page {
  min-height: 100vh;
  background:
    radial-gradient(ellipse at 0% 0%, rgba(212, 114, 106, 0.04) 0%, transparent 50%),
    var(--color-bg);
  padding-top: var(--space-6);
  padding-bottom: var(--space-12);
}

/* ========== Header ========== */
.checkout-header {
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

.checkout-title {
  font-family: var(--font-heading);
  font-size: var(--text-3xl);
  font-weight: var(--font-bold);
  color: var(--color-text-primary);
}

/* ========== Layout ========== */
.checkout-layout {
  display: grid;
  grid-template-columns: 1fr 360px;
  gap: var(--space-6);
  align-items: start;
}

/* ========== Section Card ========== */
.section-card {
  background: var(--color-bg-elevated);
  border-radius: var(--radius-xl);
  border: 1px solid var(--color-border-light);
  box-shadow: var(--shadow-sm);
  padding: var(--space-6);
  margin-bottom: var(--space-5);
  animation: fadeIn 0.5s var(--ease-out);
}

.section-card__title {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  font-family: var(--font-heading);
  font-size: var(--text-lg);
  font-weight: var(--font-semibold);
  color: var(--color-text-primary);
  margin-bottom: var(--space-5);
  padding-bottom: var(--space-3);
  border-bottom: 1px solid var(--color-border-light);
}

/* ========== Order Items ========== */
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

/* ========== Receiver Form ========== */
.receiver-form {
  :deep(.el-form-item__label) {
    font-weight: var(--font-medium);
    color: var(--color-text-secondary);
  }
}

/* ========== Summary Card ========== */
.summary-card {
  background: var(--color-bg-elevated);
  border-radius: var(--radius-xl);
  border: 1px solid var(--color-border-light);
  box-shadow: var(--shadow-md);
  padding: var(--space-6);
  position: sticky;
  top: calc(var(--header-height) + var(--space-6));
  animation: fadeIn 0.5s var(--ease-out) 0.2s both;
}

.summary-card__title {
  font-family: var(--font-heading);
  font-size: var(--text-lg);
  font-weight: var(--font-semibold);
  color: var(--color-text-primary);
  margin-bottom: var(--space-5);
  padding-bottom: var(--space-3);
  border-bottom: 1px solid var(--color-border-light);
}

.summary-rows {
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
  margin-bottom: var(--space-5);
}

.summary-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.summary-label {
  font-size: var(--text-sm);
  color: var(--color-text-secondary);
}

.summary-value {
  font-size: var(--text-sm);
  font-weight: var(--font-medium);
  color: var(--color-text-primary);

  &--free {
    color: var(--color-secondary);
  }
}

.summary-total {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  padding-top: var(--space-4);
  border-top: 1px dashed var(--color-border);
  margin-bottom: var(--space-6);
}

.total-label {
  font-size: var(--text-base);
  font-weight: var(--font-medium);
  color: var(--color-text-primary);
}

.total-value {
  font-family: var(--font-heading);
  font-size: var(--text-2xl);
  font-weight: var(--font-bold);
  color: var(--color-primary);
}

.submit-btn {
  width: 100%;
  height: 52px;
  font-size: var(--text-base);
  font-weight: var(--font-semibold);
  border-radius: var(--radius-xl);
  letter-spacing: var(--tracking-wider);
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(12px); }
  to { opacity: 1; transform: translateY(0); }
}

/* ========== Responsive ========== */
@media (max-width: 1024px) {
  .checkout-layout {
    grid-template-columns: 1fr;
  }

  .summary-card {
    position: static;
  }
}
</style>
