import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import type { Event } from '@/types'
import type { DatePickGameState, DatePickQuestion, DatePickStats } from '@/types/datepick'
import type { RelationshipData, Span } from '@/types/dateflow'
import { generateDatePickChallenge } from '@/engine/datepick/challengeGenerator'
import { describeWrongChoice, placementClues } from '@/engine/datepick/feedback'
import { quizEvents } from '@/engine/eventPool'
import {
  saveSession,
  loadSession,
  recordCompletion,
  loadStats,
} from '@/services/datepickPersistence'
import { datepickAnswers, saveAttempt } from '@/services/gamesApi'

export const useDatePickStore = defineStore('datepick', () => {
  // ── State ──────────────────────────────────────────────────────────────────
  const events = ref<Event[]>([])
  // For the learning feedback after each guess: every event (clues may name DateFlow-only ones), spans and links
  const allEvents = ref<Event[]>([])
  const spans = ref<Span[]>([])
  const relationships = ref<RelationshipData>({ types: {}, links: [] })
  const gameState = ref<DatePickGameState | null>(null)
  const phase = ref<'landing' | 'playing' | 'revealing' | 'complete'>('landing')
  const isLoading = ref(true)
  const stats = ref<DatePickStats | null>(null)

  // ── Computed ───────────────────────────────────────────────────────────────
  const currentQuestion = computed(() =>
    gameState.value
      ? gameState.value.questions[gameState.value.currentQuestion] ?? null
      : null,
  )

  const currentAnswer = computed(() =>
    gameState.value
      ? (gameState.value.answers[gameState.value.currentQuestion] ?? null)
      : null,
  )

  const score = computed(
    () => gameState.value?.answers.filter((a) => a.isCorrect).length ?? 0,
  )

  const isComplete = computed(() => gameState.value?.completed ?? false)

  const progress = computed(() => ({
    current: gameState.value?.currentQuestion ?? 0,
    total: gameState.value?.questions.length ?? 8,
  }))

  // ── Actions ────────────────────────────────────────────────────────────────
  async function init(todayDate: string) {
    isLoading.value = true

    // Load events from JSON
    const [eventsModule, spansModule, relModule] = await Promise.all([
      import('@/data/events.json'),
      import('@/data/durations.json'),
      import('@/data/relationships.json'),
    ])
    allEvents.value = eventsModule.default as Event[]
    events.value = quizEvents(allEvents.value)
    spans.value = spansModule.default as Span[]
    relationships.value = relModule.default as RelationshipData

    // Try to resume a saved session for today
    const saved = loadSession(todayDate)
    if (saved) {
      gameState.value = saved
      if (saved.completed) {
        phase.value = 'landing'
        void saveAttempt('datepick', saved.challengeDate, datepickAnswers(saved))
      } else if (saved.answers[saved.currentQuestion]) {
        phase.value = 'revealing'
      } else {
        phase.value = 'playing'
      }
    } else {
      const challenge = generateDatePickChallenge(todayDate, events.value)
      gameState.value = {
        challengeDate: todayDate,
        questions: challenge.questions,
        currentQuestion: 0,
        answers: [],
        completed: false,
      }
      phase.value = 'landing'
    }

    stats.value = loadStats()
    isLoading.value = false
  }

  function startChallenge() {
    phase.value = 'playing'
  }

  function pickAnswer(selectedIndex: number) {
    if (!gameState.value || phase.value !== 'playing') return

    const qIndex = gameState.value.currentQuestion
    const question = gameState.value.questions[qIndex]
    if (!question) return

    const isCorrect = selectedIndex === question.correctIndex

    gameState.value.answers[qIndex] = {
      questionIndex: qIndex,
      selectedIndex,
      isCorrect,
    }

    phase.value = 'revealing'
    saveSession(gameState.value)
  }

  function advanceFromReveal() {
    if (!gameState.value) return

    const nextIndex = gameState.value.currentQuestion + 1
    if (nextIndex >= gameState.value.questions.length) {
      // All questions answered
      gameState.value.completed = true
      saveSession(gameState.value)
      stats.value = recordCompletion(gameState.value)
      void saveAttempt('datepick', gameState.value.challengeDate, datepickAnswers(gameState.value))
      phase.value = 'complete'
    } else {
      gameState.value.currentQuestion = nextIndex
      phase.value = 'playing'
    }
  }

  // ── Learning feedback ──────────────────────────────────────────────────────
  /** Why a wrong year was wrong: what that year was, and how far off it is. Null when the answer was right. */
  function wrongChoiceNote(question: DatePickQuestion, selectedIndex: number | null): string | null {
    if (selectedIndex === null || selectedIndex === question.correctIndex) return null
    const chosen = question.choices[selectedIndex]
    return chosen === undefined ? null : describeWrongChoice(question, chosen, events.value)
  }

  /** Dated clues from the event's reviewed links, to help place it next time. */
  function cluesFor(eventId: string): string[] {
    return placementClues(eventId, relationships.value, allEvents.value, spans.value)
  }

  const eventById = (id: string) => allEvents.value.find((e) => e.id === id) ?? null

  return {
    // state
    events,
    gameState,
    phase,
    isLoading,
    stats,
    // computed
    currentQuestion,
    currentAnswer,
    score,
    isComplete,
    progress,
    // actions
    init,
    startChallenge,
    pickAnswer,
    advanceFromReveal,
    wrongChoiceNote,
    cluesFor,
    eventById,
  }
})
