import { writeFile } from 'node:fs/promises'
import { Resvg } from '@resvg/resvg-js'
import { buildSnakeIconSvg } from '../utils/brandMark.ts'

const svg = (options) => buildSnakeIconSvg(options)
const png = (source, size) => new Resvg(source, { fitTo: { mode: 'width', value: size } }).render().asPng()
const save = (name, data) => writeFile(new URL(`../public/${name}`, import.meta.url), data)

// Small sizes: no paint, heavier line, so the coil reads in a browser tab.
const faviconSvg = svg({ paint: false, weight: 6, title: 'Entertrainer' })
await save('favicon.svg', faviconSvg + '\n')
await save('safari-pinned-tab.svg', svg({ bg: 'transparent', body: '#000000', paint: false, weight: 5 }) + '\n')

await save('brand/icon-180.png', png(svg({ rounded: false }), 180))
await save('brand/icon-192.png', png(svg(), 192))
await save('brand/icon-512.png', png(svg(), 512))
await save('brand/maskable-512.png', png(svg({ maskable: true }), 512))
await save('mstile-150x150.png', png(svg({ rounded: false }), 150))

const targets = [
  ['favicon-16x16.png', 16],
  ['favicon-32x32.png', 32]
]

const rendered = []
for (const [filename, size] of targets) {
  const data = png(svg({ paint: false, weight: size === 16 ? 10 : 7 }), size)
  await save(filename, data)
  rendered.push({ size, png: data })
}

const header = Buffer.alloc(6)
header.writeUInt16LE(0, 0)
header.writeUInt16LE(1, 2)
header.writeUInt16LE(rendered.length, 4)

const directory = Buffer.alloc(rendered.length * 16)
let offset = header.length + directory.length
for (const [index, { size, png }] of rendered.entries()) {
  const pointer = index * 16
  directory[pointer] = size === 256 ? 0 : size
  directory[pointer + 1] = size === 256 ? 0 : size
  directory[pointer + 2] = 0
  directory[pointer + 3] = 0
  directory.writeUInt16LE(1, pointer + 4)
  directory.writeUInt16LE(32, pointer + 6)
  directory.writeUInt32LE(png.length, pointer + 8)
  directory.writeUInt32LE(offset, pointer + 12)
  offset += png.length
}

await writeFile(new URL('../public/favicon.ico', import.meta.url), Buffer.concat([header, directory, ...rendered.map(({ png }) => png)]))
console.log('Refreshed favicons, app icons and tiles from utils/brandMark.ts.')
