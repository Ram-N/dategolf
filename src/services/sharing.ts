import type { GameState } from '@/types'
import { penaltyTier, TIER_EMOJI } from '@/utils/penaltyTier'
import { isGolden } from '@/engine/gameEngine'
import { copyResult as copy, shareResult as share, shareText, withStreak, type ShareOptions } from '@/services/genwiseShare'

// copyText moved to genwiseShare; re-exported for the DateFlow panels that copy links
export { copyText } from '@/services/genwiseShare'

export function shareOptions(state: GameState): ShareOptions {
  // A golden hole shows a star in place of its colour square
  const holes = state.holeResults
    .map(r => (isGolden(r) ? '⭐' : TIER_EMOJI[penaltyTier(r.penalty)]))
    .join(' ')
  return {
    game: 'dategolf',
    date: state.challengeDate,
    score: `Score ${state.totalScore} (lower is better)`,
    perfect: state.holeResults.length > 0 && state.holeResults.every(isGolden),
    grid: holes,
    lines: [state.holeResults.map(r => `+${r.penalty}`).join(' / ')],
  }
}

export const buildShareText = (state: GameState) => shareText(shareOptions(state))
export const copyResult = (state: GameState, streak?: number) => copy(withStreak(shareOptions(state), streak))
export const shareResult = (state: GameState, streak?: number) => share(withStreak(shareOptions(state), streak))
