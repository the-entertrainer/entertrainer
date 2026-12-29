/**
 * Makes the voice and the painted Naveens on Sogni, on the Unlimited plan.
 *
 *   npm i --no-save @sogni-ai/sogni-client
 *   SOGNI_API_KEY=... node studio/about/sogni.mjs voice OUT RECORDING.wav "exact words in it"   the script in his voice
 *   SOGNI_API_KEY=... node studio/about/sogni.mjs paint OUT      his photograph as artwork, one still a style
 *   SOGNI_API_KEY=... node studio/about/sogni.mjs move OUT WORK/opening.wav   the stills, talking
 *
 * billingMode is always 'subscription': a job the plan does not cover is refused, never charged.
 * Everything goes through workflows over plain HTTPS, so it runs where web sockets are blocked.
 */
import { randomUUID } from 'node:crypto'
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { SogniClient } from '@sogni-ai/sogni-client'

const [what, out, audio, words] = process.argv.slice(2), here = dirname(fileURLToPath(import.meta.url))
const sogni = await SogniClient.createInstance({ appId: 'film-studio', network: 'fast', apiKey: process.env.SOGNI_API_KEY, disableSocket: true })
mkdirSync(out, { recursive: true })
const rest = (ms) => new Promise((r) => setTimeout(r, ms))

async function upload(file, kind) {
  const contentType = kind === 'image' ? (file.endsWith('png') ? 'image/png' : 'image/jpeg') : 'audio/wav'
  const at = { jobId: randomUUID(), contentType, ...(kind === 'image' ? { imageId: randomUUID(), type: 'referenceImage' } : { type: 'referenceAudio' }) }
  const url = kind === 'image' ? await sogni.projects.uploadUrl(at) : await sogni.projects.mediaUploadUrl(at)
  const put = await fetch(url, { method: 'PUT', headers: { 'content-type': contentType }, body: readFileSync(file) })
  if (!put.ok) throw new Error(`${file} did not upload: ${put.status}`)
  return { kind, type: kind, role: 'reference', url: kind === 'image' ? await sogni.projects.downloadUrl(at) : await sogni.projects.mediaDownloadUrl(at) }
}
/** Runs one tool, waits, and saves what it made. The plan holds few jobs at once, so a full queue waits. */
async function run(name, toolName, args, ext, mediaReferences) {
  for (;;) {
    let w = await sogni.workflows.start({ tokenType: 'spark', billingMode: 'subscription', mediaReferences, input: { title: name, steps: [{ id: 'a', toolName, arguments: args }] } })
    while (!['completed', 'failed', 'cancelled'].includes(w.status)) { await rest(3000); w = await sogni.workflows.get(w.workflowId) }
    const said = JSON.stringify(w)
    if (/maximum queued jobs/.test(said)) { await rest(9000); continue }
    if (w.status !== 'completed') throw new Error(`${name}: ${said.match(/"message":"[^"]+/)?.[0]}`)
    // The answer lists what we sent as well, so keep only what was made.
    const sent = new Set((mediaReferences ?? []).map((m) => m.url.split('?')[0]))
    const made = [...new Set(said.match(/https:\/\/[^"\\ ]+/g))].filter((u) => u.split('?')[0].endsWith(ext) && !sent.has(u.split('?')[0]))
    for (const [i, u] of made.entries()) { const r = await fetch(u); if (r.ok) writeFileSync(join(out, `${name}${i ? `-${i + 1}` : ''}${ext}`), Buffer.from(await r.arrayBuffer())); else console.log(name, 'was not stored', r.status) }
    return console.log(name, 'done')
  }
}

const STYLES = {
  hero: 'a frame from a hand painted animated film: thick opaque gouache brushwork, visible paper grain, simplified shapes, dark brush outline, painted warm wooden wall behind',
  clay: 'a frame from a stop motion clay animation: a plasticine puppet of the man with fingerprints in the clay, round simplified head, big eyes, on a small handmade set',
  comic: 'a 1960s comic book panel: heavy black ink, halftone dots, flat red, yellow and blue',
  anime: 'a frame of 1990s hand drawn cel anime: clean ink line, two tone cel shading, large expressive eyes, painted sky background',
  // These two are drawn from hero, which takes them further from the photograph.
  woodcut: 'a flat Japanese woodblock print: a few flat ink colours, bold carved black outline, no shading on the face, big curling blue sea waves behind',
  kerala: 'a flat traditional Kerala temple mural figure: bold black outline, long almond shaped eyes, flat ochre, brick red and leaf green areas, floral border, no shading at all'
}
// RECORDING is 15 to 28 clean seconds of him, and stays out of the repository.
const LINES = {
  open: "Hey y'all, I'm Naveen. I love design. This is why I can never pick just one version of anything. Hmm... let's go with this one. There. Hello again.",
  hotel: "I started out in a hotel, cleaning rooms. Nobody notices a clean room. They just feel looked after. You don't see that the cleaning has been done. I still think that's the best description of design. And I love stories. A good one gets in before you decide to listen.",
  mind: "And I love cognitive science. What your mind holds on to, and what it lets go. And I love methods. Basically, the science of learning. No, wait. The science of knowing. You can learn a thing, and still not know it. As I always believe, if you don't know what the verse means, what will you do with the verse?",
  methods: "And I love methods. Basically, the science of learning.\n\nNo... no, wait.\n\nThe science of knowing.\n\nYou can learn a thing... and still not know it."
}
if (what === 'voice') {
  const him = await upload(audio, 'audio')
  for (const [name, prompt] of Object.entries(LINES)) await run(name, 'generate_speech', { prompt, model: 'clone', voiceSourceIndex: -1, voiceTranscript: words, language: 'english', numberOfVariations: 3 }, '.wav', [him])
}
if (what === 'paint') {
  const photo = await upload(join(here, 'naveen.jpg'), 'image')
  for (const [name, look] of Object.entries(STYLES)) {
    const from = ['woodcut', 'kerala'].includes(name) ? await upload(join(out, 'hero.png'), 'image') : photo
    await run(name, 'edit_image', { model: 'flux-3-klein', sourceImageIndex: -1, width: 1280, height: 960, prompt: `Redraw this whole picture as ${look}. It must read instantly as artwork and never as a photograph. Keep the man recognisable: same face shape, short dark curly hair, full moustache and beard, deep brown skin, blue grey blazer, black shirt with white buttons, holding a black microphone at his chest, same pose, whole head in frame. He looks straight at the viewer, mouth closed, small friendly smile. No words or letters.` }, '.png', [from])
  }
}
if (what === 'move') {
  const voice = await upload(audio, 'audio')
  for (const name of Object.keys(STYLES)) {
    if (!existsSync(join(out, `${name}.png`)) || existsSync(join(out, `${name}.mp4`))) continue
    const hero = name === 'hero'
    await run(name, 'sound_to_video', { videoModel: 'ltx25-ia2v', audioSourceIndex: 0, sourceImageIndex: -1, targetResolution: hero ? 720 : 480, ...(hero ? { duration: 14 } : { audioStart: 4, duration: 9.5 }),
      prompt: 'Animated film. The drawn man talks to the viewer with a warm, relaxed smile, his lips following the speech exactly. Small natural head nods, blinks, raised eyebrows on the important words, shoulders and the hand with the microphone moving a little as he speaks. When there is no speech his mouth is closed and he looks around with curiosity, thinking. The artwork keeps its hand made texture and line in every frame, gently redrawn like traditional animation. The camera is locked off. The art style never changes and never becomes a photograph.',
      negativePrompt: 'photorealistic, live action, real skin, camera movement, zoom, cut, text, subtitles, extra fingers, morphing' }, '.mp4', [await upload(join(out, `${name}.png`), 'image'), voice])
  }
}
process.exit(0)
