// Saves finished daily games to games-api (the shared GenWise backend) for signed-in players:
// streaks, the calendar, and every answer for item difficulty (notes: item-difficulty.md).
// Signed-out players and guests send nothing. Sign-in itself comes from games-api's auth.js.
import type { GameState } from '@/types'
import type { DatePickGameState } from '@/types/datepick'

const API_URL = import.meta.env.VITE_GAMES_API_URL ?? 'https://games-api.genwise.in'

declare global {
  interface Window {
    genwiseAuth?: { ready: Promise<{ id: string; name: string } | null> }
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
  try {
    const user = await window.genwiseAuth?.ready
    if (!user || answers.length === 0) return
    await fetch(`${API_URL}/${game}/attempts`, {
      method: 'POST',
      credentials: 'include',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ puzzle_date: puzzleDate, answers }),
    })
  } catch {
    // Offline or games-api down: the next load of the finished game retries.
  }
}
