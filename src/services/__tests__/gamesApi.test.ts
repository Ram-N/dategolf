import { describe, it, expect } from 'vitest'
import { datepickAnswers, dategolfAnswers } from '../gamesApi'
import type { GameState } from '@/types'
import type { DatePickGameState, DatePickQuestion } from '@/types/datepick'

const question = (eventId: string, eventYear: number, choices: number[]): DatePickQuestion => ({
  eventId,
  eventName: eventId,
  eventYear,
  description: '',
  categories: [],
  region: '',
  choices,
  correctIndex: choices.indexOf(eventYear),
})

describe('datepickAnswers', () => {
  it('sends the year picked (not its index), and null when unanswered', () => {
    const state: DatePickGameState = {
      challengeDate: '2026-12-23',
      questions: [question('a', 1789, [1776, 1789, 1815, 1848]), question('b', -221, [-44, -221, -336, -500])],
      currentQuestion: 1,
      answers: [
        { questionIndex: 0, selectedIndex: 0, isCorrect: false },
        { questionIndex: 1, selectedIndex: null, isCorrect: false },
      ],
      completed: true,
    }
    expect(datepickAnswers(state)).toEqual([
      { event_id: 'a', year: 1789, choices: [1776, 1789, 1815, 1848], selected: 1776 },
      { event_id: 'b', year: -221, choices: [-44, -221, -336, -500], selected: null },
    ])
  })
})

describe('dategolfAnswers', () => {
  it('sends the closest unused alternative as best_penalty, or the pick itself when it was best', () => {
    const state = {
      holeResults: [
        { holeIndex: 0, targetYear: 1500, eventId: 'x', eventName: 'X', eventYear: 1492, penalty: 8, isOptimal: false,
          betterAlternatives: [{ eventId: 'y', eventName: 'Y', eventYear: 1498, penalty: 2 }, { eventId: 'z', eventName: 'Z', eventYear: 1505, penalty: 5 }] },
        { holeIndex: 1, targetYear: -300, eventId: 'w', eventName: 'W', eventYear: -323, penalty: 23, isOptimal: true, betterAlternatives: [] },
      ],
    } as unknown as GameState
    expect(dategolfAnswers(state)).toEqual([
      { target_year: 1500, event_id: 'x', event_year: 1492, best_penalty: 2 },
      { target_year: -300, event_id: 'w', event_year: -323, best_penalty: 23 },
    ])
  })
})
