<template>
  <div class="flower-card" @click="goToDetail" :style="{ animationDelay: `${delay}s` }">
    <div class="flower-card__image-wrap">
      <el-image
        class="flower-card__image"
        :src="flower.image || flower.image_url || '/placeholder-flower.png'"
        fit="cover"
        lazy
      >
        <template #placeholder>
          <div class="image-placeholder">
            <el-icon :size="32" color="var(--color-neutral-300)"><PictureFilled /></el-icon>
          </div>
        </template>
        <template #error>
          <div class="image-placeholder">
            <el-icon :size="32" color="var(--color-neutral-300)"><PictureFilled /></el-icon>
          </div>
        </template>
      </el-image>
      <div class="flower-card__tags">
        <span v-if="flower.is_hot" class="card-tag card-tag--hot">热卖</span>
        <span v-if="flower.is_new" class="card-tag card-tag--new">新品</span>
      </div>
    </div>
    <div class="flower-card__body">
      <h3 class="flower-card__name">{{ flower.name }}</h3>
      <p v-if="flower.description" class="flower-card__desc">{{ flower.description }}</p>
      <div class="flower-card__footer">
        <div class="flower-card__price-group">
          <span class="flower-card__price">¥{{ Number(flower.price).toFixed(2) }}</span>
          <span
            v-if="flower.original_price && Number(flower.original_price) > Number(flower.price)"
            class="flower-card__original-price"
          >
            ¥{{ Number(flower.original_price).toFixed(2) }}
          </span>
        </div>
        <span v-if="flower.sales !== undefined" class="flower-card__sales">
          已售 {{ flower.sales }}
        </span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { PictureFilled } from '@element-plus/icons-vue'

const props = defineProps({
  flower: {
    type: Object,
    required: true
  },
  delay: {
    type: Number,
    default: 0
  }
})

const router = useRouter()

function goToDetail() {
  router.push(`/flower/${props.flower.id}`)
}
</script>

<style scoped lang="scss">
.flower-card {
  background: var(--color-bg-elevated);
  border-radius: var(--radius-lg);
  overflow: hidden;
  cursor: pointer;
  border: 1px solid var(--color-border-light);
  box-shadow: var(--shadow-sm);
  transition: transform var(--duration-normal) var(--ease-out),
              box-shadow var(--duration-normal) var(--ease-out);
  opacity: 0;
  animation: cardEnter 0.5s var(--ease-out) forwards;

  &:hover {
    transform: translateY(-4px);
    box-shadow: var(--shadow-lg);

    .flower-card__image {
      transform: scale(1.05);
    }
  }
}

.flower-card__image-wrap {
  position: relative;
  width: 100%;
  aspect-ratio: 1 / 1;
  overflow: hidden;
  background: var(--color-bg-sunken);
}

.flower-card__image {
  width: 100%;
  height: 100%;
  transition: transform var(--duration-slow) var(--ease-out);
}

.image-placeholder {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--color-bg-sunken);
}

.flower-card__tags {
  position: absolute;
  top: 6px;
  left: 6px;
  right: 6px;
  display: flex;
  flex-direction: row;
  flex-wrap: wrap;
  gap: 4px;
  z-index: 1;
  pointer-events: none;
  overflow: hidden;
}

.card-tag {
  display: inline-block;
  font-size: 10px;
  line-height: 1.2;
  padding: 2px 6px;
  border-radius: 4px;
  white-space: nowrap;
  font-weight: 500;

  &--hot {
    background: rgba(220, 68, 70, 0.9);
    color: #fff;
  }

  &--new {
    background: rgba(91, 140, 90, 0.9);
    color: #fff;
  }
}

.flower-card__body {
  padding: var(--space-3) var(--space-4) var(--space-4);
}

.flower-card__name {
  font-family: var(--font-heading);
  font-size: var(--text-base);
  font-weight: var(--font-semibold);
  color: var(--color-text-primary);
  margin-bottom: var(--space-1);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.flower-card__desc {
  font-size: var(--text-xs);
  color: var(--color-text-tertiary);
  line-height: var(--leading-normal);
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  margin-bottom: var(--space-2);
}

.flower-card__footer {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
}

.flower-card__price-group {
  display: flex;
  align-items: baseline;
  gap: var(--space-2);
}

.flower-card__price {
  font-family: var(--font-heading);
  font-size: var(--text-lg);
  font-weight: var(--font-bold);
  color: var(--color-primary);
}

.flower-card__original-price {
  font-size: var(--text-xs);
  color: var(--color-text-disabled);
  text-decoration: line-through;
}

.flower-card__sales {
  font-size: var(--text-xs);
  color: var(--color-text-tertiary);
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
</style>
