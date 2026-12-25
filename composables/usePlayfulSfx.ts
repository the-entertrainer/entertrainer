/**
 * Subtle Web Audio playful UI sound effects (opt-in via Sound toggle).
 * Zero external audio assets needed.
 */
let ctx: AudioContext | null = null

export function usePlayfulSfx() {
  const soundOn = useState<boolean>('sc-sound-on', () => false)

  function ensureCtx(): AudioContext | null {
    if (!import.meta.client || !soundOn.value) return null
    try {
      if (!ctx) ctx = new AudioContext()
      if (ctx.state === 'suspended') void ctx.resume()
      return ctx
    } catch {
      return null
    }
  }

  function tone(freq: number, endFreq: number, dur = 0.09, type: OscillatorType = 'triangle', gainPeak = 0.08) {
    const c = ensureCtx()
    if (!c) return
    const now = c.currentTime
    const osc = c.createOscillator()
    const g = c.createGain()
    osc.type = type
    osc.frequency.setValueAtTime(freq, now)
    osc.frequency.exponentialRampToValueAtTime(endFreq, now + dur)
    g.gain.setValueAtTime(0.0001, now)
    g.gain.linearRampToValueAtTime(gainPeak, now + 0.012)
    g.gain.exponentialRampToValueAtTime(0.0001, now + dur)
    osc.connect(g)
    g.connect(c.destination)
    osc.start(now)
    osc.stop(now + dur + 0.02)
  }

  function pop() { tone(420, 760, 0.085, 'sine', 0.09) }
  function boop() { tone(330, 580, 0.14, 'triangle', 0.11); setTimeout(() => tone(580, 880, 0.1, 'sine', 0.07), 55) }
  function hover() { tone(520, 620, 0.045, 'sine', 0.03) }
  function whoosh() { tone(240, 480, 0.18, 'triangle', 0.05) }

  function toggleSound() {
    soundOn.value = !soundOn.value
    if (soundOn.value) pop()
  }

  return { soundOn, toggleSound, pop, boop, hover, whoosh }
}
