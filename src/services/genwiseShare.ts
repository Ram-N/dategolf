// The standard GenWise share message and its Share + Copy buttons (<genwise-share>) come from
// games-api's share.js, so every game shares the same way and links back to games.genwise.in.
import { reactive } from 'vue'

export interface ShareOptions {
  game: 'dategolf' | 'datepick' | 'dateflow'
  score: string
  date?: string
  grid?: string
  perfect?: boolean
  /** Current daily streak; share.js shows it from 2 days up */
  streak?: number
  lines?: string[]
  url?: string
}

declare global {
  interface Window {
    genwiseShare?: { text(o: ShareOptions): string }
  }
}

// Signed-in players' streaks come from their account, fetched when the results screen opens
// (reactive, so the buttons' options pick it up when it arrives).
const accountStreaks = reactive<Partial<Record<ShareOptions['game'], number>>>({})

export function prefetchStreak(game: ShareOptions['game']) {
  window.genwiseAuth?.streak?.(game)
    .then((n) => { if (n != null) accountStreaks[game] = n })
    .catch(() => {})
}

/** Adds the account streak if known, else this device's. */
export function withStreak(o: ShareOptions, localStreak?: number): ShareOptions {
  return { ...o, streak: accountStreaks[o.game] ?? localStreak }
}

/** share.js's text, or a bare-bones one without it (tests, offline). */
export function shareText(o: ShareOptions): string {
  return window.genwiseShare?.text(o) ?? [o.score, o.grid, ...(o.lines ?? []), o.url].filter(Boolean).join('\n')
}

export async function copyText(text: string): Promise<boolean> {
  try {
    await navigator.clipboard.writeText(text)
    return true
  } catch {
    // Clipboard API needs a secure context (e.g. fails over http on a LAN IP)
    const ta = document.createElement('textarea')
    ta.value = text
    ta.style.position = 'fixed'
    ta.style.opacity = '0'
    document.body.appendChild(ta)
    ta.select()
    const ok = document.execCommand('copy')
    ta.remove()
    return ok
  }
}
