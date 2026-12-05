<script setup lang="ts">
const props = withDefaults(defineProps<{
  folio: string
  activeSwatch?: 'front' | 'elevate' | 'empower' | 'engage' | 'colophon'
  showCutline?: boolean
  showFlag?: boolean
  earLeftLabel?: string
  earLeftVal?: string
  earLeftSub?: string
  earRightLabel?: string
  earRightVal?: string
  earRightSub?: string
}>(), {
  activeSwatch: 'front',
  showCutline: true,
  showFlag: true,
  earLeftLabel: 'Gurugram · India',
  earLeftVal: 'Naveen Jose',
  earLeftSub: 'Instructional Designer',
  earRightLabel: 'Edition No. 1',
  earRightVal: 'Free. Unfold to read.',
  earRightSub: 'EN · हिन्दी'
})

const navItems = [
  { key: 'front', to: '/', label: 'Front', patch: 'patch--k' },
  { key: 'elevate', to: '/elevate', label: 'Elevate', patch: 'patch--y' },
  { key: 'empower', to: '/empower', label: 'Empower', patch: 'patch--c' },
  { key: 'engage', to: '/engage', label: 'Engage', patch: 'patch--e' },
  { key: 'colophon', to: '/about', label: 'Colophon', patch: 'patch--ky' }
] as const
</script>

<template>
  <div class="press-page" :data-roll-folio="folio">
    <div v-if="showCutline" class="cutline" aria-hidden="true">
      <span>Cut</span>
      <span class="cutline__rule" />
      <svg class="reg"><use href="#reg" /></svg>
      <span class="cutline__rule" />
      <span>{{ folio }}</span>
    </div>

    <!-- Top Press Registration Strip: active page swatch is SOLID, others 45-deg halftone -->
    <div class="press-margin">
      <nav class="colour-bar" aria-label="Pages">
        <ul>
          <li v-for="item in navItems" :key="item.key">
            <NuxtLink :to="item.to" :class="{ 'is-active': props.activeSwatch === item.key }">
              <span class="patch" :class="[item.patch, { 'is-solid': props.activeSwatch === item.key }]" aria-hidden="true" />
              <span>{{ item.label }}</span>
            </NuxtLink>
          </li>
        </ul>
      </nav>
      <svg class="reg" aria-hidden="true"><use href="#reg" /></svg>
    </div>

    <div class="sheet">
      <svg class="crop crop--tl" aria-hidden="true"><use href="#crop" /></svg>
      <svg class="crop crop--tr" aria-hidden="true"><use href="#crop" /></svg>
      <svg class="crop crop--bl" aria-hidden="true"><use href="#crop" /></svg>
      <svg class="crop crop--br" aria-hidden="true"><use href="#crop" /></svg>

      <!-- Full Front-Page Flag -->
      <header v-if="showFlag" class="flag">
        <div class="ear">
          <span class="ear__label">{{ earLeftLabel }}</span>
          <span class="ear__val">{{ earLeftVal }}</span>
          <span class="ear__agate">{{ earLeftSub }}</span>
        </div>

        <h1 class="masthead">
          <NuxtLink to="/" aria-label="Entertrainer front page">
            <EdWordmark variant="mark" :size="52" />
            <span class="masthead__split">entertrainer</span>
          </NuxtLink>
        </h1>

        <div class="ear ear--right">
          <span class="ear__label">{{ earRightLabel }}</span>
          <span class="ear__val">{{ earRightVal }}</span>
          <span class="ear__agate">{{ earRightSub }}</span>
        </div>
      </header>

      <!-- Compact Sub-Page Header (exact 00:15 look: brand | Page X · Name | Front page) -->
      <header v-else class="subflag">
        <NuxtLink to="/" class="subflag__brand">
          <EdWordmark variant="mark" :size="22" />
          <span>entertrainer</span>
        </NuxtLink>
        <span class="subflag__folio">{{ folio }}</span>
        <NuxtLink to="/" class="subflag__back">Front page</NuxtLink>
      </header>

      <slot />
    </div>
  </div>
</template>
