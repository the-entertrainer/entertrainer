/** Films taken down to be remade. Their old links wait at the deck until they return. */
const RESTING_FILMS = [
  'google-willow-quantum-chip',
  'sharks-older-than-trees',
  'mythos-short'
]
/** Old essays that are not coming back. */
const OLD_POSTS = [
  'if-you-are-intelligent-life-might-not-be-easy',
  'does-ai-understand-you',
  'how-to-lie-perfectly',
  'the-voice-in-your-head-is-not-the-whole-of-you',
  'you-are-the-centre-of-the-universe',
  'can-you-reverse-the-spin-of-a-schwarz-surface',
  'the-sacred-frequencies-are-not-a-scale'
]
/** Films that have moved. The series used to be called Mind Glitch, and its name was in the address. */
const MOVED = {
  'mind-glitch-sunk-cost-fallacy': 'sunk-cost-fallacy',
  'mind-glitch-spotlight-effect': 'spotlight-effect',
  'mind-glitch-dunning-kruger': 'dunning-kruger-effect',
  'mind-glitch-zeigarnik-effect': 'zeigarnik-effect',
  'mind-glitch-bamboo-principle': 'bamboo-principle'
}
const toDeck = (slugs: string[], statusCode: 301 | 307) => Object.fromEntries(slugs.map((s) => [`/elevate/${s}`, { redirect: { to: '/', statusCode } }]))

export default defineNuxtConfig({
  compatibilityDate: '2026-10-10',
  devtools: { enabled: false },
  modules: ['@pinia/nuxt', '@vite-pwa/nuxt'],
  css: ['~/assets/css/fonts.css', '~/assets/css/main.css', '~/assets/css/brand.css'],
  app: {
    head: {
      htmlAttrs: { lang: 'en', 'data-theme': 'light' },
      title: 'Entertrainer',
      script: [
        {
          // If a file of the site does not load, load the page again, once, instead of leaving you with an error or a preloader that never ends.
          innerHTML: `(function(){var k='entertrainer.load-again';function again(e){try{if(Date.now()-Number(sessionStorage.getItem(k)||0)<20000)return;sessionStorage.setItem(k,String(Date.now()))}catch(x){return}if(e.type!=='error')e.preventDefault();location.reload()}addEventListener('error',function(e){var t=e.target,u=t&&(t.tagName==='SCRIPT'?t.src:t.tagName==='LINK'&&t.rel==='stylesheet'?t.href:'');if(u&&u.indexOf('/_nuxt/')>0)again(e)},true);addEventListener('vite:preloadError',again)})();`
        },
        {
          // Before first paint: skip the preloader for returning visitors in this tab and apply Settings.
          innerHTML: `(function(){var h=document.documentElement;try{if(sessionStorage.getItem('entertrainer.preloader-done')==='1')h.classList.add('pl-skip')}catch(e){}try{var s=JSON.parse(localStorage.getItem('entertrainer.settings')||'{}');if(s.motion==='off')h.setAttribute('data-reduce-motion','on');else if(s.motion==='calm')h.setAttribute('data-motion','calm');if(s.uiSound===true)h.setAttribute('data-ui-sound','on')}catch(e){}})();`
        }
      ],
      meta: [
        { name: 'viewport', content: 'width=device-width, initial-scale=1, viewport-fit=cover' },
        { name: 'description', content: 'Celebrating the complex human mind, through short films, learning design and a little philosophy.' },
        { name: 'theme-color', content: '#EBE7DC' },
        { name: 'mobile-web-app-capable', content: 'yes' },
        { name: 'apple-mobile-web-app-capable', content: 'yes' },
        { name: 'apple-mobile-web-app-status-bar-style', content: 'default' },
        { name: 'apple-mobile-web-app-title', content: 'Entertrainer' },
        { name: 'msapplication-TileColor', content: '#EBE7DC' },
        { name: 'msapplication-TileImage', content: '/mstile-150x150.png?v=4' },
        { property: 'og:site_name', content: 'Entertrainer' }
      ],
      link: [
        { rel: 'icon', type: 'image/svg+xml', href: '/favicon.svg?v=4' },
        { rel: 'icon', href: '/favicon.ico?v=4', sizes: 'any' },
        { rel: 'icon', type: 'image/png', sizes: '16x16', href: '/favicon-16x16.png?v=4' },
        { rel: 'icon', type: 'image/png', sizes: '32x32', href: '/favicon-32x32.png?v=4' },
        { rel: 'apple-touch-icon', sizes: '180x180', href: '/brand/icon-180.png?v=4' },
        { rel: 'mask-icon', href: '/safari-pinned-tab.svg?v=4', color: '#17181B' },
        { rel: 'stylesheet', href: 'https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@500;700&display=swap' },
        { rel: 'preload', as: 'font', type: 'font/woff2', crossorigin: 'anonymous', href: '/fonts/webfonts/archivo-var-latin.woff2' },
        { rel: 'preload', as: 'font', type: 'font/woff2', crossorigin: 'anonymous', href: '/fonts/webfonts/fraunces-var-latin.woff2' }
      ]
    },
    layoutTransition: false
  },
  pwa: {
    registerType: 'autoUpdate',
    manifest: {
      name: 'Entertrainer',
      short_name: 'Entertrainer',
      description: 'Celebrating the complex human mind, through short films, learning design and a little philosophy.',
      theme_color: '#EBE7DC',
      background_color: '#EBE7DC',
      display: 'standalone',
      orientation: 'any',
      scope: '/',
      start_url: '/',
      shortcuts: [{ name: 'AstroClock', url: '/astroclock', icons: [{ src: '/brand/icon-192.png?v=4', sizes: '192x192', type: 'image/png' }] }],
      icons: [
        { src: '/favicon.svg?v=4', sizes: 'any', type: 'image/svg+xml', purpose: 'any' },
        { src: '/brand/icon-192.png?v=4', sizes: '192x192', type: 'image/png', purpose: 'any' },
        { src: '/brand/icon-512.png?v=4', sizes: '512x512', type: 'image/png', purpose: 'any' },
        { src: '/brand/maskable-512.png?v=4', sizes: '512x512', type: 'image/png', purpose: 'maskable' }
      ]
    },
    workbox: {
      skipWaiting: true,
      clientsClaim: true,
      cleanupOutdatedCaches: true,
      // Precache app shell + fonts + brand marks only — never videos or large media.
      globPatterns: ['**/*.{js,css,html,woff2}', 'favicon.svg'],
      navigateFallback: '/',
      navigateFallbackDenylist: [/^\/api\//, /^\/elevate/, /^\/videos\//],
      maximumFileSizeToCacheInBytes: 4 * 1024 * 1024,
      runtimeCaching: [
        {
          urlPattern: /^\/api\/.*/,
          handler: 'NetworkOnly'
        },
        {
          urlPattern: /^https:\/\/fonts\.(googleapis|gstatic)\.com\/.*/i,
          handler: 'CacheFirst',
          options: { cacheName: 'remote-fonts-cache', expiration: { maxEntries: 10, maxAgeSeconds: 60 * 60 * 24 * 365 } }
        }
      ]
    },
    client: { installPrompt: false },
    devOptions: { enabled: false }
  },
  ssr: true,
  // Pages grow out of their card with their own animation, see utils/grow.ts.
  // The deck never uses the app manifest, and the whole site showed an error when that one small file failed.
  experimental: { viewTransition: false, appManifest: false },
  routeRules: {
    // Skills, tools and games are gone for good, so those addresses are real 404s.
    ...toDeck(RESTING_FILMS, 307),
    ...toDeck(OLD_POSTS, 301),
    ...Object.fromEntries(Object.entries(MOVED).flatMap(([from, to]) => ['', '/elevate'].map((p) => [`${p}/${from}`, { redirect: { to: `/${to}`, statusCode: 301 as const } }]))),
    // Films used to live under /elevate.
    '/elevate': { redirect: { to: '/', statusCode: 301 } },
    '/elevate/**': { redirect: { to: '/**', statusCode: 301 } },
    '/videos/elevate/**': { redirect: { to: '/videos/**', statusCode: 301 } },
    '/og-card-cream.png': { redirect: { to: '/share/home.jpg', statusCode: 301 } },
    '/blogs': { redirect: { to: '/', statusCode: 301 } },
    '/blogs/**': { redirect: { to: '/', statusCode: 301 } },
    '/educate': { redirect: { to: '/', statusCode: 301 } },
    '/educate/**': { redirect: { to: '/', statusCode: 301 } }
  },
  nitro: {
    preset: process.env.NETLIFY ? 'netlify' : 'vercel',
    externals: {
      external: ['@resvg/resvg-js']
    },
    vercel: {
      functions: {
        maxDuration: 60
      }
    }
  }
})
