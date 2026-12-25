/** Placing callouts (the labels of highlighted items) so they cover neither each other nor a highlighted item. */

export interface Box { x: number; y: number; w: number; h: number }

/** A callout to place: its width, and the item it points to. */
export interface CalloutItem {
  w: number
  x: number // the item's middle ('center') or its left end ('start')
  top: number
  bottom: number
  align: 'center' | 'start'
}

export interface CalloutPlace {
  x: number
  y: number
  leader: { x: number; y1: number; y2: number } // the pointer, from the callout to the item
}

export interface CalloutArea {
  width: number
  top: number // callouts stay between top and bottom
  bottom: number
  h: number // a callout's height
  gap: number // between a callout and its item: room for the pointer
  obstacles: Box[] // highlighted bars and dots
  fixed?: Box[] // callouts already placed
}

const MARGIN = 4 // clear space around a callout
const STEP = 6 // px between the heights tried
const REACH = 300 // px: the furthest a callout goes from its item
const SIDE_COST = 14 // moving sideways costs as much as this many px of distance
const CROSS_COST = 500 // a pointer running through another callout
const HIT_COST = 10_000 // covering something: only when nowhere is free

/** Area shared by two boxes, counting the margin; 0 when clear of each other. */
function shared(a: Box, b: Box): number {
  const w = Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x) + MARGIN
  const h = Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y) + MARGIN
  return w > 0 && h > 0 ? w * h : 0
}

const clamp = (v: number, lo: number, hi: number) => Math.min(Math.max(v, lo), hi)

/**
 * Place callouts in turn, each at the nearest free spot: above its item, else below, further away or shifted
 * sideways as needed. If nowhere is free, the spot that covers least. Earlier callouts have first choice.
 */
export function placeCallouts(items: CalloutItem[], area: CalloutArea): CalloutPlace[] {
  const placed: Box[] = [...(area.fixed ?? [])]
  const pointers: Box[] = []
  return items.map((it) => {
    const maxX = Math.max(4, area.width - it.w - 4)
    const home = it.align === 'center' ? it.x - it.w / 2 : it.x
    const px = clamp(it.align === 'center' ? it.x : it.x + 10, 12, Math.max(12, area.width - 12))
    // Shifted, the pointer still leaves from the callout: near its left end, or near its right end
    const xs = [...new Set([home, px - 14, px - it.w + 14].map((x) => clamp(x, 4, maxX)))]
    let best: { cost: number; place: CalloutPlace; box: Box; pointer: Box } | null = null
    for (const above of [true, false]) {
      for (let away = 0; away <= REACH; away += STEP) {
        const wanted = above ? it.top - area.gap - area.h - away : it.bottom + area.gap + away
        // Keep one spot even when neither side has room: inside the chart, touching whatever is there
        const y = clamp(wanted, area.top, Math.max(area.top, area.bottom - area.h))
        const outside = y !== wanted
        if (outside && away > 0) break
        xs.forEach((x, i) => {
          const box = { x, y, w: it.w, h: area.h }
          const lx = clamp(px, x + 8, x + it.w - 8)
          const leader = above ? { x: lx, y1: y + area.h, y2: it.top - 1 } : { x: lx, y1: it.bottom + 1, y2: y }
          const pointer = { x: lx, y: Math.min(leader.y1, leader.y2), w: 0, h: Math.abs(leader.y2 - leader.y1) }
          const covers = [...placed, ...area.obstacles].reduce((sum, b) => sum + shared(box, b), 0)
          const crosses = placed.filter((b) => shared(pointer, b) > 0).length + pointers.filter((p) => shared(box, p) > 0).length
          const cost = (covers ? HIT_COST + covers : 0) + (outside ? HIT_COST / 2 : 0) + crosses * CROSS_COST + away + (i ? SIDE_COST : 0)
          if (!best || cost < best.cost) best = { cost, place: { x, y, leader }, box, pointer }
        })
      }
    }
    const b = best! as { place: CalloutPlace; box: Box; pointer: Box }
    placed.push(b.box)
    pointers.push(b.pointer)
    return b.place
  })
}
