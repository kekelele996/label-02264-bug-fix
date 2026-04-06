<template>
  <div class="detail-page container">
    <!-- Breadcrumb -->
    <el-breadcrumb separator="/" class="breadcrumb">
      <el-breadcrumb-item :to="{ path: '/' }">首页</el-breadcrumb-item>
      <el-breadcrumb-item :to="{ path: '/search' }">所有鲜花</el-breadcrumb-item>
      <el-breadcrumb-item>{{ flower?.name || '鲜花详情' }}</el-breadcrumb-item>
    </el-breadcrumb>

    <!-- Loading Skeleton -->
    <div v-if="loading" class="detail-skeleton">
      <el-skeleton animated>
        <template #template>
          <div class="detail-layout">
            <el-skeleton-item variant="image" style="width: 100%; aspect-ratio: 1/1; border-radius: 12px;" />
            <div class="detail-info-skeleton">
              <el-skeleton-item variant="h1" style="width: 60%; height: 32px" />
              <el-skeleton-item variant="text" style="width: 40%; margin-top: 16px; height: 28px" />
              <el-skeleton-item variant="text" style="width: 100%; margin-top: 16px" />
              <el-skeleton-item variant="text" style="width: 80%; margin-top: 8px" />
              <el-skeleton-item variant="text" style="width: 30%; margin-top: 24px" />
              <el-skeleton-item variant="button" style="width: 200px; height: 48px; margin-top: 32px" />
            </div>
          </div>
        </template>
      </el-skeleton>
    </div>

    <!-- Detail Content -->
    <div v-else-if="flower" class="detail-layout">
      <!-- Image Section -->
      <div class="detail-image">
        <div class="image-container" @mouseenter="zoomIn = true" @mouseleave="zoomIn = false">
          <el-image
            :src="flower.image || flower.image_url || '/placeholder-flower.png'"
            fit="cover"
            class="main-image"
            :class="{ 'main-image--zoomed': zoomIn }"
          >
            <template #placeholder>
              <div class="image-placeholder">
                <el-icon :size="48" color="var(--color-neutral-300)"><PictureFilled /></el-icon>
              </div>
            </template>
            <template #error>
              <div class="image-placeholder">
                <el-icon :size="48" color="var(--color-neutral-300)"><PictureFilled /></el-icon>
              </div>
            </template>
          </el-image>
          <div class="image-tags">
            <el-tag v-if="flower.is_hot" type="danger" effect="dark" size="default">
              <el-icon :size="14"><Sunrise /></el-icon>
              热卖
            </el-tag>
            <el-tag v-if="flower.is_new" type="success" effect="dark" size="default">
              <el-icon :size="14"><Star /></el-icon>
              新品
            </el-tag>
          </div>
        </div>
      </div>

      <!-- Info Section -->
      <div class="detail-info">
        <h1 class="info__name">{{ flower.name }}</h1>

        <p v-if="flower.description" class="info__desc">{{ flower.description }}</p>

        <!-- Price -->
        <div class="info__price-block">
          <span class="info__price">¥{{ Number(flower.price).toFixed(2) }}</span>
          <span
            v-if="flower.original_price && Number(flower.original_price) > Number(flower.price)"
            class="info__original-price"
          >
            ¥{{ Number(flower.original_price).toFixed(2) }}
          </span>
          <el-tag
            v-if="flower.original_price && Number(flower.original_price) > Number(flower.price)"
            type="danger"
            size="small"
            effect="plain"
            class="discount-tag"
          >
            {{ Math.round((1 - Number(flower.price) / Number(flower.original_price)) * 100) }}% OFF
          </el-tag>
        </div>

        <!-- Meta info -->
        <div class="info__meta">
          <div class="meta-item">
            <span class="meta-label">库存</span>
            <span class="meta-value">{{ flower.stock ?? '充足' }}</span>
          </div>
          <div class="meta-item">
            <span class="meta-label">已售</span>
            <span class="meta-value">{{ flower.sales ?? 0 }} 件</span>
          </div>
          <div v-if="flower.category" class="meta-item">
            <span class="meta-label">分类</span>
            <el-tag size="small" effect="plain">{{ flower.category }}</el-tag>
          </div>
        </div>

        <!-- Quantity Selector -->
        <div class="info__quantity">
          <span class="quantity-label">数量</span>
          <el-input-number
            v-model="quantity"
            :min="1"
            :max="flower.stock || 999"
            size="large"
          />
        </div>

        <!-- Action Buttons -->
        <div class="info__actions">
          <el-button
            type="primary"
            size="large"
            class="btn-add-cart"
            :loading="addingToCart"
            @click="handleAddToCart"
          >
            <el-icon><ShoppingCart /></el-icon>
            加入购物车
          </el-button>
          <el-button
            type="warning"
            size="large"
            class="btn-buy-now"
            @click="handleBuyNow"
          >
            <el-icon><Goods /></el-icon>
            立即购买
          </el-button>
        </div>
      </div>
    </div>

    <!-- Not Found -->
    <EmptyState
      v-else
      title="鲜花不存在"
      description="该鲜花可能已下架"
      button-text="返回首页"
      button-link="/"
    />

    <!-- Recommend Section -->
    <section v-if="recommendFlowers.length > 0" class="recommend-section">
      <h2 class="recommend-title">
        <el-icon :size="22" color="var(--color-accent)"><Star /></el-icon>
        猜你喜欢
      </h2>
      <div class="recommend-grid">
        <FlowerCard
          v-for="(f, index) in recommendFlowers"
          :key="f.id"
          :flower="f"
          :delay="index * 0.08"
        />
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { getFlowerDetail, getRecommendFlowers } from '@/api/flower'
import { useCartStore } from '@/stores/cart'
import { useUserStore } from '@/stores/user'
import FlowerCard from '@/components/ui/FlowerCard.vue'
import EmptyState from '@/components/ui/EmptyState.vue'
import {
  PictureFilled,
  Sunrise,
  Star,
  ShoppingCart,
  Goods
} from '@element-plus/icons-vue'

const route = useRoute()
const router = useRouter()
const cartStore = useCartStore()
const userStore = useUserStore()

const flower = ref(null)
const loading = ref(true)
const quantity = ref(1)
const addingToCart = ref(false)
const zoomIn = ref(false)
const recommendFlowers = ref([])

onMounted(() => {
  loadFlower()
  loadRecommend()
})

watch(() => route.params.id, () => {
  if (route.params.id) {
    loadFlower()
    loadRecommend()
    quantity.value = 1
  }
})

async function loadFlower() {
  loading.value = true
  try {
    const res = await getFlowerDetail(route.params.id)
    flower.value = res
  } catch (e) {
    console.error('Failed to load flower:', e)
    flower.value = null
  } finally {
    loading.value = false
  }
}

async function loadRecommend() {
  try {
    const res = await getRecommendFlowers()
    const list = Array.isArray(res) ? res : (res.items || res.list || [])
    recommendFlowers.value = list
      .filter(f => String(f.id) !== String(route.params.id))
      .slice(0, 4)
  } catch (e) {
    console.error('Failed to load recommendations:', e)
  }
}

async function handleAddToCart() {
  if (!userStore.isLoggedIn) {
    ElMessage.warning('请先登录')
    router.push({ path: '/login', query: { redirect: route.fullPath } })
    return
  }

  addingToCart.value = true
  try {
    await cartStore.addItem({
      flower_id: flower.value.id,
      quantity: quantity.value
    })
  } finally {
    addingToCart.value = false
  }
}

function handleBuyNow() {
  if (!userStore.isLoggedIn) {
    ElMessage.warning('请先登录')
    router.push({ path: '/login', query: { redirect: route.fullPath } })
    return
  }
  // Add to cart first, then go to checkout
  handleAddToCart().then(() => {
    router.push('/checkout')
  })
}
</script>

<style scoped lang="scss">
.detail-page {
  padding-top: var(--space-6);
  padding-bottom: var(--space-12);
}

/* ========== Breadcrumb ========== */
.breadcrumb {
  margin-bottom: var(--space-6);
  animation: fadeIn 0.4s var(--ease-out);
}

/* ========== Detail Layout ========== */
.detail-layout {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-10);
  animation: fadeIn 0.5s var(--ease-out);
}

/* ========== Image ========== */
.detail-image {
  position: relative;
}

.image-container {
  position: relative;
  border-radius: var(--radius-xl);
  overflow: hidden;
  background: var(--color-bg-sunken);
  box-shadow: var(--shadow-md);
  cursor: zoom-in;
}

.main-image {
  width: 100%;
  aspect-ratio: 1 / 1;
  display: block;
  transition: transform var(--duration-slow) var(--ease-out);

  &--zoomed {
    transform: scale(1.1);
  }
}

.image-placeholder {
  width: 100%;
  aspect-ratio: 1 / 1;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--color-bg-sunken);
}

.image-tags {
  position: absolute;
  top: var(--space-4);
  left: var(--space-4);
  display: flex;
  flex-direction: column;
  gap: var(--space-2);

  .el-tag {
    display: inline-flex;
    align-items: center;
    gap: 4px;
  }
}

/* ========== Info ========== */
.detail-info {
  padding: var(--space-2) 0;
}

.info__name {
  font-family: var(--font-heading);
  font-size: var(--text-3xl);
  font-weight: var(--font-bold);
  color: var(--color-text-primary);
  margin-bottom: var(--space-3);
  line-height: var(--leading-tight);
}

.info__desc {
  font-size: var(--text-base);
  color: var(--color-text-secondary);
  line-height: var(--leading-relaxed);
  margin-bottom: var(--space-6);
}

.info__price-block {
  display: flex;
  align-items: baseline;
  gap: var(--space-3);
  padding: var(--space-5) var(--space-6);
  background: linear-gradient(135deg, rgba(212, 114, 106, 0.06) 0%, rgba(232, 168, 124, 0.04) 100%);
  border-radius: var(--radius-lg);
  margin-bottom: var(--space-6);
}

.info__price {
  font-family: var(--font-heading);
  font-size: var(--text-4xl);
  font-weight: var(--font-bold);
  color: var(--color-primary);
}

.info__original-price {
  font-size: var(--text-lg);
  color: var(--color-text-disabled);
  text-decoration: line-through;
}

.discount-tag {
  font-size: var(--text-xs);
  font-weight: var(--font-bold);
}

/* Meta */
.info__meta {
  display: flex;
  gap: var(--space-6);
  margin-bottom: var(--space-6);
  padding-bottom: var(--space-6);
  border-bottom: 1px solid var(--color-border-light);
}

.meta-item {
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
}

.meta-label {
  font-size: var(--text-xs);
  color: var(--color-text-tertiary);
  text-transform: uppercase;
  letter-spacing: var(--tracking-wider);
}

.meta-value {
  font-size: var(--text-sm);
  font-weight: var(--font-medium);
  color: var(--color-text-primary);
}

/* Quantity */
.info__quantity {
  display: flex;
  align-items: center;
  gap: var(--space-4);
  margin-bottom: var(--space-8);
}

.quantity-label {
  font-size: var(--text-sm);
  font-weight: var(--font-medium);
  color: var(--color-text-secondary);
}

/* Actions */
.info__actions {
  display: flex;
  gap: var(--space-3);
}

.btn-add-cart {
  flex: 1;
  height: 52px;
  font-size: var(--text-base);
  font-weight: var(--font-semibold);
  border-radius: var(--radius-xl);
  letter-spacing: var(--tracking-wide);
}

.btn-buy-now {
  flex: 1;
  height: 52px;
  font-size: var(--text-base);
  font-weight: var(--font-semibold);
  border-radius: var(--radius-xl);
  letter-spacing: var(--tracking-wide);
}

/* ========== Skeleton ========== */
.detail-skeleton {
  animation: fadeIn 0.3s var(--ease-out);
}

.detail-info-skeleton {
  padding: var(--space-2) 0;
}

/* ========== Recommend ========== */
.recommend-section {
  margin-top: var(--space-16);
  padding-top: var(--space-10);
  border-top: 1px solid var(--color-border-light);
}

.recommend-title {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  font-family: var(--font-heading);
  font-size: var(--text-2xl);
  font-weight: var(--font-bold);
  color: var(--color-text-primary);
  margin-bottom: var(--space-6);
}

.recommend-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: var(--space-4);
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(12px); }
  to { opacity: 1; transform: translateY(0); }
}

/* ========== Responsive ========== */
@media (max-width: 1024px) {
  .recommend-grid {
    grid-template-columns: repeat(3, 1fr);
  }
}

@media (max-width: 768px) {
  .detail-layout {
    grid-template-columns: 1fr;
    gap: var(--space-6);
  }

  .info__actions {
    flex-direction: column;
  }

  .recommend-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: var(--space-3);
  }

  .info__meta {
    flex-wrap: wrap;
    gap: var(--space-4);
  }
}
</style>
