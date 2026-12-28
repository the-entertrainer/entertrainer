export default defineNuxtConfig({
  compatibilityDate: '2026-10-10',
  devtools: { enabled: false },
  modules: ['@pinia/nuxt', '@vite-pwa/nuxt'],
  css: ['~/assets/css/fonts.css', '~/assets/css/main.css', '~/assets/css/brand.css'],
  app: {
    head: {
      htmlAttrs: { lang: 'en' },
      title: 'Entertrainer',
      script: [
        {
          // Default to the cream illustrated theme; respect the session override.
          innerHTML: `(function(){try{var s=sessionStorage.getItem('et-theme-session');if(s==='dark'||s==='light'){document.documentElement.dataset.theme=s;return}}catch(e){}document.documentElement.dataset.theme='light';})();`
        },
        {
          // Before first paint: skip the preloader for returning visitors in this tab and apply Settings.
          innerHTML: `(function(){var h=document.documentElement;try{if(sessionStorage.getItem('entertrainer.preloader-done')==='1')h.classList.add('pl-skip')}catch(e){}try{var s=JSON.parse(localStorage.getItem('entertrainer.settings')||'{}');if(s.motion==='off')h.setAttribute('data-reduce-motion','on');else if(s.motion==='calm')h.setAttribute('data-motion','calm');if(s.uiSound===true)h.setAttribute('data-ui-sound','on')}catch(e){}})();`
        }
      ],
      meta: [
        { name: 'viewport', content: 'width=device-width, initial-scale=1, viewport-fit=cover' },
        { name: 'description', content: 'Short psychology films, explainers, and animated shorts by Naveen Jose.' },
        { name: 'theme-color', content: '#E8E1CF' },
        { name: 'mobile-web-app-capable', content: 'yes' },
        { name: 'apple-mobile-web-app-capable', content: 'yes' },
        { name: 'apple-mobile-web-app-status-bar-style', content: 'black-translucent' },
        { name: 'apple-mobile-web-app-title', content: 'Entertrainer' },
        { name: 'msapplication-TileColor', content: '#E8E1CF' },
        { name: 'msapplication-TileImage', content: '/mstile-150x150.png?v=3' },
        { property: 'og:site_name', content: 'Entertrainer' }
      ],
      link: [
        { rel: 'icon', type: 'image/svg+xml', href: '/favicon.svg?v=3' },
        { rel: 'icon', href: '/favicon.ico?v=3', sizes: 'any' },
        { rel: 'icon', type: 'image/png', sizes: '16x16', href: '/favicon-16x16.png?v=3' },
        { rel: 'icon', type: 'image/png', sizes: '32x32', href: '/favicon-32x32.png?v=3' },
        { rel: 'apple-touch-icon', sizes: '180x180', href: '/brand/icon-180.png?v=3' },
        { rel: 'mask-icon', href: '/safari-pinned-tab.svg?v=3', color: '#17181B' },
        { rel: 'stylesheet', href: 'https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@500;700&display=swap' },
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
      description: 'Short psychology films, explainers, and animated shorts by Naveen Jose.',
      theme_color: '#E8E1CF',
      background_color: '#E8E1CF',
      display: 'standalone',
      orientation: 'any',
      scope: '/',
      start_url: '/',
      icons: [
        { src: '/favicon.svg?v=3', sizes: 'any', type: 'image/svg+xml', purpose: 'any' },
        { src: '/brand/icon-192.png?v=3', sizes: '192x192', type: 'image/png', purpose: 'any' },
        { src: '/brand/icon-512.png?v=3', sizes: '512x512', type: 'image/png', purpose: 'any' },
        { src: '/brand/maskable-512.png?v=3', sizes: '512x512', type: 'image/png', purpose: 'maskable' }
      ]
    },
    workbox: {
      skipWaiting: true,
      clientsClaim: true,
      cleanupOutdatedCaches: true,
      // Precache app shell + fonts + brand marks only — never videos or large media.
      globPatterns: ['**/*.{js,css,html,woff2}', 'favicon.svg', 'brand/*.webp', 'brand/wash*.svg'],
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
    // Redirect removed non-video routes cleanly to the video library.
    '/elevate': { redirect: { to: '/', statusCode: 301 } },
    '/empower': { redirect: { to: '/', statusCode: 301 } },
    '/empower/**': { redirect: { to: '/', statusCode: 301 } },
    '/engage': { redirect: { to: '/', statusCode: 301 } },
    '/engage/**': { redirect: { to: '/', statusCode: 301 } },
    '/tools': { redirect: { to: '/', statusCode: 301 } },
    '/tools/**': { redirect: { to: '/', statusCode: 301 } },
    '/blogs': { redirect: { to: '/', statusCode: 301 } },
    '/blogs/**': { redirect: { to: '/', statusCode: 301 } },
    '/educate': { redirect: { to: '/', statusCode: 301 } },
    '/educate/**': { redirect: { to: '/', statusCode: 301 } },
    '/games': { redirect: { to: '/', statusCode: 301 } },
    '/games/**': { redirect: { to: '/', statusCode: 301 } }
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
