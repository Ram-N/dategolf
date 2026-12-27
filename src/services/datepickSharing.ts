import type { DatePickGameState } from '@/types/datepick'
import { copyResult as copy, shareResult as share, shareText, withStreak, type ShareOptions } from '@/services/genwiseShare'

export function shareOptions(state: DatePickGameState): ShareOptions {
  const score = state.answers.filter((a) => a.isCorrect).length
  const total = state.questions.length
  return {
    game: 'datepick',
    date: state.challengeDate,
    score: `${score}/${total}`,
    perfect: score === total,
    grid: state.answers.map((a) => (a.isCorrect ? '🟩' : '🟥')).join(''),
  }
}

export const buildShareText = (state: DatePickGameState) => shareText(shareOptions(state))
export const copyResult = (state: DatePickGameState, streak?: number) => copy(withStreak(shareOptions(state), streak))
export const shareResult = (state: DatePickGameState, streak?: number) => share(withStreak(shareOptions(state), streak))
