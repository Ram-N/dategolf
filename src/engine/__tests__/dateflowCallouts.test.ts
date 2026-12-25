import { describe, expect, it } from 'vitest'
import { placeCallouts, type Box, type CalloutArea, type CalloutItem } from '../dateflow/callouts'

const area = (o: Partial<CalloutArea> = {}): CalloutArea => ({ width: 1000, top: 70, bottom: 500, h: 33, gap: 12, obstacles: [], ...o })
const dot = (x: number, y: number, w = 200): CalloutItem => ({ w, x, top: y - 5, bottom: y + 5, align: 'center' })
const around = (x: number, y: number): Box => ({ x: x - 11, y: y - 11, w: 22, h: 22 })
const hits = (a: Box, b: Box) => a.x < b.x + b.w && b.x < a.x + a.w && a.y < b.y + b.h && b.y < a.y + a.h

describe('placeCallouts', () => {
  it('sits centred just above its item when nothing is in the way', () => {
    const [p] = placeCallouts([dot(500, 300)], area({ obstacles: [around(500, 300)] }))
    expect(p).toEqual({ x: 400, y: 250, leader: { x: 500, y1: 283, y2: 294 } })
  })

  it('goes below when there is no room above', () => {
    const [p] = placeCallouts([dot(500, 100)], area())
    expect(p!.y).toBe(117)
  })

  it('goes below rather than cover a bar above it (The Pallavas, stop 4)', () => {
    const bar = { x: 330, y: 85, w: 760, h: 14 }
    const items: CalloutItem[] = [{ w: 205, x: 330, top: 85, bottom: 99, align: 'start' }, dot(650, 132, 318)]
    const obstacles = [bar, around(650, 132)]
    const boxes = placeCallouts(items, area({ width: 1090, obstacles })).map((p, i) => ({ x: p.x, y: p.y, w: items[i]!.w, h: 33 }))
    expect(hits(boxes[0]!, boxes[1]!)).toBe(false)
    for (const b of boxes) for (const o of obstacles) expect(hits(b, o)).toBe(false)
  })

  it('keeps several callouts at one point apart, and clear of those already placed', () => {
    const fixed = [{ x: 400, y: 250, w: 200, h: 33 }]
    const boxes = placeCallouts([dot(500, 300), dot(505, 300), dot(510, 300)], area({ fixed })).map((p) => ({ x: p.x, y: p.y, w: 200, h: 33 }))
    const all = [...fixed, ...boxes]
    all.forEach((a, i) => all.slice(i + 1).forEach((b) => expect(hits(a, b)).toBe(false)))
  })

  it('stays inside the chart at its edges', () => {
    for (const [x, y] of [[2, 80], [998, 495], [2, 495], [998, 80]] as const) {
      const [p] = placeCallouts([dot(x, y)], area())
      expect(p!.x).toBeGreaterThanOrEqual(4)
      expect(p!.x + 200).toBeLessThanOrEqual(996)
      expect(p!.y).toBeGreaterThanOrEqual(70)
      expect(p!.y + 33).toBeLessThanOrEqual(500)
    }
  })

  it('still gives a place when everywhere is taken', () => {
    const [p] = placeCallouts([dot(500, 300)], area({ obstacles: [{ x: 0, y: 0, w: 1000, h: 600 }] }))
    expect(p!.y).toBeGreaterThanOrEqual(70)
  })
})
