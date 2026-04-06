<template>
  <div class="home-page">
    <!-- Hero Banner -->
    <section class="hero">
      <div class="hero__overlay"></div>
      <div class="hero__content container">
        <h1 class="hero__title">花语轩</h1>
        <p class="hero__subtitle">每一束花，都是一段心语的告白</p>
        <p class="hero__desc">精选全球优质鲜花，新鲜直达，为您传递爱与美好</p>
        <el-button
          type="primary"
          size="large"
          round
          class="hero__cta"
          @click="$router.push('/search')"
        >
          探索鲜花
          <el-icon class="el-icon--right"><ArrowRight /></el-icon>
        </el-button>
      </div>
      <!-- Decorative elements -->
      <div class="hero__deco hero__deco--1"></div>
      <div class="hero__deco hero__deco--2"></div>
    </section>

    <!-- Hot Flowers Section -->
    <section class="section container">
      <div class="section__header">
        <div class="section__title-group">
          <el-icon :size="24" color="var(--color-primary)"><Sunrise /></el-icon>
          <h2 class="section__title">热卖鲜花</h2>
        </div>
        <router-link to="/search?sort=sales" class="section__more">
          查看全部
          <el-icon :size="14"><ArrowRight /></el-icon>
        </router-link>
      </div>

      <!-- Hot Flowers Loading -->
      <div v-if="hotLoading" class="scroll-row">
        <div v-for="i in 4" :key="i" class="skeleton-card">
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

      <!-- Hot Flowers Scroll Row -->
      <div v-else class="scroll-row">
        <FlowerCard
          v-for="(flower, index) in hotFlowers"
          :key="flower.id"
          :flower="flower"
          :delay="index * 0.08"
          class="scroll-card"
        />
        <div v-if="hotFlowers.length === 0" class="scroll-row__empty">
          暂无热卖鲜花
        </div>
      </div>
    </section>

    <!-- Recommend / New Arrivals Section -->
    <section class="section container">
      <div class="section__header">
        <div class="section__title-group">
          <el-icon :size="24" color="var(--color-secondary)"><Star /></el-icon>
          <h2 class="section__title">新品推荐</h2>
        </div>
        <router-link to="/search" class="section__more">
          查看全部
          <el-icon :size="14"><ArrowRight /></el-icon>
        </router-link>
      </div>

      <!-- Recommend Loading -->
      <div v-if="recommendLoading" class="product-grid">
        <div v-for="i in 6" :key="i" class="skeleton-card">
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

      <!-- Recommend Grid -->
      <div v-else class="product-grid">
        <FlowerCard
          v-for="(flower, index) in recommendFlowers"
          :key="flower.id"
          :flower="flower"
          :delay="index * 0.08"
        />
        <div v-if="recommendFlowers.length === 0" class="grid-empty">
          暂无推荐鲜花
        </div>
      </div>
    </section>

    <!-- Features Section -->
    <section class="features container">
      <div class="features__grid">
        <div v-for="(feat, i) in features" :key="i" class="feature-card" :style="{ animationDelay: `${i * 0.1}s` }">
          <div class="feature-card__icon">
            <el-icon :size="28"><component :is="feat.icon" /></el-icon>
          </div>
          <h4 class="feature-card__title">{{ feat.title }}</h4>
          <p class="feature-card__desc">{{ feat.desc }}</p>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getHotFlowers, getRecommendFlowers } from '@/api/flower'
import FlowerCard from '@/components/ui/FlowerCard.vue'
import {
  ArrowRight,
  Sunrise,
  Star,
  Van,
  Medal,
  Service,
  Present
} from '@element-plus/icons-vue'

const hotFlowers = ref([])
const recommendFlowers = ref([])
const hotLoading = ref(true)
const recommendLoading = ref(true)

const features = [
  { icon: Medal, title: '品质保证', desc: '精选优质花材，每一朵都经过严格筛选' },
  { icon: Van, title: '极速配送', desc: '全城2小时鲜花速递，新鲜送达' },
  { icon: Service, title: '贴心服务', desc: '专业花艺师团队，提供定制服务' },
  { icon: Present, title: '精美包装', desc: '匠心设计包装，让美好倍增' }
]

onMounted(async () => {
  loadHotFlowers()
  loadRecommendFlowers()
})

async function loadHotFlowers() {
  hotLoading.value = true
  try {
    const res = await getHotFlowers()
    const list = Array.isArray(res) ? res : (res.items || res.list || [])
    hotFlowers.value = list.slice(0, 6)
  } catch (e) {
    console.error('Failed to load hot flowers:', e)
  } finally {
    hotLoading.value = false
  }
}

async function loadRecommendFlowers() {
  recommendLoading.value = true
  try {
    const res = await getRecommendFlowers()
    const list = Array.isArray(res) ? res : (res.items || res.list || [])
    recommendFlowers.value = list.slice(0, 6)
  } catch (e) {
    console.error('Failed to load recommend flowers:', e)
  } finally {
    recommendLoading.value = false
  }
}
</script>

<style scoped lang="scss">
.home-page {
  padding-bottom: var(--space-8);
}

/* ========== Hero ========== */
.hero {
  position: relative;
  min-height: 420px;
  display: flex;
  align-items: center;
  overflow: hidden;
  background:
    linear-gradient(135deg,
      rgba(212, 114, 106, 0.12) 0%,
      rgba(232, 168, 124, 0.08) 40%,
      rgba(91, 140, 90, 0.06) 80%,
      rgba(251, 247, 244, 0.3) 100%
    );
  margin-bottom: var(--space-4);
}

.hero__overlay {
  position: absolute;
  inset: 0;
  background:
    radial-gradient(ellipse at 30% 50%, rgba(212, 114, 106, 0.1) 0%, transparent 60%),
    radial-gradient(ellipse at 70% 30%, rgba(232, 168, 124, 0.08) 0%, transparent 50%);
}

.hero__content {
  position: relative;
  z-index: 2;
  text-align: center;
  padding: var(--space-16) var(--space-4);
  animation: heroFadeIn 0.8s var(--ease-out);
}

@keyframes heroFadeIn {
  from { opacity: 0; transform: translateY(20px); }
  to { opacity: 1; transform: translateY(0); }
}

.hero__title {
  font-family: var(--font-heading);
  font-size: clamp(var(--text-4xl), 8vw, var(--text-5xl));
  font-weight: var(--font-bold);
  color: var(--color-text-primary);
  margin-bottom: var(--space-4);
  letter-spacing: var(--tracking-wide);
}

.hero__subtitle {
  font-family: var(--font-heading);
  font-size: var(--text-xl);
  color: var(--color-primary);
  margin-bottom: var(--space-3);
  letter-spacing: var(--tracking-wider);
  font-weight: var(--font-medium);
}

.hero__desc {
  font-size: var(--text-base);
  color: var(--color-text-secondary);
  margin-bottom: var(--space-8);
  max-width: 480px;
  margin-left: auto;
  margin-right: auto;
  line-height: var(--leading-relaxed);
}

.hero__cta {
  height: 48px;
  padding: 0 var(--space-8);
  font-size: var(--text-base);
  font-weight: var(--font-semibold);
  letter-spacing: var(--tracking-wider);
}

.hero__deco {
  position: absolute;
  border-radius: 50%;
  opacity: 0.35;
  pointer-events: none;

  &--1 {
    width: 300px;
    height: 300px;
    top: -80px;
    right: -60px;
    background: radial-gradient(circle, rgba(212, 114, 106, 0.2) 0%, transparent 70%);
    animation: floatHero 18s ease-in-out infinite;
  }

  &--2 {
    width: 250px;
    height: 250px;
    bottom: -80px;
    left: -50px;
    background: radial-gradient(circle, rgba(91, 140, 90, 0.15) 0%, transparent 70%);
    animation: floatHero 22s ease-in-out infinite reverse;
  }
}

@keyframes floatHero {
  0%, 100% { transform: translate(0, 0) scale(1); }
  50% { transform: translate(20px, -20px) scale(1.05); }
}

/* ========== Section ========== */
.section {
  margin-top: var(--space-10);
}

.section__header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: var(--space-6);
}

.section__title-group {
  display: flex;
  align-items: center;
  gap: var(--space-2);
}

.section__title {
  font-family: var(--font-heading);
  font-size: var(--text-2xl);
  font-weight: var(--font-bold);
  color: var(--color-text-primary);
}

.section__more {
  display: flex;
  align-items: center;
  gap: var(--space-1);
  font-size: var(--text-sm);
  font-weight: var(--font-medium);
  color: var(--color-primary);
  text-decoration: none;
  transition: gap var(--duration-fast) var(--ease-default);

  &:hover {
    gap: var(--space-2);
    color: var(--color-primary-dark);
  }
}

/* ========== Scroll Row (Hot Flowers) ========== */
.scroll-row {
  display: flex;
  gap: var(--space-4);
  overflow-x: auto;
  padding-bottom: var(--space-2);
  scroll-snap-type: x mandatory;

  &::-webkit-scrollbar {
    height: 4px;
  }

  &::-webkit-scrollbar-thumb {
    background: var(--color-neutral-300);
    border-radius: var(--radius-full);
  }
}

.scroll-card {
  flex: 0 0 calc(25% - var(--space-3));
  min-width: 220px;
  scroll-snap-align: start;
}

.scroll-row__empty {
  width: 100%;
  text-align: center;
  padding: var(--space-8);
  color: var(--color-text-tertiary);
  font-size: var(--text-sm);
}

/* ========== Product Grid ========== */
.product-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: var(--space-4);
}

.grid-empty {
  grid-column: 1 / -1;
  text-align: center;
  padding: var(--space-8);
  color: var(--color-text-tertiary);
  font-size: var(--text-sm);
}

/* ========== Skeleton Cards ========== */
.skeleton-card {
  background: var(--color-bg-elevated);
  border-radius: var(--radius-lg);
  overflow: hidden;
  border: 1px solid var(--color-border-light);
}

.scroll-row .skeleton-card {
  flex: 0 0 calc(25% - var(--space-3));
  min-width: 220px;
}

/* ========== Features ========== */
.features {
  margin-top: var(--space-16);
}

.features__grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: var(--space-6);
}

.feature-card {
  text-align: center;
  padding: var(--space-8) var(--space-4);
  background: var(--color-bg-elevated);
  border-radius: var(--radius-xl);
  border: 1px solid var(--color-border-light);
  box-shadow: var(--shadow-xs);
  transition: transform var(--duration-normal) var(--ease-out),
              box-shadow var(--duration-normal) var(--ease-out);
  opacity: 0;
  animation: cardEnter 0.5s var(--ease-out) forwards;

  &:hover {
    transform: translateY(-4px);
    box-shadow: var(--shadow-md);
  }
}

.feature-card__icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 56px;
  height: 56px;
  border-radius: var(--radius-lg);
  background: linear-gradient(135deg, rgba(212, 114, 106, 0.1) 0%, rgba(232, 168, 124, 0.08) 100%);
  color: var(--color-primary);
  margin-bottom: var(--space-4);
}

.feature-card__title {
  font-family: var(--font-heading);
  font-size: var(--text-lg);
  font-weight: var(--font-semibold);
  color: var(--color-text-primary);
  margin-bottom: var(--space-2);
}

.feature-card__desc {
  font-size: var(--text-sm);
  color: var(--color-text-tertiary);
  line-height: var(--leading-relaxed);
}

@keyframes cardEnter {
  from {
    opacity: 0;
    transform: translateY(24px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* ========== Responsive ========== */
@media (max-width: 1024px) {
  .product-grid {
    grid-template-columns: repeat(3, 1fr);
  }

  .features__grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 768px) {
  .hero {
    min-height: 320px;
  }

  .product-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: var(--space-3);
  }

  .scroll-card {
    flex: 0 0 calc(50% - var(--space-2));
    min-width: 180px;
  }

  .scroll-row .skeleton-card {
    flex: 0 0 calc(50% - var(--space-2));
    min-width: 180px;
  }

  .features__grid {
    grid-template-columns: repeat(2, 1fr);
    gap: var(--space-3);
  }

  .feature-card {
    padding: var(--space-6) var(--space-3);
  }
}
</style>
