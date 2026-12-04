import { describe, it, expect } from 'vitest'
import { describeWrongChoice, placementClues, wrongChoice, yearsApart } from '../datepick/feedback'
import type { Event } from '@/types'
import type { RelationshipData, Span } from '@/types/dateflow'

const make = (id: string, year: number, extra: Partial<Event> = {}): Event => ({
  id,
  name: id,
  year,
  categories: ['Politics'],
  region: 'Europe',
  aliases: [],
  description: '',
  difficulty: 'medium',
  importance: 4,
  ...extra,
})

const zero = make('zero', 628, { name: 'Brahmagupta Sets Out the Rules for Zero' })
const events = [
  zero,
  make('muhammad-born', 570, { name: 'Birth of Muhammad', importance: 3 }),
  make('minor-570', 570, { name: 'Something Minor', importance: 2 }),
  make('kadesh', -1274, { name: 'Battle of Kadesh', approximate: true }),
  make('vienna', 1683, { name: 'Ottoman Siege of Vienna Fails' }),
  make('karlowitz', 1699, { name: 'Treaty of Karlowitz Signed' }),
]
const q = (e: Event) => ({ eventId: e.id, eventName: e.name, eventYear: e.year, eventApproximate: e.approximate })

describe('yearsApart', () => {
  it('skips the missing year 0, in either order', () => {
    expect(yearsApart(-1, 1)).toBe(1)
    expect(yearsApart(14, -44)).toBe(57)
    expect(yearsApart(628, 570)).toBe(58)
  })
})

describe('wrongChoice', () => {
  it('names the most important event of the chosen year', () => {
    const w = wrongChoice(q(zero), 570, events)
    expect(w.other?.id).toBe('muhammad-born')
    expect(w).toMatchObject({ years: 58, later: true, about: false })
  })

  it('is approximate when the question is', () => {
    expect(wrongChoice(q(events[3]!), -1473, events).about).toBe(true)
  })
})

describe('describeWrongChoice', () => {
  it('says what the chosen year was and how far off it is', () => {
    expect(describeWrongChoice(q(zero), 570, events)).toBe(
      '570 is the year of “Birth of Muhammad”. The right answer, 628, is 58 years later.',
    )
  })

  it('falls back to the gap for a year no event has', () => {
    expect(describeWrongChoice(q(zero), 678, events)).toBe(
      "That's 50 years too late: the right answer is 628.",
    )
  })

  it('rounds nothing but says "about" for a c. date', () => {
    expect(describeWrongChoice(q(events[3]!), -1473, events)).toBe(
      "That's about 199 years too early: the right answer is c. 1274 BCE.",
    )
  })
})

describe('placementClues', () => {
  const spans: Span[] = [
    {
      id: 'ottoman', name: 'Ottoman Empire', startYear: 1299, endYear: 1922, description: '',
      categories: [], region: 'Europe', importance: 8, kind: 'state', approximate: true,
    },
  ]
  const rel: RelationshipData = {
    types: {
      part_of: { label: 'is part of', inverse: 'includes', causal: false, story: 'frame' },
      preceded: { label: 'preceded', inverse: 'followed', causal: false, story: 'sequence' },
      opposed: { label: 'opposed', inverse: 'opposed', causal: false, story: 'context' },
    },
    links: [
      { source: 'vienna', type: 'preceded', target: 'karlowitz', why: '' },
      { source: 'vienna', type: 'part_of', target: 'ottoman', why: '' },
      { source: 'karlowitz', type: 'opposed', target: 'vienna', why: '' },
    ],
  }

  it('puts what it belongs to first, with dates, and skips types that place nothing', () => {
    expect(placementClues('vienna', rel, events, spans)).toEqual([
      'It is part of Ottoman Empire (c. 1299 – c. 1922)',
      'It preceded Treaty of Karlowitz Signed (1699)',
    ])
  })

  it('reads links into the event from the other side', () => {
    expect(placementClues('karlowitz', rel, events, spans)).toEqual(['Ottoman Siege of Vienna Fails (1683) preceded it'])
  })

  it("names a person's life as a life", () => {
    const life: Span = {
      id: 'gandhi', name: 'Mahatma Gandhi', startYear: 1869, endYear: 1948, description: '',
      categories: [], region: 'South Asia', importance: 9, kind: 'period', person: true,
    }
    const born = make('gandhi-born', 1869)
    const r: RelationshipData = {
      types: { began: { label: 'began', inverse: 'began with', causal: false, story: 'frame' } },
      links: [{ source: 'gandhi-born', type: 'began', target: 'gandhi', why: '' }],
    }
    expect(placementClues('gandhi-born', r, [born], [life])).toEqual(["It began Mahatma Gandhi's life (1869 – 1948)"])
  })

  it('respects the limit', () => {
    expect(placementClues('vienna', rel, events, spans, 1)).toHaveLength(1)
  })
})
