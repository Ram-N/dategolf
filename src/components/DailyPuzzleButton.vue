<template>
  <!-- Same look as BorderLine's Daily Puzzle button, shared across the GenWise games -->
  <button type="button" class="daily-cta" @click="emit('click')">
    <span class="daily-cta-label">Daily Puzzle</span>
    <span class="daily-cta-date">{{ date }}</span>
  </button>
</template>

<script setup lang="ts">
const emit = defineEmits<{ click: [] }>()
const date = new Date().toLocaleDateString('en-US', { month: 'long', day: 'numeric', year: 'numeric' })
</script>

<style scoped>
.daily-cta { display: flex; justify-content: space-between; align-items: center; width: 100%; padding: 16px 20px; background: #FF9800; color: #fff; border: 0; border-radius: 10px; cursor: pointer; font-family: system-ui, -apple-system, Segoe UI, Roboto, Arial; text-align: left; transition: background 0.15s; }
.daily-cta:hover { background: #F57C00; }
.daily-cta-label { font-size: 1.15rem; font-weight: 700; }
.daily-cta-date { font-size: 0.9rem; opacity: 0.9; }
</style>
