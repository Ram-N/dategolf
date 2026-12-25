<template>
  <!-- What historians disagree about. Takes its colours from the card it sits on. -->
  <div role="note" class="disputed rounded-lg px-3 py-2 text-left">
    <div class="text-xs font-bold uppercase tracking-widest">⚖ Disputed</div>
    <p class="text-sm mt-1 leading-snug">{{ text }}</p>
  </div>
</template>

<script setup lang="ts">
defineProps<{ text: string }>()
</script>

<style scoped>
/* Dashed, like the "debated" tag on a link */
.disputed {
  border: 1px dashed currentColor;
}
</style>
