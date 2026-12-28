/**
 * The 1200x630 share card, as a satori tree. Shared by the static home card
 * (scripts/build-og-card.mjs) and /api/social-card. No imports on purpose, so
 * both Node and Nitro can load it.
 */
type Card = {
  label: string
  title: string
  description: string
  name: string
  logo: string
  colors: { paper: string; ink: string; soft: string; sky: string; skin: string }
  /** JPEG or PNG data URI; fills the right side. */
  portrait?: string
}

export function brandCardTree(card: Card) {
  const el = (type: string, style: Record<string, unknown>, ...children: unknown[]) => ({
    type,
    props: { style: { display: 'flex', ...style }, children: children.length === 1 ? children[0] : children }
  })
  const img = (src: string, width: number, height: number, style: Record<string, unknown> = {}) => ({
    type: 'img',
    props: { src, width, height, style }
  })
  const { colors: c, portrait } = card
  const size = card.title.length > 60 ? 52 : card.title.length > 36 ? 62 : 80

  return el('div', { width: 1200, height: 630, backgroundColor: c.paper, color: c.ink, fontFamily: 'Archivo', position: 'relative', overflow: 'hidden' },
    portrait
      ? img(portrait, 630, 630, { position: 'absolute', right: 0, top: 0 })
      : el('div', { position: 'absolute', right: -140, top: -160, width: 520, height: 520, borderRadius: 999, backgroundColor: c.sky, opacity: 0.6 }),
    el('div', { position: 'absolute', left: 0, top: 0, width: portrait ? 640 : 1000, height: 630, padding: '56px 0 56px 64px', flexDirection: 'column', justifyContent: 'space-between' },
      el('div', { alignItems: 'center', gap: 14 },
        img(card.logo, 64, 64),
        el('div', { fontWeight: 800, fontSize: 40, letterSpacing: '-0.055em' }, card.name)
      ),
      el('div', { flexDirection: 'column', gap: 20 },
        el('div', { fontSize: 18, fontWeight: 700, letterSpacing: '0.14em', textTransform: 'uppercase', color: c.skin }, card.label),
        el('div', { fontFamily: 'Fraunces', fontSize: size, fontWeight: 700, lineHeight: 1, letterSpacing: '-0.035em' }, card.title),
        el('div', { fontSize: 25, lineHeight: 1.4, color: c.soft, maxWidth: portrait ? 500 : 780 }, card.description)
      ),
      el('div', { fontSize: 18, fontWeight: 700, letterSpacing: '0.12em' }, 'WWW.ENTERTRAINER.IN')
    )
  )
}
