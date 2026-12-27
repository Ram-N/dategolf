import type { ShareOptions } from '@/services/genwiseShare'
import type { GameId } from '@/engine/dateflow/games/rounds'

// DateFlow games: today's daily scores (no streaks yet) and share text.

const scoreKey = (game: GameId, date: string) => `dateflow:daily:${game}:${date}`

export function loadDailyScore(game: GameId, date: string): number | null {
  try {
    const raw = localStorage.getItem(scoreKey(game, date))
    return raw === null ? null : Number(raw)
  } catch {
    return null
  }
}

/** Keeps the first completed attempt of the day. */
export function saveDailyScore(game: GameId, date: string, score: number) {
  try {
    if (localStorage.getItem(scoreKey(game, date)) === null) localStorage.setItem(scoreKey(game, date), String(score))
  } catch {
    // storage unavailable — score just won't show on the hub
  }
}

/** One DateFlow round in the standard GenWise share format. */
export function gameShareOptions(title: string, date: string | null, results: boolean[]): ShareOptions {
  const score = results.filter(Boolean).length
  return {
    game: 'dateflow',
    date: date ?? undefined,
    score: `${title}${date ? '' : ' (practice)'}: ${score}/${results.length}`,
    perfect: score === results.length,
    grid: results.map((r) => (r ? '🟩' : '🟥')).join(''),
  }
}
