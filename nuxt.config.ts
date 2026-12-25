export default defineNuxtConfig({
  compatibilityDate: '2026-10-10',
  devtools: { enabled: false },
  modules: ['@pinia/nuxt', '@vite-pwa/nuxt'],
  // Faces first, then the system that uses them.
  css: ['~/assets/css/fonts.css', '~/assets/css/main.css', '~/assets/css/brand.css'],
  runtimeConfig: {
    public: {
      // Giscus comments/reactions (GitHub Discussions). Set after enabling
      // Discussions + installing the giscus app; see components/brand/Engage.vue.
      giscusRepoId: process.env.NUXT_PUBLIC_GISCUS_REPO_ID || '',
      giscusCategoryId: process.env.NUXT_PUBLIC_GISCUS_CATEGORY_ID || ''
    }
  },
  app: {
    head: {
      htmlAttrs: { lang: 'en' },
      title: 'Entertrainer',
      script: [
        {
          // Default to pure #000000 obsidian gallery aesthetic matching the Kyoosang template.
          innerHTML: `(function(){try{var s=sessionStorage.getItem('et-theme-session');if(s==='light'||s==='dark'){document.documentElement.dataset.theme=s;return}}catch(e){}document.documentElement.dataset.theme='dark';})();`
        },
        {
          // Before first paint: skip the preloader gate for a visitor who has
          // already seen it this session, and apply Settings > Motion.
          innerHTML: `(function(){var h=document.documentElement;try{if(sessionStorage.getItem('entertrainer.preloader-done')==='1')h.classList.add('pl-skip')}catch(e){}try{var s=JSON.parse(localStorage.getItem('entertrainer.settings')||'{}');if(s.motion==='off')h.setAttribute('data-reduce-motion','on');else if(s.motion==='calm')h.setAttribute('data-motion','calm');if(s.uiSound===true)h.setAttribute('data-ui-sound','on')}catch(e){}})();`
        }
      ],
      meta: [
        { name: 'viewport', content: 'width=device-width, initial-scale=1, viewport-fit=cover' },
        { name: 'description', content: 'Entertrainer turns cognitive science, motion, and Storyline 360 code into action.' },
        { name: 'theme-color', content: '#000000' },
        { name: 'mobile-web-app-capable', content: 'yes' },
        { name: 'apple-mobile-web-app-capable', content: 'yes' },
        { name: 'apple-mobile-web-app-status-bar-style', content: 'black-translucent' },
        { name: 'apple-mobile-web-app-title', content: 'Entertrainer' },
        { name: 'msapplication-TileColor', content: '#000000' },
        { name: 'msapplication-TileImage', content: '/mstile-150x150.png' },
        { property: 'og:site_name', content: 'Entertrainer' }
      ],
      link: [
        { rel: 'icon', type: 'image/svg+xml', href: '/favicon.svg' },
        { rel: 'icon', href: '/favicon.ico', sizes: 'any' },
        { rel: 'icon', type: 'image/png', sizes: '16x16', href: '/favicon-16x16.png' },
        { rel: 'icon', type: 'image/png', sizes: '32x32', href: '/favicon-32x32.png' },
        { rel: 'apple-touch-icon', sizes: '180x180', href: '/brand/icon-180.png' },
        { rel: 'mask-icon', href: '/safari-pinned-tab.svg', color: '#FFD43B' },
        { rel: 'preconnect', href: 'https://fonts.googleapis.com' },
        { rel: 'preconnect', href: 'https://fonts.gstatic.com', crossorigin: 'anonymous' },
        { rel: 'stylesheet', href: 'https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Hedvig+Letters+Serif:opsz@12..24&family=Homemade+Apple&family=Lato:ital,wght@0,300;0,400;0,700;1,300;1,900&family=Noto+Sans+Devanagari:wght@400;700&family=Sometype+Mono:wght@400;500&display=swap' },
        { rel: 'preload', as: 'font', type: 'font/woff2', crossorigin: 'anonymous', href: '/fonts/webfonts/archivo-var-latin.woff2' },
        { rel: 'preload', as: 'font', type: 'font/woff2', crossorigin: 'anonymous', href: '/fonts/webfonts/fraunces-var-latin.woff2' }
      ]
    },
    pageTransition: false,
    layoutTransition: false
  },
  pwa: {
    registerType: 'autoUpdate',
    manifest: {
      name: 'Entertrainer',
      short_name: 'Entertrainer',
      description: 'Entertrainer turns cognitive science, motion, and Storyline 360 code into action.',
      theme_color: '#000000',
      background_color: '#000000',
      display: 'standalone',
      orientation: 'any',
      scope: '/',
      start_url: '/',
      icons: [
        { src: '/favicon.svg', sizes: 'any', type: 'image/svg+xml', purpose: 'any' },
        { src: '/brand/icon-192.png', sizes: '192x192', type: 'image/png', purpose: 'any' },
        { src: '/brand/icon-512.png', sizes: '512x512', type: 'image/png', purpose: 'any' },
        { src: '/brand/maskable-512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' }
      ],
      shortcuts: [
        { name: 'Elevate · Mind Glitch', short_name: 'Elevate', description: 'Watch short videos about how your mind works', url: '/elevate' },
        { name: 'Empower · AI Skills', short_name: 'Empower', description: 'Useful AI skills you can copy and use today', url: '/empower' },
        { name: 'Stack · Engage', short_name: 'Stack', description: 'Tap to drop each block and stack as high as you can', url: '/engage/stack' },
        { name: 'Word of the Day', short_name: 'Word', description: 'Put the letters in order to make today’s word', url: '/engage/word-of-the-day' }
      ]
    },
    workbox: {
      skipWaiting: true,
      clientsClaim: true,
      cleanupOutdatedCaches: true,
      // Precache app shell + fonts + brand marks only — never videos or large media.
      globPatterns: ['**/*.{js,css,html,woff2}', 'favicon.svg', 'brand/*.svg'],
      navigateFallback: '/',
      navigateFallbackDenylist: [/^\/api\//],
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
  experimental: { viewTransition: true },
  routeRules: {
    // Legacy redirects — keep old links from 404ing.
    '/tools': { redirect: { to: '/empower', statusCode: 301 } },
    '/tools/**': { redirect: { to: '/empower', statusCode: 301 } },
    '/blogs': { redirect: { to: '/elevate', statusCode: 301 } },
    '/blogs/**': { redirect: { to: '/elevate', statusCode: 301 } },
    '/educate': { redirect: { to: '/', statusCode: 301 } },
    '/educate/**': { redirect: { to: '/', statusCode: 301 } },
    '/games': { redirect: { to: '/engage', statusCode: 301 } },
    '/games/**': { redirect: { to: '/engage/**', statusCode: 301 } },
    '/engage/pictune': { redirect: { to: '/engage', statusCode: 301 } },
    '/engage/velocity': { redirect: { to: '/engage', statusCode: 301 } },
    '/engage/vilakku': { redirect: { to: '/engage', statusCode: 301 } },
    '/engage/vybe': { redirect: { to: '/engage', statusCode: 301 } },
    '/engage/squash': { redirect: { to: '/engage', statusCode: 301 } },
    '/engage/fever': { redirect: { to: '/engage', statusCode: 301 } },
    '/engage/netagiri': { redirect: { to: '/engage', statusCode: 301 } },
    '/engage/gateway': { redirect: { to: '/engage', statusCode: 301 } },
    '/engage/third-eye': { redirect: { to: '/engage', statusCode: 301 } },
    '/engage/solfeggio': { redirect: { to: '/engage', statusCode: 301 } },
    '/engage/brainwave': { redirect: { to: '/engage', statusCode: 301 } },
    '/elevate/if-you-are-intelligent-life-might-not-be-easy': { redirect: { to: '/elevate', statusCode: 301 } },
    '/elevate/does-ai-understand-you': { redirect: { to: '/elevate', statusCode: 301 } },
    '/elevate/how-to-lie-perfectly': { redirect: { to: '/elevate', statusCode: 301 } },
    '/elevate/the-voice-in-your-head-is-not-the-whole-of-you': { redirect: { to: '/elevate', statusCode: 301 } },
    '/elevate/you-are-the-centre-of-the-universe': { redirect: { to: '/elevate', statusCode: 301 } },
    '/elevate/can-you-reverse-the-spin-of-a-schwarz-surface': { redirect: { to: '/elevate', statusCode: 301 } },
    '/elevate/the-sacred-frequencies-are-not-a-scale': { redirect: { to: '/elevate', statusCode: 301 } }
  },
  nitro: {
    preset: process.env.NETLIFY ? 'netlify' : 'vercel',
    externals: {
      external: ['satori', '@resvg/resvg-js']
    },
    vercel: {
      functions: {
        maxDuration: 60
      }
    }
  }
})
