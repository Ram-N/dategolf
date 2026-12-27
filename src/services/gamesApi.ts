// Saves finished daily games to games-api (the shared GenWise backend) for signed-in players:
// streaks, the calendar, and every answer for item difficulty.
// Sign-in and the save itself come from games-api's auth.js (window.genwiseAuth); guests send nothing.
import type { GameState } from '@/types'
import type { DatePickGameState } from '@/types/datepick'

declare global {
  interface Window {
    genwiseAuth?: {
      recordAttempt(game: string, puzzleDate: string, answers: unknown[]): Promise<unknown>
      /** Newer auth.js only: the account's current streak, null when signed out */
      streak?(game: string): Promise<number | null>
    }
  }
}

export function datepickAnswers(state: DatePickGameState) {
  return state.questions.map((q, i) => {
    const selectedIndex = state.answers[i]?.selectedIndex ?? null
    return {
      event_id: q.eventId,
      year: q.eventYear,
      choices: q.choices,
      selected: selectedIndex === null ? null : (q.choices[selectedIndex] ?? null),
    }
  })
}

export function dategolfAnswers(state: GameState) {
  return state.holeResults.map((h) => ({
    target_year: h.targetYear,
    event_id: h.eventId,
    event_year: h.eventYear,
    best_penalty: Math.min(h.penalty, ...h.betterAlternatives.map((b) => b.penalty)),
  }))
}

/**
 * Records a completed daily puzzle. Safe to call again (games-api keeps the first), so it's also
 * called when a finished game is reloaded: that covers a failed save or a sign-in after playing.
 */
export async function saveAttempt(game: 'datepick' | 'dategolf', puzzleDate: string, answers: unknown[]) {
  if (answers.length === 0) return
  try {
    await window.genwiseAuth?.recordAttempt(game, puzzleDate, answers)
  } catch {
    // Offline or games-api down: the next load of the finished game retries.
  }
}
