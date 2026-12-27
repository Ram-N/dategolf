import { describe, it, expect } from 'vitest'
import { buildShareText, shareOptions } from '../sharing'
import type { GameState, HoleResult } from '@/types'

const hole = (penalty: number, isGolden: boolean): HoleResult => ({
  holeIndex: 0,
  targetYear: 1410,
  eventId: 'x',
  eventName: 'X',
  eventYear: 1410 + penalty,
  penalty,
  isOptimal: isGolden,
  isGolden,
  betterAlternatives: [],
})

const state = (holeResults: HoleResult[]): GameState => ({
  challengeId: 'c',
  challengeDate: '2026-11-17',
  targetYears: [],
  currentHole: holeResults.length,
  usedEventIds: [],
  holeResults,
  totalScore: holeResults.reduce((t, r) => t + r.penalty, 0),
  completed: true,
})

describe('buildShareText()', () => {
  it('shows a star for golden holes in place of the colour square', () => {
    const text = buildShareText(state([hole(43, true), hole(5, false), hole(200, true), hole(200, false)]))
    expect(text).toContain('⭐ 🟩 ⭐ 🟥')
  })
})

describe('shareOptions()', () => {
  it('fills the standard GenWise share fields', () => {
    const o = shareOptions(state([hole(43, false), hole(5, false)]))
    expect(o).toMatchObject({ game: 'dategolf', date: '2026-11-17', score: 'Score 48 (lower is better)', perfect: false })
    expect(o.lines).toEqual(['+43 / +5'])
  })

  it('is perfect only when every hole is golden', () => {
    expect(shareOptions(state([hole(0, true), hole(3, true)])).perfect).toBe(true)
  })
})
