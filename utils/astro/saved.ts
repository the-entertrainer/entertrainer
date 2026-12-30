/** Your birth details and today's wish, kept in this browser and sent nowhere. */
import type { Birth, Place } from './engine'

export interface Saved { birth: Birth; here: Place; wish?: { date: string; text: string } }
const KEY = 'entertrainer.astroclock'
export function load(): Saved | null {
  try {
    const s = JSON.parse(localStorage.getItem(KEY) || 'null') as Saved | null
    return s?.birth?.date && s.birth.place?.zone && s.here?.zone ? s : null
  } catch { return null }
}
export function save(s: Saved) { try { localStorage.setItem(KEY, JSON.stringify(s)) } catch { /* private mode: it lasts until you leave */ } }
export function forget() { try { localStorage.removeItem(KEY) } catch { /* nothing kept */ } }
