<script setup lang="ts">
withDefaults(defineProps<{
  folio: string
  showCutline?: boolean
  showFlag?: boolean
  earLeftLabel?: string
  earLeftVal?: string
  earLeftSub?: string
  earRightLabel?: string
  earRightVal?: string
  earRightSub?: string
}>(), {
  showCutline: true,
  showFlag: true,
  earLeftLabel: 'Edition · Vol. I',
  earLeftVal: 'Naveen Jose',
  earLeftSub: 'Instructional Designer',
  earRightLabel: 'Price: Attention',
  earRightVal: 'EN · हिन्दी',
  earRightSub: 'One continuous roll'
})

const route = useRoute()

const navItems = [
  { to: '/', label: 'Front', patch: 'patch--k' },
  { to: '/elevate', label: 'Elevate', patch: 'patch--y' },
  { to: '/empower', label: 'Empower', patch: 'patch--c' },
  { to: '/engage', label: 'Engage', patch: 'patch--e' },
  { to: '/about', label: 'Colophon', patch: 'patch--ky' }
]

function isActive(path: string) {
  if (path === '/') return route.path === '/'
  return route.path === path || route.path.startsWith(`${path}/`)
}
</script>

<template>
  <div class="press-page" :data-roll-folio="folio">
    <!-- Cutline between pages on the continuous roll -->
    <div v-if="showCutline" class="cutline" aria-hidden="true">
      <span>Cut</span>
      <span class="cutline__rule" />
      <svg class="reg"><use href="#reg" /></svg>
      <span class="cutline__rule" />
      <span>{{ folio }}</span>
    </div>

    <!-- Press Margin: 45-degree Halftone Colour-Bar Navigation + Registration Mark -->
    <div class="press-margin">
      <nav class="colour-bar" aria-label="Pages">
        <ul>
          <li v-for="item in navItems" :key="item.to">
            <NuxtLink :to="item.to" :class="{ 'is-active': isActive(item.to) }">
              <span class="patch" :class="item.patch" aria-hidden="true" />
              <span>{{ item.label }}</span>
            </NuxtLink>
          </li>
        </ul>
      </nav>
      <svg class="reg" aria-hidden="true"><use href="#reg" /></svg>
    </div>

    <!-- Broadsheet Sheet with Corner Crop Marks -->
    <div class="sheet">
      <svg class="crop crop--tl" aria-hidden="true"><use href="#crop" /></svg>
      <svg class="crop crop--tr" aria-hidden="true"><use href="#crop" /></svg>
      <svg class="crop crop--bl" aria-hidden="true"><use href="#crop" /></svg>
      <svg class="crop crop--br" aria-hidden="true"><use href="#crop" /></svg>

      <!-- Broadsheet Flag with Ears & Split-Crease Masthead -->
      <header v-if="showFlag" class="flag">
        <div class="ear">
          <span class="ear__label">{{ earLeftLabel }}</span>
          <span class="ear__val">{{ earLeftVal }}</span>
          <span class="ear__agate">{{ earLeftSub }}</span>
        </div>

        <h1 class="masthead">
          <NuxtLink to="/" aria-label="Entertrainer front page">
            <EdWordmark variant="mark" :size="56" />
            <span class="masthead__split">entertrainer</span>
          </NuxtLink>
        </h1>

        <div class="ear ear--right">
          <span class="ear__label">{{ earRightLabel }}</span>
          <span class="ear__val">{{ earRightVal }}</span>
          <span class="ear__agate">{{ earRightSub }}</span>
        </div>
      </header>

      <slot />
    </div>
  </div>
</template>
