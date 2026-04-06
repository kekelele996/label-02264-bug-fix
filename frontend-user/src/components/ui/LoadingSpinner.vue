<template>
  <div class="loading-spinner">
    <div class="spinner-petals">
      <div class="petal" v-for="i in 8" :key="i" :style="{ '--i': i }"></div>
    </div>
    <p class="spinner-text">{{ text }}</p>
  </div>
</template>

<script setup>
defineProps({
  text: {
    type: String,
    default: '加载中...'
  }
})
</script>

<style scoped lang="scss">
.loading-spinner {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: var(--space-12) var(--space-4);
  gap: var(--space-4);
}

.spinner-petals {
  position: relative;
  width: 48px;
  height: 48px;
}

.petal {
  position: absolute;
  top: 50%;
  left: 50%;
  width: 10px;
  height: 10px;
  margin: -5px 0 0 -5px;
  border-radius: 50%;
  background: var(--color-primary);
  opacity: 0.2;
  animation: petalPulse 1.2s ease-in-out infinite;
  transform: rotate(calc(var(--i) * 45deg)) translateY(-16px);
  animation-delay: calc(var(--i) * 0.1s);
}

.petal:nth-child(1) { background: var(--color-primary); }
.petal:nth-child(2) { background: var(--color-primary-light); }
.petal:nth-child(3) { background: var(--color-accent); }
.petal:nth-child(4) { background: var(--color-accent-light); }
.petal:nth-child(5) { background: var(--color-primary); }
.petal:nth-child(6) { background: var(--color-primary-light); }
.petal:nth-child(7) { background: var(--color-accent); }
.petal:nth-child(8) { background: var(--color-accent-light); }

@keyframes petalPulse {
  0%, 100% { opacity: 0.2; transform: rotate(calc(var(--i) * 45deg)) translateY(-16px) scale(0.8); }
  50% { opacity: 1; transform: rotate(calc(var(--i) * 45deg)) translateY(-16px) scale(1.2); }
}

.spinner-text {
  font-family: var(--font-body);
  font-size: var(--text-sm);
  color: var(--color-text-tertiary);
  letter-spacing: var(--tracking-wide);
}
</style>
