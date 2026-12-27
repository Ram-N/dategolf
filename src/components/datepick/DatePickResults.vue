<template>
  <div class="flex flex-col gap-6 px-4 py-4 overflow-y-auto">
    <!-- Score headline -->
    <div class="text-center py-4">
      <!-- Perfect score: a crown drops onto the score (the calendar's golden halo marks the day later) -->
      <div v-if="score === total" class="perfect-crown text-5xl leading-none mb-1" aria-hidden="true">👑</div>
      <div class="text-6xl font-black text-white">{{ score }}<span class="text-3xl text-zinc-400"> / {{ total }}</span></div>
      <div class="mt-2 text-zinc-400 text-sm">{{ scoreLabel }}</div>
      <div class="mt-1 text-xs text-zinc-600">{{ gameState.challengeDate }}</div>
    </div>

    <!-- Stats row -->
    <div v-if="stats" class="grid grid-cols-3 gap-2 text-center">
      <div class="bg-zinc-800 rounded-xl py-3">
        <div class="text-xl font-bold text-white">{{ stats.streak }}</div>
        <div class="text-xs text-zinc-500 mt-0.5">Streak</div>
      </div>
      <div class="bg-zinc-800 rounded-xl py-3">
        <div class="text-xl font-bold text-white">{{ stats.totalGames }}</div>
        <div class="text-xs text-zinc-500 mt-0.5">Played</div>
      </div>
      <div class="bg-zinc-800 rounded-xl py-3">
        <div class="text-xl font-bold text-white">{{ stats.bestScore ?? '—' }}</div>
        <div class="text-xs text-zinc-500 mt-0.5">Best</div>
      </div>
    </div>

    <!-- Per-question summary -->
    <div class="space-y-2">
      <div class="text-xs uppercase tracking-widest text-zinc-600 mb-1">Answers</div>
      <button
        v-for="(answer, i) in gameState.answers"
        :key="i"
        type="button"
        class="w-full flex items-start gap-3 p-3 rounded-xl text-left transition-colors"
        :class="answer.isCorrect ? 'bg-green-900/20 border border-green-900 hover:bg-green-900/40' : 'bg-red-900/20 border border-red-900 hover:bg-red-900/40'"
        :aria-label="`More about ${gameState.questions[i]?.eventName}`"
        @click="openIndex = i"
      >
        <span class="text-lg mt-0.5">{{ answer.isCorrect ? '✅' : '❌' }}</span>
        <div class="min-w-0">
          <div class="text-sm font-semibold text-white truncate">{{ gameState.questions[i]?.eventName }}</div>
          <div class="text-xs text-zinc-400 mt-0.5">
            <span v-if="!answer.isCorrect" class="text-red-400">
              You chose {{ formatEventYear(gameState.questions[i]?.choices[answer.selectedIndex ?? 0] ?? 0, gameState.questions[i]?.eventApproximate) }} ·
            </span>
            Correct: <span class="font-bold text-white">{{ formatEventYear(gameState.questions[i]?.eventYear ?? 0, gameState.questions[i]?.eventApproximate) }}</span>
          </div>
        </div>
        <span class="ml-auto self-center text-zinc-500 text-lg" aria-hidden="true">›</span>
      </button>
      <div class="text-xs text-zinc-600 text-center">Tap an answer to learn more</div>
    </div>

    <!-- The event's card, with why the chosen year was wrong and dated clues -->
    <EventInfoCard v-if="opened?.event" :event="opened.event" @close="openIndex = null">
      <GuessFeedback
        :note="opened.note"
        :chosen-label="openedChoice"
        :clues="opened.clues"
        :event-id="opened.event.id"
        dateflow-link
        class="mt-4"
      />
    </EventInfoCard>

    <!-- Share / copy buttons -->
    <div class="flex gap-3">
      <button
        class="flex-1 py-3 rounded-xl bg-white text-black font-bold text-sm hover:bg-zinc-200 active:scale-95 transition-all"
        @click="share"
      >
        {{ shareStatus === 'copied' ? 'Copied!' : shareStatus === 'shared' ? 'Shared!' : 'Share Result' }}
      </button>
      <button
        class="flex-1 py-3 rounded-xl border border-zinc-600 text-white font-bold text-sm hover:bg-zinc-800 active:scale-95 transition-all"
        @click="copy"
      >
        {{ copyLabel }}
      </button>
    </div>
  </div>
</template>

<script lang="ts">
import type { Event } from '@/types'

/** What a results card opens: the full event, why a wrong year was wrong, and dated clues. */
export interface ResultLearning {
  event: Event | null
  note: string | null
  clues: string[]
}

// The account streak, ready before the Share tap
prefetchStreak('datepick')
</script>

<script setup lang="ts">
import { formatEventYear } from '@/utils/formatYear'
import { computed, ref } from 'vue'
import type { DatePickGameState, DatePickStats } from '@/types/datepick'
import { copyResult, shareResult } from '@/services/datepickSharing'
import { prefetchStreak } from '@/services/genwiseShare'
import EventInfoCard from '@/components/EventInfoCard.vue'
import GuessFeedback from './GuessFeedback.vue'

const props = defineProps<{
  gameState: DatePickGameState
  stats: DatePickStats | null
  learn: ResultLearning[]
}>()

const openIndex = ref<number | null>(null)
const opened = computed(() => (openIndex.value === null ? null : (props.learn[openIndex.value] ?? null)))
const openedChoice = computed(() => {
  if (openIndex.value === null) return undefined
  const q = props.gameState.questions[openIndex.value]
  const sel = props.gameState.answers[openIndex.value]?.selectedIndex
  return q && sel !== null && sel !== undefined ? formatEventYear(q.choices[sel] ?? 0, q.eventApproximate) : undefined
})

const shareStatus = ref<'idle' | 'shared' | 'cancelled' | 'copied' | 'error'>('idle')
const copyLabel = ref('Copy Results')

const score = computed(() => props.gameState.answers.filter((a) => a.isCorrect).length)
const total = computed(() => props.gameState.questions.length)

const scoreLabel = computed(() => {
  const s = score.value
  const t = total.value
  if (s === t) return 'Perfect score!'
  if (s >= t * 0.75) return 'Great job!'
  if (s >= t * 0.5) return 'Not bad!'
  return 'Better luck tomorrow'
})


async function share() {
  const result = await shareResult(props.gameState, props.stats?.streak)
  shareStatus.value = result
  setTimeout(() => (shareStatus.value = 'idle'), 2500)
}

async function copy() {
  copyLabel.value = (await copyResult(props.gameState, props.stats?.streak)) ? 'Copied!' : 'Could not copy'
  setTimeout(() => (copyLabel.value = 'Copy Results'), 2500)
}
</script>

<style scoped>
.perfect-crown {
  animation: crown-drop 0.6s ease-out;
}

@keyframes crown-drop {
  from { transform: translateY(-24px) scale(0.6); opacity: 0; }
  to { transform: none; opacity: 1; }
}

@media (prefers-reduced-motion: reduce) {
  .perfect-crown { animation: none; }
}
</style>
