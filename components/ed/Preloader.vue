<script setup lang="ts">
/**
 * Home ident, once per tab session (app.vue owns the gate).
 *
 * The ORIGINAL snake animation, restored faithfully from its 60
 * frames: a gold tapered snake starts as a tiny head at the bottom,
 * coils itself inward (outer ring, then inner ring, then the
 * straight bar of the e), breathes with a slow scale pulse, and
 * flicks its red tongue once near the end. No sun disc, no
 * wordmark, black #161618 stage in both themes — that is the ident
 * as it was. Presentation is the original too: clamp(132px, 28vw,
 * 180px), pop 0.92 -> 1 over 0.48s, soft gold glow, hold 1850ms,
 * lift fading and scaling to 1.04 over 0.42s.
 *
 * It is redrawn as inline SVG because the original 773KB animated
 * WebP is binary and cannot travel through the text-only push
 * route; a base64 copy would be ~660KB of text. The body is a
 * tapered filled path measured from the original frames, revealed
 * by a mask that follows the same centreline the head travels.
 *
 * Guardrails that do not change the look: a pure-CSS failsafe
 * lifts the overlay if hydration never runs, a safety timer caps
 * the hold, and reduced motion gets the finished snake, still.
 */
const emit = defineEmits<{ complete: [] }>()
const leaving = ref(false)
const maskEl = ref<SVGPathElement | null>(null)
const headEl = ref<SVGGElement | null>(null)
const headGrowEl = ref<SVGGElement | null>(null)
const tongueEl = ref<SVGPathElement | null>(null)
const breatheEl = ref<SVGGElement | null>(null)
let raf = 0
let t1: ReturnType<typeof setTimeout> | undefined
let t2: ReturnType<typeof setTimeout> | undefined
let t3: ReturnType<typeof setTimeout> | undefined

function finish() {
  if (leaving.value) return
  leaving.value = true
  t2 = setTimeout(() => emit('complete'), 420)
}

// One JS timeline drives coil reveal, travelling head, breathing and
// tongue together, so they can never drift apart (SMIL animateMotion
// proved unreliable). Easing matches cubic-bezier(0.25, 0.6, 0.35, 1).
function ease(x: number) {
  // cubic-bezier(0.25, 0.6, 0.35, 1) solved by bisection
  let lo = 0, hi = 1, t = x
  for (let i = 0; i < 24; i++) {
    const u = 1 - t
    const bx = 3 * u * u * t * 0.25 + 3 * u * t * t * 0.35 + t * t * t
    if (bx < x) lo = t; else hi = t
    t = (lo + hi) / 2
  }
  const u = 1 - t
  return 3 * u * u * t * 0.6 + 3 * u * t * t + t * t * t
}
function drive() {
  const mask = maskEl.value, head = headEl.value
  if (!mask || !head) return
  const len = mask.getTotalLength()
  const t0 = performance.now()
  const frame = (now: number) => {
    const el = now - t0
    const p = ease(Math.min(el / 720, 1))
    mask.style.strokeDashoffset = String(1 - p)
    const pt = mask.getPointAtLength(p * len)
    const ahead = mask.getPointAtLength(Math.min(p * len + 2, len))
    const behind = mask.getPointAtLength(Math.max(p * len - 2, 0))
    const ang = Math.atan2(ahead.y - behind.y, ahead.x - behind.x) * 180 / Math.PI
    head.setAttribute('transform', `translate(${pt.x} ${pt.y}) rotate(${ang})`)
    if (headGrowEl.value) headGrowEl.value.setAttribute('transform', `scale(${0.45 + 0.55 * p})`)
    if (breatheEl.value) {
      const b = el < 713 ? 1 : el < 1287 ? 1 + 0.018 * (el - 713) / 574
        : el < 1742 ? 1.018 - 0.032 * (el - 1287) / 455
        : 0.986 + 0.018 * Math.min((el - 1742) / 238, 1)
      breatheEl.value.setAttribute('transform', `translate(224 252) scale(${b}) translate(-224 -252)`)
    }
    if (tongueEl.value) {
      const tx = el < 1228 ? 0 : el < 1346 ? (el - 1228) / 118
        : el < 1663 ? 1 : el < 1782 ? 1 - (el - 1663) / 119 : 0
      tongueEl.value.setAttribute('transform', `translate(20 0) scale(${tx} 1) translate(-20 0)`)
      tongueEl.value.style.opacity = tx > 0 ? '1' : '0'
    }
    if (el < 1980) raf = requestAnimationFrame(frame)
  }
  raf = requestAnimationFrame(frame)
}

onMounted(() => {
  const reduced = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches ||
    document.documentElement.getAttribute('data-reduce-motion') === 'on'
  if (!reduced) drive()
  t1 = setTimeout(finish, reduced ? 240 : 1850)
  // Safety: whatever else happens, never sit on the home page.
  t3 = setTimeout(finish, 2600)
})
onBeforeUnmount(() => { clearTimeout(t1); clearTimeout(t2); clearTimeout(t3); cancelAnimationFrame(raf) })
</script>

<template>
  <div class="preloader" :class="{ 'is-leaving': leaving }" aria-hidden="true">
    <div class="pl__stage">
      <svg class="pl__snake" viewBox="0 0 480 480" role="presentation">
        <defs>
          <linearGradient id="pl-gold" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stop-color="#FFE27A" />
            <stop offset="0.55" stop-color="#FFD43B" />
            <stop offset="1" stop-color="#F7B733" />
          </linearGradient>
          <mask id="pl-reveal" maskUnits="userSpaceOnUse" x="0" y="0" width="480" height="480">
            <rect x="0" y="0" width="480" height="480" fill="#000" />
            <path
              ref="maskEl"
              class="pl__maskline"
              pathLength="1"
              d="M 218.9 404.5 L 211.3 403.9 L 203.7 402.8 L 196.2 401.3 L 188.9 399.2 L 181.6 396.8 L 174.5 394.0 L 167.6 390.8 L 160.8 387.4 L 154.2 383.6 L 147.7 379.6 L 141.5 375.1 L 135.6 370.3 L 129.9 365.1 L 124.6 359.6 L 119.6 353.8 L 114.8 347.7 L 110.4 341.5 L 106.2 335.0 L 102.3 328.4 L 98.7 321.6 L 95.5 314.6 L 92.8 307.4 L 90.6 300.0 L 88.8 292.5 L 87.4 285.0 L 86.3 277.4 L 85.6 269.8 L 85.2 262.1 L 85.0 254.5 L 85.1 246.9 L 85.5 239.3 L 86.3 231.8 L 87.5 224.3 L 89.0 216.8 L 90.9 209.5 L 93.1 202.2 L 95.7 195.1 L 98.7 188.1 L 102.0 181.3 L 105.7 174.7 L 109.6 168.3 L 113.9 162.1 L 118.5 156.2 L 123.4 150.5 L 128.6 145.1 L 134.1 140.0 L 139.8 135.2 L 145.7 130.7 L 151.9 126.6 L 158.3 122.8 L 164.8 119.4 L 171.5 116.3 L 178.4 113.6 L 185.4 111.2 L 192.5 109.3 L 199.6 107.7 L 206.9 106.5 L 214.2 105.6 L 221.5 105.2 L 228.9 105.2 L 236.3 105.6 L 243.6 106.4 L 250.9 107.6 L 258.1 109.2 L 265.2 111.2 L 272.2 113.6 L 279.1 116.4 L 285.8 119.6 L 292.4 123.1 L 298.7 127.1 L 304.8 131.4 L 310.7 136.1 L 316.2 141.1 L 321.5 146.5 L 326.4 152.2 L 331.0 158.2 L 335.3 164.4 L 339.2 170.8 L 342.8 177.4 L 346.1 184.2 L 349.0 191.1 L 351.5 198.2 L 353.7 205.3 L 355.6 212.6 L 357.1 219.9 L 358.3 227.3 L 359.2 234.7 L 359.7 242.1 L 360.0 249.5 L 359.9 257.0 L 359.2 264.4 L 358.0 271.7 L 356.3 278.9 L 354.1 285.9 L 351.4 292.7 L 348.4 299.3 L 345.0 305.7 L 341.2 311.7 L 337.1 317.5 L 332.8 323.0 L 328.3 328.3 L 323.5 333.2 L 318.6 337.9 L 313.5 342.3 L 308.4 346.5 L 303.1 350.5 L 297.7 354.3 L 292.3 357.8 L 286.8 361.3 L 281.3 364.5 L 275.4 367.2 L 269.4 369.5 L 263.3 371.1 L 257.0 372.3 L 250.7 373.0 L 244.5 373.3 L 238.2 373.1 L 232.1 372.5 L 226.0 371.5 L 220.0 370.2 L 214.2 368.6 L 208.6 366.7 L 203.0 364.6 L 197.7 362.3 L 192.4 359.9 L 187.3 357.3 L 182.3 354.5 L 177.4 351.8 L 172.6 348.9 L 167.9 345.9 L 163.4 342.5 L 159.2 338.7 L 155.3 334.6 L 151.7 330.2 L 148.5 325.6 L 145.6 320.8 L 143.0 315.8 L 140.8 310.7 L 138.8 305.5 L 137.2 300.2 L 135.8 295.0 L 134.7 289.7 L 133.9 284.4 L 133.2 279.2 L 132.7 274.0 L 132.4 268.9 L 132.2 263.8 L 132.0 258.7 L 132.0 253.7 L 132.1 248.6 L 132.4 243.6 L 132.9 238.6 L 133.7 233.7 L 134.7 228.7 L 136.0 223.9 L 137.5 219.1 L 139.3 214.4 L 141.3 209.9 L 143.5 205.4 L 146.0 201.1 L 148.6 196.9 L 151.5 192.8 L 154.6 188.9 L 157.8 185.2 L 161.3 181.7 L 164.9 178.4 L 168.6 175.2 L 172.6 172.3 L 176.6 169.6 L 180.8 167.1 L 185.1 164.8 L 189.5 162.7 L 194.0 160.8 L 198.5 159.2 L 203.2 157.7 L 207.9 156.5 L 212.7 155.6 L 217.5 154.8 L 222.4 154.4 L 227.3 154.2 L 232.2 154.3 L 237.1 154.6 L 242.0 155.3 L 246.9 156.2 L 251.7 157.4 L 256.4 158.9 L 261.1 160.7 L 265.6 162.8 L 270.1 165.2 L 274.3 167.8 L 278.5 170.6 L 282.6 173.7 L 286.5 176.9 L 290.3 180.3 L 293.9 183.9 L 297.4 187.7 L 300.7 191.6 L 303.8 195.8 L 306.7 200.1 L 309.3 204.6 L 311.8 209.2 L 314.0 214.0 L 316.0 218.9 L 317.7 223.9 L 319.1 229.0 L 320.3 234.3 L 321.2 239.5 L 321.7 244.9 L 322.0 250.2 L 326.0 244.0 L 320.0 238.0 L 302.0 236.0 L 262.0 238.0 L 208.0 240.0"
            />
          </mask>
        </defs>
        <g ref="breatheEl" class="pl__breathe">
          <g mask="url(#pl-reveal)">
            <path fill="url(#pl-gold)" d="M 219.0 403.5 L 211.4 402.9 L 203.9 401.6 L 196.6 399.8 L 189.4 397.5 L 182.4 394.8 L 175.5 391.8 L 168.8 388.4 L 162.2 384.8 L 155.7 381.0 L 149.4 377.1 L 143.4 372.7 L 137.7 367.8 L 132.3 362.6 L 127.3 357.1 L 122.6 351.3 L 118.1 345.3 L 113.9 339.1 L 110.0 332.7 L 106.2 326.2 L 102.7 319.7 L 99.7 312.9 L 97.3 305.9 L 95.2 298.7 L 93.6 291.5 L 92.4 284.1 L 91.6 276.8 L 91.0 269.3 L 90.6 261.9 L 90.5 254.5 L 90.6 247.1 L 91.0 239.8 L 91.8 232.5 L 93.0 225.3 L 94.5 218.1 L 96.4 211.0 L 98.6 204.1 L 101.2 197.3 L 104.1 190.6 L 107.3 184.1 L 110.9 177.8 L 114.7 171.7 L 118.9 165.8 L 123.4 160.1 L 128.1 154.8 L 133.1 149.6 L 138.3 144.8 L 143.8 140.3 L 149.5 136.0 L 155.4 132.1 L 161.4 128.5 L 167.7 125.2 L 174.1 122.3 L 180.6 119.7 L 187.3 117.5 L 194.1 115.7 L 200.9 114.2 L 207.8 113.1 L 214.8 112.3 L 221.7 112.0 L 228.7 112.0 L 235.7 112.4 L 242.7 113.2 L 249.6 114.4 L 256.4 115.9 L 263.1 117.8 L 269.8 120.1 L 276.3 122.8 L 282.6 125.8 L 288.8 129.2 L 294.8 132.9 L 300.6 137.0 L 306.1 141.4 L 311.3 146.2 L 316.2 151.4 L 320.8 156.8 L 325.2 162.4 L 329.2 168.4 L 332.8 174.5 L 336.2 180.8 L 339.2 187.3 L 341.9 193.9 L 344.2 200.6 L 346.2 207.4 L 348.0 214.3 L 349.4 221.3 L 350.4 228.4 L 351.2 235.4 L 351.8 242.5 L 352.0 249.6 L 351.9 256.5 L 351.3 263.4 L 350.1 270.1 L 348.5 276.7 L 346.4 283.2 L 343.9 289.5 L 341.0 295.6 L 337.8 301.5 L 334.2 307.1 L 330.3 312.5 L 326.2 317.6 L 321.9 322.5 L 317.4 327.1 L 312.7 331.4 L 307.8 335.6 L 302.9 339.5 L 297.8 343.3 L 292.7 346.9 L 287.4 350.3 L 282.2 353.6 L 277.1 356.5 L 272.0 358.9 L 266.7 360.8 L 261.2 362.3 L 255.7 363.3 L 250.0 363.9 L 244.4 364.0 L 238.8 363.8 L 233.3 363.2 L 227.8 362.2 L 222.3 361.0 L 217.0 359.4 L 211.8 357.6 L 206.7 355.6 L 201.7 353.4 L 196.8 351.0 L 192.0 348.5 L 187.2 345.8 L 182.5 343.1 L 177.8 340.4 L 173.5 337.7 L 169.7 334.8 L 166.1 331.6 L 162.8 328.0 L 159.7 324.2 L 156.9 320.2 L 154.3 315.9 L 152.0 311.5 L 150.0 306.9 L 148.3 302.2 L 146.8 297.5 L 145.6 292.7 L 144.6 287.8 L 143.8 283.0 L 143.1 278.1 L 142.7 273.2 L 142.4 268.3 L 142.2 263.5 L 142.0 258.6 L 142.0 253.7 L 142.1 249.0 L 142.3 244.5 L 142.8 240.0 L 143.6 235.5 L 144.5 231.1 L 145.7 226.7 L 147.1 222.4 L 148.7 218.3 L 150.6 214.2 L 152.6 210.2 L 154.8 206.3 L 157.2 202.6 L 159.8 199.0 L 162.5 195.6 L 165.5 192.3 L 168.5 189.2 L 171.8 186.2 L 175.1 183.5 L 178.6 180.9 L 182.2 178.5 L 186.0 176.3 L 189.8 174.2 L 193.8 172.3 L 197.8 170.7 L 201.9 169.2 L 206.1 167.9 L 210.3 166.9 L 214.5 166.1 L 218.8 165.5 L 223.1 165.1 L 227.4 165.0 L 231.7 165.1 L 236.0 165.4 L 240.3 166.0 L 244.5 166.9 L 248.7 167.9 L 252.8 169.3 L 256.8 170.8 L 260.7 172.7 L 264.6 174.7 L 268.4 177.1 L 272.1 179.6 L 275.8 182.3 L 279.3 185.2 L 282.7 188.3 L 285.9 191.6 L 289.0 195.0 L 291.9 198.5 L 294.6 202.3 L 297.2 206.1 L 299.5 210.1 L 301.7 214.3 L 303.6 218.5 L 305.3 222.9 L 306.8 227.3 L 308.0 231.8 L 309.0 236.4 L 309.8 241.1 L 310.3 245.7 L 324.2 261.5 L 337.4 242.2 L 323.6 227.1 L 302.0 225.0 L 261.5 227.0 L 207.6 229.0 L 208.4 251.0 L 262.5 249.0 L 302.0 247.0 L 316.4 248.9 L 314.6 245.8 L 319.7 238.9 L 333.2 244.0 L 332.5 238.0 L 331.5 232.1 L 330.2 226.3 L 328.6 220.5 L 326.7 214.9 L 324.4 209.5 L 321.9 204.2 L 319.2 199.0 L 316.1 194.1 L 312.9 189.3 L 309.4 184.7 L 305.8 180.4 L 301.9 176.2 L 297.9 172.2 L 293.7 168.5 L 289.4 165.0 L 284.9 161.7 L 280.3 158.6 L 275.5 155.6 L 270.5 153.0 L 265.3 150.6 L 260.0 148.6 L 254.7 146.9 L 249.2 145.6 L 243.7 144.5 L 238.2 143.8 L 232.7 143.5 L 227.1 143.4 L 221.7 143.7 L 216.2 144.2 L 210.8 145.1 L 205.5 146.2 L 200.3 147.5 L 195.1 149.2 L 190.1 151.0 L 185.2 153.1 L 180.4 155.4 L 175.6 158.0 L 171.0 160.7 L 166.5 163.7 L 162.1 167.0 L 158.0 170.5 L 154.0 174.2 L 150.2 178.1 L 146.6 182.3 L 143.2 186.6 L 140.1 191.1 L 137.2 195.8 L 134.5 200.6 L 132.1 205.5 L 129.9 210.6 L 128.0 215.8 L 126.3 221.1 L 124.9 226.4 L 123.8 231.8 L 123.0 237.3 L 122.4 242.8 L 122.1 248.3 L 122.0 253.7 L 122.0 258.9 L 122.2 264.1 L 122.4 269.4 L 122.7 274.8 L 123.3 280.3 L 124.0 285.9 L 124.9 291.5 L 126.1 297.2 L 127.6 303.0 L 129.4 308.7 L 131.5 314.4 L 134.0 320.1 L 136.8 325.6 L 140.1 331.0 L 143.7 336.2 L 147.8 341.2 L 152.2 345.9 L 157.0 350.2 L 162.2 354.1 L 167.4 357.4 L 172.4 360.4 L 177.5 363.3 L 182.7 366.0 L 188.1 368.7 L 193.6 371.3 L 199.4 373.7 L 205.3 375.9 L 211.4 377.8 L 217.8 379.5 L 224.2 380.8 L 230.9 381.8 L 237.6 382.4 L 244.5 382.5 L 251.4 382.2 L 258.4 381.4 L 265.3 380.0 L 272.2 378.1 L 278.9 375.6 L 285.4 372.5 L 291.5 369.0 L 297.2 365.4 L 302.8 361.7 L 308.3 357.7 L 313.8 353.5 L 319.2 349.1 L 324.5 344.4 L 329.6 339.4 L 334.6 334.1 L 339.4 328.5 L 343.9 322.6 L 348.2 316.4 L 352.2 309.8 L 355.8 303.0 L 359.0 295.9 L 361.8 288.6 L 364.1 281.0 L 365.9 273.3 L 367.2 265.4 L 367.9 257.4 L 368.0 249.4 L 367.7 241.6 L 367.1 233.9 L 366.1 226.2 L 364.8 218.5 L 363.2 210.8 L 361.2 203.2 L 358.8 195.7 L 356.1 188.3 L 353.0 181.1 L 349.5 174.0 L 345.6 167.1 L 341.4 160.4 L 336.9 153.9 L 332.0 147.6 L 326.7 141.7 L 321.1 136.0 L 315.2 130.7 L 309.1 125.8 L 302.6 121.2 L 295.9 117.1 L 289.0 113.3 L 281.9 110.0 L 274.6 107.1 L 267.3 104.6 L 259.8 102.5 L 252.2 100.8 L 244.5 99.6 L 236.8 98.8 L 229.1 98.4 L 221.4 98.5 L 213.6 99.0 L 206.0 99.8 L 198.4 101.1 L 190.9 102.9 L 183.4 105.0 L 176.1 107.4 L 169.0 110.3 L 162.0 113.5 L 155.1 117.1 L 148.4 121.1 L 142.0 125.4 L 135.7 130.1 L 129.8 135.2 L 124.1 140.6 L 118.7 146.2 L 113.7 152.2 L 108.9 158.5 L 104.5 165.0 L 100.4 171.7 L 96.7 178.6 L 93.3 185.7 L 90.3 193.0 L 87.7 200.4 L 85.4 207.9 L 83.5 215.6 L 82.0 223.3 L 80.8 231.1 L 80.0 238.9 L 79.6 246.8 L 79.5 254.6 L 79.7 262.4 L 80.3 270.2 L 81.1 278.0 L 82.4 285.8 L 84.0 293.5 L 86.0 301.3 L 88.4 308.9 L 91.3 316.3 L 94.6 323.6 L 98.4 330.6 L 102.4 337.4 L 106.8 343.9 L 111.5 350.2 L 116.6 356.3 L 121.9 362.1 L 127.5 367.6 L 133.4 372.8 L 139.6 377.6 L 146.0 382.1 L 152.7 386.2 L 159.5 389.9 L 166.4 393.2 L 173.6 396.2 L 180.9 398.8 L 188.3 400.9 L 195.9 402.7 L 203.5 404.1 L 211.2 405.0 L 218.8 405.5 Z" />
            <g class="pl__scales">
          <polygon points="6,0 0,3 -6,0 0,-3" transform="translate(86 277) rotate(260)" />
          <polygon points="6,0 0,3 -6,0 0,-3" transform="translate(125 149) rotate(315)" />
          <polygon points="6,0 0,3 -6,0 0,-3" transform="translate(260 110) rotate(375)" />
          <polygon points="6,0 0,3 -6,0 0,-3" transform="translate(356 215) rotate(435)" />
          <polygon points="6,0 0,3 -6,0 0,-3" transform="translate(187 357) rotate(560)" />
          <polygon points="6,0 0,3 -6,0 0,-3" transform="translate(138 219) rotate(650)" />
          <polygon points="6,0 0,3 -6,0 0,-3" transform="translate(240 155) rotate(730)" />
            </g>
          </g>
          <!-- Travelling head: follows the centreline, grows as it coils -->
          <g ref="headEl" class="pl__head pl__head--anim" transform="translate(219 404) rotate(185)">
            <g ref="headGrowEl" transform="scale(0.45)">
              <g transform="translate(-6 0)">
                <path ref="tongueEl" class="pl__tongue" d="M 20 0 L 34 0 M 34 0 L 41 -4 M 34 0 L 41 4" />
                <path fill="url(#pl-gold)" d="M -22 0 C -14 -13, 6 -15, 20 -4 C 24 -1, 24 1, 20 4 C 6 15, -14 13, -22 0 Z" />
                <circle cx="8" cy="-5" r="3.2" fill="#161618" />
              </g>
            </g>
          </g>
          <!-- Finished head, reduced motion only -->
          <g class="pl__head pl__head--still" transform="translate(208 240) rotate(180)">
            <g transform="translate(-6 0)">
              <path fill="url(#pl-gold)" d="M -22 0 C -14 -13, 6 -15, 20 -4 C 24 -1, 24 1, 20 4 C 6 15, -14 13, -22 0 Z" />
              <circle cx="8" cy="-5" r="3.2" fill="#161618" />
            </g>
          </g>
        </g>
      </svg>
    </div>
  </div>
</template>

<style scoped>
.preloader {
  position: fixed;
  inset: 0;
  z-index: 9999;
  /* The original ident stage: black in both themes. */
  background: #161618;
  display: grid;
  place-items: center;
  transition: opacity 0.42s cubic-bezier(0.22, 1, 0.36, 1), transform 0.42s cubic-bezier(0.22, 1, 0.36, 1);
  /* No-JS / slow-hydration failsafe: lifts by itself even if Vue
     never mounts. Starts after the normal 1850ms + 420ms lift. */
  animation: pl-failsafe 300ms ease 4000ms forwards;
}
.preloader.is-leaving {
  opacity: 0;
  transform: scale(1.04);
  pointer-events: none;
}
@keyframes pl-failsafe {
  to { opacity: 0; pointer-events: none; visibility: hidden; }
}
.pl__stage {
  display: grid;
  place-items: center;
}
.pl__snake {
  width: clamp(132px, 28vw, 180px);
  height: clamp(132px, 28vw, 180px);
  display: block;
  filter: drop-shadow(0 0 28px rgba(255, 212, 59, 0.18));
  animation: pl-pop 0.48s cubic-bezier(0.22, 1, 0.36, 1) both;
}
@keyframes pl-pop {
  from { opacity: 0; transform: scale(0.92); }
  to { opacity: 1; transform: scale(1); }
}
/* The coil draws itself in ~0.72s, as in the original frames. */
.pl__maskline {
  fill: none;
  stroke: #fff;
  stroke-width: 36;
  stroke-linecap: round;
  stroke-linejoin: round;
  stroke-dasharray: 1;
  stroke-dashoffset: 1;
}
.pl__scales polygon { fill: #161618; opacity: 0.72; }
@keyframes pl-breathe {
  0%, 36% { transform: scale(1); }
  65% { transform: scale(1.018); }
  88% { transform: scale(0.986); }
  100% { transform: scale(1.004); }
}
.pl__tongue { fill: none; stroke: #E8542A; stroke-width: 3; stroke-linecap: round; stroke-linejoin: round; opacity: 0; }
.pl__head--still { display: none; }
@media (prefers-reduced-motion: reduce) {
  .pl__snake, .pl__breathe, .pl__headgrow, .pl__tongue { animation: none !important; }
  .pl__maskline { animation: none; stroke-dashoffset: 0; }
  .pl__head--anim { display: none; }
  .pl__head--still { display: block; }
  .preloader { transition-duration: 1ms; animation-delay: 900ms; }
}
html[data-reduce-motion="on"] .pl__snake,
html[data-reduce-motion="on"] .pl__breathe,
html[data-reduce-motion="on"] .pl__headgrow,
html[data-reduce-motion="on"] .pl__tongue { animation: none !important; }
html[data-reduce-motion="on"] .pl__maskline { animation: none; stroke-dashoffset: 0; }
html[data-reduce-motion="on"] .pl__head--anim { display: none; }
html[data-reduce-motion="on"] .pl__head--still { display: block; }
html[data-reduce-motion="on"] .preloader { transition-duration: 1ms; animation-delay: 900ms; }
</style>
