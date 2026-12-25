<script setup lang="ts">
const year = new Date().getFullYear()
</script>

<template>
  <footer class="sc-ft">
    <div class="sc-ft__in">
      <div class="sc-ft__brand">
        <EdWordmark variant="full" :size="28" />
        <p>Playful cognitive science, bilingual films, a free Rise 360 block builder, and AI skills by Naveen Jose.</p>
      </div>

      <nav class="sc-ft__links" aria-label="Footer navigation">
        <NuxtLink to="/elevate">Mind Glitch</NuxtLink>
        <NuxtLink to="/empower">Rise Studio &amp; Skills</NuxtLink>
        <NuxtLink to="/engage">Cognitive Labs</NuxtLink>
        <a href="mailto:mail@entertrainer.in">Email</a>
        <a href="https://linkedin.com/in/entertrainer" target="_blank" rel="noopener noreferrer">LinkedIn</a>
      </nav>

      <div class="sc-ft__meta">
        <span>&copy; {{ year }} entertrainer.in</span>
        <span>Entertrainer is not a typo.</span>
      </div>
    </div>
  </footer>
</template>

<style scoped>
.sc-ft {
  background: #FFF8F3;
  color: #1F1D2B;
  border-top: 2.5px solid #1F1D2B;
  margin-top: 40px;
}

.sc-ft__in {
  max-width: 1180px;
  margin: 0 auto;
  padding: 36px clamp(16px, 4vw, 36px) calc(28px + var(--safe-bottom, 0px));
  display: grid;
  gap: 24px;
}

.sc-ft__brand { display: grid; gap: 10px; max-width: 44ch; }
.sc-ft__brand p { margin: 0; font-family: var(--font-sc-body); font-size: 14.5px; line-height: 1.5; color: #5C5570; }

.sc-ft__links {
  display: flex;
  flex-wrap: wrap;
  gap: 10px 22px;
}
.sc-ft__links a {
  font-family: var(--font-sc-display);
  font-weight: 600;
  font-size: 15px;
  color: #1F1D2B;
  text-decoration: underline;
  text-decoration-color: #F67499;
  text-decoration-thickness: 2.5px;
  text-underline-offset: 4px;
}
.sc-ft__links a:hover { background: #FFD43B; text-decoration-color: #1F1D2B; }

.sc-ft__meta {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 8px 18px;
  padding-top: 16px;
  border-top: 1.5px dashed rgba(31, 29, 43, 0.25);
  font-family: var(--font-sc-mono);
  font-size: 11.5px;
  color: #5C5570;
}
</style>
