<!-- Paper Signal line icon: use named geometric icons instead of emoji or miscellaneous glyphs. -->
<script setup lang="ts">
/** Design reminder — one-weight black line geometry, cobalt colour supplied by the parent when active. */
withDefaults(defineProps<{ name: 'arrow' | 'arrow-left' | 'external' | 'check' | 'menu' | 'close' | 'sun' | 'moon' | 'settings' | 'word' | 'search' | 'play' | 'pause' | 'volume' | 'volume-off' | 'captions' | 'restart' | 'chevron-up' | 'chevron-down' | 'star' | 'share' | 'comment' }>(), {})
</script>

<template>
  <span class="ps-icon" aria-hidden="true">
    <svg v-if="name === 'arrow'" viewBox="0 0 24 24"><path d="M4 12h15M14 6l6 6-6 6" /></svg>
    <svg v-else-if="name === 'external'" viewBox="0 0 24 24"><path d="M8 5h11v11M19 5 8 16M18 19H5V6" /></svg>
    <svg v-else-if="name === 'check'" viewBox="0 0 24 24"><path d="m5 12 4 4L19 6" /></svg>
    <svg v-else-if="name === 'menu'" class="ps-icon__menu" viewBox="0 0 24 24">
      <path class="ps-icon__bar ps-icon__bar--1" d="M4 7h16" />
      <path class="ps-icon__bar ps-icon__bar--2" d="M4 12h16" />
      <path class="ps-icon__bar ps-icon__bar--3" d="M4 17h16" />
    </svg>
    <svg v-else-if="name === 'close'" viewBox="0 0 24 24"><path d="m6 6 12 12M18 6 6 18" /></svg>
    <svg v-else-if="name === 'sun'" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4" /><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9 7 7M17 17l2.1 2.1M19.1 4.9 17 7M7 17l-2.1 2.1" /></svg>
    <svg v-else-if="name === 'settings'" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3" /><path d="M12 3.5v2.2M12 18.3v2.2M3.5 12h2.2M18.3 12h2.2M5.8 5.8l1.6 1.6M16.6 16.6l1.6 1.6M18.2 5.8l-1.6 1.6M7.4 16.6l-1.6 1.6" /><circle cx="12" cy="12" r="7.2" /></svg>
    <svg v-else-if="name === 'search'" viewBox="0 0 24 24"><circle cx="10.5" cy="10.5" r="6.5" /><path d="m15.5 15.5 5 5" /></svg>
    <svg v-else-if="name === 'word'" viewBox="0 0 24 24"><path d="M5 5.5h6.5M5 12h14M5 18.5h10M14 5.5h5v4.2l-2.5-1.6-2.5 1.6V5.5Z" /></svg>
    <svg v-else-if="name === 'arrow-left'" viewBox="0 0 24 24"><path d="M20 12H5M10 6l-6 6 6 6" /></svg>
    <svg v-else-if="name === 'play'" viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5Z" /></svg>
    <svg v-else-if="name === 'pause'" viewBox="0 0 24 24"><path d="M8 5v14M16 5v14" /></svg>
    <svg v-else-if="name === 'volume'" viewBox="0 0 24 24"><path d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5H4Z" /><path d="M15.5 9.5a4 4 0 0 1 0 5M18 7a7.5 7.5 0 0 1 0 10" /></svg>
    <svg v-else-if="name === 'volume-off'" viewBox="0 0 24 24"><path d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5H4Z" /><path d="m16 9.5 5 5m0-5-5 5" /></svg>
    <svg v-else-if="name === 'captions'" viewBox="0 0 24 24"><rect x="3" y="5.5" width="18" height="13" rx="2.5" /><path d="M7 12h4M7 15.5h7M14 12h3" /></svg>
    <svg v-else-if="name === 'restart'" viewBox="0 0 24 24"><path d="M4.5 9a8 8 0 1 1-.6 6" /><path d="M4 4.5V9h4.5" /></svg>
    <svg v-else-if="name === 'chevron-up'" viewBox="0 0 24 24"><path d="m5 15 7-7 7 7" /></svg>
    <svg v-else-if="name === 'chevron-down'" viewBox="0 0 24 24"><path d="m5 9 7 7 7-7" /></svg>
    <svg v-else-if="name === 'star'" viewBox="0 0 24 24"><path d="m12 3.5 2.6 5.3 5.9.9-4.3 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8L3.5 9.7l5.9-.9Z" /></svg>
    <svg v-else-if="name === 'share'" viewBox="0 0 24 24"><path d="M12 15V4M8 7.5 12 3.5l4 4" /><path d="M5 12.5V20h14v-7.5" /></svg>
    <svg v-else-if="name === 'comment'" viewBox="0 0 24 24"><path d="M4 5.5h16v11H9l-5 4Z" /></svg>
    <svg v-else viewBox="0 0 24 24"><path d="M20 15.2A8.4 8.4 0 0 1 8.8 4 8.4 8.4 0 1 0 20 15.2Z" /></svg>
  </span>
</template>
