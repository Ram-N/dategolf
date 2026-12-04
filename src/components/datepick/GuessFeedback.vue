<template>
  <div v-if="note || clues.length || dateflowLink" class="space-y-3 text-left">
    <!-- Why the chosen year was wrong -->
    <section v-if="note" class="rounded-lg border-l-4 border-red-700 bg-red-950/40 px-3 py-2">
      <h3 class="text-[11px] font-bold uppercase tracking-widest text-red-400 mb-1">Why not {{ chosenLabel }}?</h3>
      <p class="text-sm text-zinc-200 leading-relaxed">{{ note }}</p>
    </section>

    <!-- Dated clues from the event's links, to place it next time -->
    <section v-if="clues.length" class="rounded-lg border-l-4 border-sky-700 bg-sky-950/30 px-3 py-2">
      <h3 class="text-[11px] font-bold uppercase tracking-widest text-sky-400 mb-1">Placing it in time</h3>
      <ul class="text-sm text-zinc-200 leading-relaxed list-disc pl-4 space-y-0.5">
        <li v-for="c in clues" :key="c">{{ c }}</li>
      </ul>
    </section>

    <RouterLink
      v-if="dateflowLink"
      :to="{ path: '/dateflow', query: { event: eventId } }"
      class="inline-block text-sm font-semibold text-sky-400 hover:text-sky-300"
    >
      See it in DateFlow ›
    </RouterLink>
  </div>
</template>

<script setup lang="ts">
withDefaults(
  defineProps<{
    note: string | null // why the chosen year was wrong; null when the guess was right
    chosenLabel?: string // the chosen year as shown in the game, e.g. "c. 1473 BCE"
    clues: string[]
    eventId?: string
    dateflowLink?: boolean
  }>(),
  { chosenLabel: 'that year', eventId: undefined, dateflowLink: false },
)
</script>
