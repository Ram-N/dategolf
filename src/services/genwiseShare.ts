// The standard GenWise share message comes from games-api's share.js (window.genwiseShare),
// so every game's message has the same shape and links back to games.genwise.in.
// Without the script (tests, offline) a bare-bones text keeps sharing working.

export interface ShareOptions {
  game: 'dategolf' | 'datepick' | 'dateflow'
  score: string
  date?: string
  grid?: string
  perfect?: boolean
  lines?: string[]
  url?: string
}

export type ShareOutcome = 'shared' | 'cancelled' | 'copied' | 'error'

declare global {
  interface Window {
    genwiseShare?: {
      text(o: ShareOptions): string
      share(o: ShareOptions): Promise<ShareOutcome>
      copy(o: ShareOptions): Promise<boolean>
    }
  }
}

export function shareText(o: ShareOptions): string {
  return window.genwiseShare?.text(o) ?? [o.score, o.grid, ...(o.lines ?? []), o.url].filter(Boolean).join('\n')
}

export async function shareResult(o: ShareOptions): Promise<ShareOutcome> {
  if (window.genwiseShare) return window.genwiseShare.share(o)
  return (await copyText(shareText(o))) ? 'copied' : 'error'
}

export async function copyResult(o: ShareOptions): Promise<boolean> {
  return window.genwiseShare ? window.genwiseShare.copy(o) : copyText(shareText(o))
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
