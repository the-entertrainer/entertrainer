import { readdir, readFile } from 'node:fs/promises'
import { join, relative } from 'node:path'

/**
 * Site guardrail.
 *
 * Rejects Unicode emoji in rendered source and uncontrolled `<img>` elements
 * outside the explicitly approved pages/components.
 */
const root = process.cwd()
const sourceRoots = ['pages', 'components', 'app', 'content', 'assets']
const allowedImageFiles = new Set([
  'components/ed/Preloader.vue',
  'components/ed/CardArt.vue'
])
const emoji = /[\u{1F000}-\u{1FAFF}]/u
const issues = []

async function collect(directory) {
  const absolute = join(root, directory)
  const entries = await readdir(absolute, { withFileTypes: true }).catch(() => [])
  const files = []
  for (const entry of entries) {
    const path = join(absolute, entry.name)
    if (entry.isDirectory()) files.push(...await collect(relative(root, path)))
    if (entry.isFile() && /\.(vue|ts|html|css)$/.test(entry.name)) files.push(path)
  }
  return files
}

for (const directory of sourceRoots) {
  for (const file of await collect(directory)) {
    const text = await readFile(file, 'utf8')
    const path = relative(root, file)
    if (emoji.test(text)) issues.push(`${path}: Unicode emoji is prohibited in interface source.`)
    if (/<img\b/.test(text) && !allowedImageFiles.has(path)) issues.push(`${path}: rendered <img> elements must be replaced by drawn art.`)
  }
}

// Cards are dealt newest first, so every film needs a real time.
const films = await readFile(join(root, 'content/films.ts'), 'utf8')
for (const [, slug, next] of films.matchAll(/^    slug: '([^']+)',\n(.*)$/gm)) {
  const at = next.match(/^    updated: '(\d{4}-\d\d-\d\dT\d\d:\d\dZ)',$/)
  if (!at || Number.isNaN(Date.parse(at[1]))) issues.push(`content/films.ts: ${slug} needs \`updated: 'YYYY-MM-DDTHH:MMZ'\` right under its slug.`)
}

if (issues.length) {
  console.error('Site check failed:\n' + issues.map(issue => `- ${issue}`).join('\n'))
  process.exitCode = 1
} else {
  console.log('Site check passed: no Unicode emoji and no uncontrolled rendered image elements.')
}
