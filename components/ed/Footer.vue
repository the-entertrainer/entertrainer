<script setup lang="ts">
const year = new Date().getFullYear()
</script>

<template>
  <footer class="sc-ft">
    <div class="sc-ft__in">
      <div class="sc-ft__row">
        <div class="sc-ft__brand">
          <EdWordmark variant="full" :size="24" />
          <p>Entertrainer is not a typo.</p>
        </div>

        <nav class="sc-ft__links" aria-label="Footer navigation">
          <NuxtLink to="/elevate">Mind Glitch</NuxtLink>
          <NuxtLink to="/empower#rise-studio">Rise Studio</NuxtLink>
          <NuxtLink to="/engage">Cognitive Labs</NuxtLink>
          <NuxtLink to="/empower#portable-skills">AI Skills</NuxtLink>
          <a href="mailto:mail@entertrainer.in">Email</a>
          <a href="https://linkedin.com/in/entertrainer" target="_blank" rel="noopener noreferrer">LinkedIn</a>
        </nav>
      </div>

      <div class="sc-ft__meta">
        <span>&copy; {{ year }} entertrainer.in &middot; Naveen Jose</span>
        <span class="sc-ft__sign">~ Curiosity first ~</span>
      </div>
    </div>
  </footer>
</template>

<style scoped>
.sc-ft {
  background: transparent;
  color: #231C22;
  margin-top: clamp(24px, 5vw, 56px);
}

.sc-ft__in {
  max-width: 980px;
  margin: 0 auto;
  padding: 28px clamp(20px, 4.5vw, 40px) calc(28px + var(--safe-bottom, 0px));
  border-top: 1px solid rgba(35, 28, 34, 0.11);
  display: grid;
  gap: 20px;
}

.sc-ft__row {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 16px 28px;
}

.sc-ft__brand {
  display: grid;
  gap: 4px;
}
.sc-ft__brand p {
  margin: 0;
  font-family: var(--font-sc-display);
  font-style: italic;
  font-size: 13.5px;
  color: #655A63;
}

.sc-ft__links {
  display: flex;
  flex-wrap: wrap;
  gap: 8px 20px;
}
.sc-ft__links a {
  font-family: var(--font-sc-body);
  font-size: 13.5px;
  font-weight: 500;
  color: #231C22;
  opacity: 0.76;
  text-decoration: none;
  border-bottom: 1px solid transparent;
  padding-bottom: 1px;
  transition: opacity 0.2s ease, color 0.2s ease, border-color 0.2s ease;
}
.sc-ft__links a:hover {
  opacity: 1;
  color: #C23B65;
  border-bottom-color: #F67499;
}

.sc-ft__meta {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 8px 18px;
  font-family: var(--font-sc-mono);
  font-size: 11px;
  color: #655A63;
}

.sc-ft__sign {
  font-family: var(--font-sc-display);
  font-style: italic;
  font-size: 13px;
  color: #C23B65;
  opacity: 0.85;
}
</style>
