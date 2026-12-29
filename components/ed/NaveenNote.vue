<script setup lang="ts">
/** A note from Naveen, under his film. It is written out the first time you reach it. */
const note = ref<HTMLElement | null>(null)
const written = ref(true)
onMounted(() => {
  if (!note.value || matchMedia('(prefers-reduced-motion: reduce)').matches || document.documentElement.getAttribute('data-reduce-motion') === 'on') return
  written.value = false
  const watcher = new IntersectionObserver(([e]) => { if (e?.isIntersecting) { written.value = true; watcher.disconnect() } }, { threshold: 0.02 })
  watcher.observe(note.value)
  onBeforeUnmount(() => watcher.disconnect())
})
</script>

<template>
  <div ref="note" class="note" :class="{ 'is-written': written }">
    <h1 class="note__hey">Hey, I'm Naveen.</h1>
    <p>I started out cleaning rooms in a hotel. If I did it well, nobody noticed. They just felt looked after. I still try to work that way.</p>
    <p>These days I design learning and make films about how your mind works. I love a good story, and I love finding out why it stayed with you.</p>
    <p>
      Stories, cognitive science, methods. Put them together and you get the science of
      <del>learning<svg viewBox="0 0 200 24" preserveAspectRatio="none" aria-hidden="true"><path d="M3 15 C40 6 70 18 104 11 S170 8 197 13" /></svg></del>
      <ins>knowing.</ins>
      You can learn a thing by Friday and lose it by Monday. When you know it, it's yours.
    </p>
    <p>So stay as long as you like. I'm glad you came.</p>
    <p class="note__sign">
      Naveen
      <svg viewBox="0 0 200 24" preserveAspectRatio="none" aria-hidden="true"><path d="M3 17 C60 4 130 4 197 10" /></svg>
    </p>
  </div>
</template>

<style scoped>
.note { max-width: 33em; color: #17181b; font: 400 clamp(20px, 2.1vw, 24px)/1.5 'Kalam', cursive; transform: rotate(-0.7deg); }
.note p { margin: 0 0 0.85em; text-wrap: pretty; }
.note__hey { margin: 0 0 0.35em; font: 400 clamp(38px, 5vw, 60px)/1.1 'Kalam', cursive; letter-spacing: -0.02em; }
.note del { position: relative; display: inline-block; color: #55534d; text-decoration: none; }
.note ins { margin-left: 0.28em; color: #c22f08; text-decoration: none; font-size: 1.22em; line-height: 1; }
.note svg { position: absolute; left: -4%; top: 34%; width: 108%; height: 0.6em; overflow: visible; }
.note path { fill: none; stroke: #ff4a1c; stroke-width: 3.5; stroke-linecap: round; vector-effect: non-scaling-stroke; }
.note .note__sign { position: relative; display: inline-block; margin: 0.1em 0 0; font-size: 1.9em; line-height: 1.1; transform: rotate(-3deg); }
.note__sign svg { top: 86%; height: 0.3em; }

/* Written a paragraph at a time, then the correction, then the name. */
.note > * { clip-path: inset(-20% -10% -20% -10%); }
.note:not(.is-written) > * { clip-path: inset(-20% 110% -20% -10%); }
.note.is-written > * { transition: clip-path 900ms cubic-bezier(0.4, 0, 0.3, 1); }
.note > :nth-child(2) { transition-delay: 350ms !important; }
.note > :nth-child(3) { transition-delay: 800ms !important; }
.note > :nth-child(4) { transition-delay: 1250ms !important; }
.note > :nth-child(5) { transition-delay: 2300ms !important; }
.note > :nth-child(6) { transition-delay: 2700ms !important; }
.note svg { clip-path: inset(-50% 0 -50% -5%); }
.note:not(.is-written) svg { clip-path: inset(-50% 105% -50% -5%); }
.note.is-written svg { transition: clip-path 420ms ease 2050ms; }
.note.is-written .note__sign svg { transition-delay: 3300ms; }
@media (prefers-reduced-motion: reduce) { .note *, .note.is-written > * { transition: none !important; } }
</style>
