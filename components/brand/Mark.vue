<script setup lang="ts">
import {
  BRAND_PALETTE,
  SNAKE_BODY_PATH,
  SNAKE_HEAD_PATH,
  SNAKE_SCALES,
  SNAKE_TONGUE_PATH
} from '~/utils/brandMark'

const props = withDefaults(defineProps<{ id: string; size?: number; tone?: 'sun' | 'ink' | 'paper' }>(), { size: 48, tone: 'sun' })
const fill = computed(() => props.tone === 'ink' ? 'var(--ink)' : props.tone === 'paper' ? 'var(--paper)' : 'var(--accent)')
const stroke = computed(() => props.tone === 'ink' ? 'var(--paper)' : props.tone === 'paper' ? 'var(--ink)' : 'var(--accent-ink)')
</script>

<template>
  <svg class="br-mark" :width="size" :height="size" viewBox="0 0 48 48" aria-hidden="true" focusable="false">
    <circle cx="24" cy="24" r="23" :fill="fill" />
    <g :stroke="stroke" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <template v-if="id === 'stack'">
        <rect x="11" y="29" width="26" height="6" rx="2" :fill="stroke" stroke="none" />
        <rect x="14" y="21" width="20" height="6" rx="2" :fill="stroke" stroke="none" opacity="0.72" />
        <rect x="17" y="13" width="14" height="6" rx="2" />
      </template>
      <template v-else-if="id === 'afterimage'">
        <circle cx="24" cy="24" r="12" />
        <circle cx="24" cy="24" r="6.5" />
        <circle cx="24" cy="24" r="2.4" :fill="stroke" stroke="none" />
      </template>
      <template v-else-if="id === 'mind-reader'">
        <path d="M9 24 C14 15.5 19 12 24 12 C29 12 34 15.5 39 24 C34 32.5 29 36 24 36 C19 36 14 32.5 9 24 Z" />
        <circle cx="24" cy="24" r="5" />
        <circle cx="24" cy="24" r="1.8" :fill="stroke" stroke="none" />
      </template>
      <template v-else>
        <g transform="translate(6.2 4.6) scale(0.16)" stroke="none">
          <path :d="SNAKE_BODY_PATH" :fill="stroke" />
          <g :fill="fill">
            <polygon
              v-for="(s, idx) in SNAKE_SCALES"
              :key="idx"
              :points="s.points"
              :transform="s.transform"
            />
          </g>
          <g transform="translate(106.0,122.0) rotate(180)">
            <path :d="SNAKE_TONGUE_PATH" fill="none" :stroke="BRAND_PALETTE.ember" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" />
            <path :d="SNAKE_HEAD_PATH" :fill="stroke" />
            <circle cx="7.4" cy="-3.4" r="3.4" :fill="fill" />
          </g>
        </g>
      </template>
    </g>
  </svg>
</template>

<style scoped>
.br-mark { display: block; flex: none; }
</style>
