<script setup lang="ts">
import { useContentStore } from '~/stores/content'

const store = useContentStore()
const year = new Date().getFullYear()
const linkedin = computed(() => store.socialLinks.find((s) => s.platform === 'linkedin')?.url ?? 'https://linkedin.com/in/entertrainer')
</script>

<template>
  <footer class="ft">
    <div class="ft__inner">
      <div class="ft__top">
        <div class="ft__brand">
          <EdWordmark variant="full" :size="30" />
          <p class="ft__note">Cognitive science, Storyline 360 interactivities, and portable AI workflows for instructional designers.</p>
        </div>

        <nav class="ft__links br-meta" aria-label="Footer navigation">
          <NuxtLink to="/elevate">01 · Elevate</NuxtLink>
          <NuxtLink to="/empower">02 · Empower</NuxtLink>
          <NuxtLink to="/engage">03 · Engage</NuxtLink>
          <a :href="`mailto:${store.email}`">{{ store.email }}</a>
          <a :href="linkedin" target="_blank" rel="noopener noreferrer">LinkedIn</a>
        </nav>
      </div>

      <div class="ft__mega" aria-hidden="true">ENTERTRAINER</div>

      <div class="ft__bottom br-meta">
        <span>© {{ year }} entertrainer.in</span>
        <span>Entertrainer is not a typo.</span>
      </div>
    </div>
  </footer>
</template>

<style scoped>
.ft {
  background: #060608;
  color: #f5f2ea;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  overflow: hidden;
  width: 100%;
  --ink: #f5f2ea;
  --paper: #060608;
}

.ft__inner {
  width: 100%;
  max-width: 1280px;
  margin: 0 auto;
  padding: clamp(40px, 6vw, 72px) clamp(18px, 4vw, 40px) calc(28px + var(--safe-bottom, 0px));
  display: grid;
  gap: clamp(24px, 4vw, 40px);
  box-sizing: border-box;
}

.ft__top {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-start;
  gap: 24px 32px;
  min-width: 0;
}

.ft__brand { display: grid; gap: 12px; max-width: 34ch; min-width: 0; }
.ft__note { margin: 0; font: 400 14.5px/1.55 var(--font-ui); color: rgba(245, 242, 234, 0.68); }

.ft__links {
  display: flex;
  flex-wrap: wrap;
  gap: 4px 20px;
  align-items: center;
  max-width: 100%;
  min-width: 0;
}
.ft__links a {
  display: inline-flex;
  align-items: center;
  min-height: 44px;
  color: rgba(245, 242, 234, 0.85);
  text-decoration: none;
  overflow-wrap: anywhere;
  transition: color 0.18s ease;
}
.ft__links a:hover { color: #ffd43b; }

.ft__mega {
  font-family: var(--font-ui);
  font-weight: 800;
  font-size: clamp(32px, 10.6vw, 152px);
  line-height: 0.88;
  letter-spacing: -0.05em;
  color: transparent;
  -webkit-text-stroke: 1px rgba(255, 255, 255, 0.18);
  user-select: none;
  white-space: nowrap;
  overflow: hidden;
  max-width: 100%;
  text-align: center;
}

.ft__bottom {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 8px 20px;
  padding-top: 16px;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  color: rgba(245, 242, 234, 0.56);
  font-size: 10.5px;
}
</style>
