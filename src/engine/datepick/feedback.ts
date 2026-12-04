import type { Event } from '@/types'
import type { RelationshipData, Span } from '@/types/dateflow'
import { formatEventYear, formatYear } from '@/utils/formatYear'
import { formatSpan, yearsBetween } from '../dateflow/durations'

/**
 * Learning feedback after a DatePick guess, built only from reviewed data (never invented text).
 * Pure TS — zero Vue/Pinia deps.
 */

/** Years between two years in either order; there is no year 0, so 1 BCE to 1 CE is one year. */
export const yearsApart = (a: number, b: number) => yearsBetween(Math.min(a, b), Math.max(a, b))

export interface WrongChoice {
  other: Event | null // the most important other event dated to the chosen year (wrong choices are other events' years)
  years: number // how far the chosen year is from the right one
  later: boolean // the right answer came after the chosen year
  about: boolean // either date is approximate, so the gap is only roughly known
}

export interface QuestionRef {
  eventId: string
  eventName: string
  eventYear: number
  eventApproximate?: boolean
}

export function wrongChoice(q: QuestionRef, chosenYear: number, events: Event[]): WrongChoice {
  const other =
    events
      .filter((e) => e.id !== q.eventId && e.year === chosenYear)
      .sort((a, b) => b.importance - a.importance)[0] ?? null
  return {
    other,
    years: yearsApart(chosenYear, q.eventYear),
    later: q.eventYear > chosenYear,
    about: !!q.eventApproximate || !!other?.approximate,
  }
}

/** "570 is the year of “Birth of Muhammad”. The right answer, 628, is 58 years later." */
export function describeWrongChoice(q: QuestionRef, chosenYear: number, events: Event[]): string {
  const w = wrongChoice(q, chosenYear, events)
  const n = `${w.about ? 'about ' : ''}${w.years} year${w.years === 1 ? '' : 's'}`
  const right = formatEventYear(q.eventYear, q.eventApproximate)
  if (!w.other) return `That's ${n} too ${w.later ? 'early' : 'late'}: the right answer is ${right}.`
  return (
    `${formatEventYear(chosenYear, w.other.approximate)} is the year of “${w.other.name}”. ` +
    `The right answer, ${right}, is ${n} ${w.later ? 'later' : 'earlier'}.`
  )
}

// Link types that place an event in time, in the order they help most: what it belonged to, what it
// started or ended, what came just before or after, then causes and influences.
const CLUE_ORDER = ['part_of', 'began', 'ended', 'preceded', 'triggered', 'contributed_to', 'enabled', 'evolved_into', 'influenced']

/**
 * Up to `limit` dated clues from the event's reviewed links, e.g.
 * "It is part of Ottoman Empire (1299 – 1922)" or "Thirty Years' War (1618 – 1648) preceded it".
 */
export function placementClues(
  eventId: string,
  relationships: RelationshipData,
  events: Event[],
  spans: Span[],
  limit = 3,
): string[] {
  const event = events.find((e) => e.id === eventId)
  if (!event) return []
  const evById = new Map(events.map((e) => [e.id, e]))
  const spById = new Map(spans.map((s) => [s.id, s]))
  const describe = (id: string) => {
    const s = spById.get(id)
    // A person's life reads as "Mahatma Gandhi's life" ("It began Mahatma Gandhi" would be wrong)
    const name = s?.person && !s.name.startsWith('Life of') ? `${s.name}'s life` : s?.name
    if (s) return { text: `${name} (${formatSpan(s, formatYear)})`, year: s.startYear }
    const e = evById.get(id)
    if (e) return { text: `${e.name} (${formatEventYear(e.year, e.approximate)})`, year: e.year }
    return null
  }
  const clues: { order: number; distance: number; text: string }[] = []
  for (const l of relationships.links) {
    const order = CLUE_ORDER.indexOf(l.type)
    const type = relationships.types[l.type]
    if (order < 0 || !type) continue
    if (l.source === eventId) {
      const other = describe(l.target)
      if (other) clues.push({ order, distance: Math.abs(other.year - event.year), text: `It ${type.label} ${other.text}` })
    } else if (l.target === eventId && l.type !== 'part_of') {
      const other = describe(l.source)
      if (other) clues.push({ order, distance: Math.abs(other.year - event.year), text: `${other.text} ${type.label} it` })
    }
  }
  return clues
    .sort((a, b) => a.order - b.order || a.distance - b.distance)
    .slice(0, limit)
    .map((c) => c.text)
}
