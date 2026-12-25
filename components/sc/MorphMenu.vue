<script setup lang="ts">
const route = useRoute()
const open = ref(false)
const { pop, hover } = usePlayfulSfx()

function isActive(path: string) {
  if (path === '/') return route.path === '/'
  return route.path.startsWith(path)
}

watch(() => route.fullPath, () => {
  open.value = false
})

function onToggle() {
  pop()
  open.value = !open.value
}
</script>

<template>
  <menu class="sc-pill-menu" :class="{ 'is-active': open }" aria-label="Main site menu">
    <button
      type="button"
      class="menu-trigger"
      :aria-expanded="open"
      :aria-label="open ? 'Close navigation menu' : 'Open navigation menu'"
      @mouseenter="hover()"
      @click="onToggle"
    >
      <div class="inner">
        <svg viewBox="0 0 200 200" aria-hidden="true">
          <g fill="none" fill-rule="evenodd" stroke="none" stroke-width="1">
            <g id="bottom-wrapper">
              <rect id="bottom" width="160" height="20" x="20" y="142.5" fill="#18141E" rx="10" />
            </g>
            <rect id="center" width="140" height="20" x="20" y="87.5" fill="#18141E" rx="10" />
            <g id="top-wrapper">
              <rect id="top" width="160" height="20" x="20" y="37.5" fill="#18141E" rx="10" />
            </g>
          </g>
        </svg>
      </div>
    </button>

    <div class="menu-items">
      <ul class="menu-list">
        <li>
          <NuxtLink to="/" title="Studio Room" :class="{ 'is-active': isActive('/') }" @mouseenter="hover()" @click="pop()">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <path d="M3 10.5L12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1v-9.5Z" />
            </svg>
          </NuxtLink>
        </li>
        <li>
          <NuxtLink to="/about" title="About Naveen" :class="{ 'is-active': isActive('/about') }" @mouseenter="hover()" @click="pop()">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <circle cx="12" cy="8" r="4" /><path d="M5 20a7 7 0 0 1 14 0" />
            </svg>
          </NuxtLink>
        </li>
        <li>
          <NuxtLink to="/work" title="Work & Studio" :class="{ 'is-active': isActive('/work') || isActive('/empower') || isActive('/elevate') || isActive('/engage') }" @mouseenter="hover()" @click="pop()">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <path d="M3 7a2 2 0 0 1 2-2h5l2 2h7a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7Z" />
            </svg>
          </NuxtLink>
        </li>
        <li class="email-desktop">
          <a href="mailto:mail@entertrainer.in" title="Email Naveen" @mouseenter="hover()" @click="pop()">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <rect x="3" y="5" width="18" height="14" rx="2" /><path d="M3 7l9 6 9-6" />
            </svg>
          </a>
        </li>
      </ul>

      <ul class="social-list">
        <li class="email-mobile">
          <a href="mailto:mail@entertrainer.in" title="Email" @click="pop()">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <rect x="3" y="5" width="18" height="14" rx="2" /><path d="M3 7l9 6 9-6" />
            </svg>
          </a>
        </li>
        <li>
          <NuxtLink to="/empower#rise-studio" title="Rise Studio" :class="{ 'is-active': isActive('/empower') }" @click="pop()">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <rect x="3" y="4" width="18" height="16" rx="2" /><path d="M8 9h8M8 13h5" />
            </svg>
          </NuxtLink>
        </li>
        <li>
          <NuxtLink to="/elevate" title="Mind Glitch" :class="{ 'is-active': isActive('/elevate') }" @click="pop()">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <polygon points="7 5 19 12 7 19 7 5" />
            </svg>
          </NuxtLink>
        </li>
        <li>
          <NuxtLink to="/engage" title="Cognitive Labs" :class="{ 'is-active': isActive('/engage') }" @click="pop()">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <circle cx="12" cy="12" r="8" /><circle cx="12" cy="12" r="3" />
            </svg>
          </NuxtLink>
        </li>
      </ul>
    </div>
  </menu>
</template>

<style scoped>
.sc-pill-menu {
  --menu-width: 60px;
  --menu-item-width: 46px;
  --menu-item-padding: 7px;
  --menu-icon-width: 50%;
  --menu-list-gap: 7px;
  --menu-gap: 24px;
  width: var(--menu-width);
  height: var(--menu-width);
  margin: 0;
  padding: 0;
  top: var(--menu-gap);
  right: var(--menu-gap);
  z-index: 650;
  box-sizing: content-box;
  background-color: #FFFFFF;
  color: #18141E;
  border-radius: 100px;
  transition: transform 0.3s ease, height 0.45s cubic-bezier(0.58, -0.5, 0.28, 1.5);
  display: block;
  position: fixed;
  overflow: hidden;
  box-shadow: 0 10px 20px rgba(0, 0, 0, 0.14);
}
.sc-pill-menu.is-active {
  height: 274px;
}
.sc-pill-menu.is-active .menu-list {
  opacity: 1;
  transition-delay: 0.22s;
}
.sc-pill-menu.is-active .menu-trigger #center { width: 0; }
.sc-pill-menu.is-active .menu-trigger #top-wrapper { transform: rotate(45deg); }
.sc-pill-menu.is-active .menu-trigger #top { transform: translateY(26.5%); }
.sc-pill-menu.is-active .menu-trigger #bottom-wrapper { transform: rotate(-45deg); }
.sc-pill-menu.is-active .menu-trigger #bottom { transform: translateY(-27%); }

.menu-trigger {
  border: 0;
  padding: 0;
  margin: 0;
  background: transparent;
  cursor: pointer;
  display: block;
}
.menu-trigger .inner {
  width: var(--menu-width);
  height: var(--menu-width);
  padding: var(--menu-item-padding);
  align-items: center;
  display: grid;
}
.menu-trigger svg {
  width: var(--menu-icon-width);
  margin: auto;
  display: block;
}
.menu-trigger g { transform-origin: 50%; }
.menu-trigger #center { transition: width 0.3s cubic-bezier(0.58, -0.5, 0.28, 1.5); }
.menu-trigger #top-wrapper,
.menu-trigger #top,
.menu-trigger #bottom-wrapper,
.menu-trigger #bottom {
  transition: transform 0.3s cubic-bezier(0.58, -0.5, 0.28, 1.5);
}

.menu-list,
.social-list {
  list-style: none;
  margin: 0;
  top: var(--menu-width);
  gap: var(--menu-list-gap);
  padding: var(--menu-item-padding);
  width: 100%;
  transition: all 0.28s ease;
  display: grid;
  position: absolute;
  left: 0;
}
.menu-list { opacity: 0; }
.social-list { visibility: hidden; }

.menu-list a,
.social-list a {
  width: var(--menu-item-width);
  height: var(--menu-item-width);
  transform-origin: 50%;
  background-color: #EEEEEE;
  color: #18141E;
  border-radius: 50%;
  align-items: center;
  justify-items: center;
  transition: transform 0.25s cubic-bezier(0.34, 1.56, 0.64, 1), background-color 0.25s ease;
  display: grid;
}
.menu-list a svg,
.social-list a svg {
  width: 21px;
  height: 21px;
  display: block;
}
.menu-list a.is-active,
.social-list a.is-active {
  background-color: #FFDDE6;
  color: #C23B65;
}
.email-mobile { display: none; }

@media (min-width: 768px) {
  .sc-pill-menu:not(.is-active):hover { transform: scale(1.08); }
  .menu-list a:hover { transform: scale(1.13); background-color: #FFDDE6; }
}

@media (max-width: 767px) {
  .sc-pill-menu {
    --menu-width: 54px;
    --menu-item-width: 38px;
    --menu-item-padding: 6px;
    --menu-list-gap: 5px;
    bottom: calc(18px + var(--safe-bottom, 0px));
    left: 50%;
    right: unset;
    top: unset;
    width: auto;
    max-width: calc(100vw - 20px);
    transform: translateX(-50%);
    height: var(--menu-width) !important;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.14);
  }
  .menu-trigger { display: none; }
  .menu-items {
    display: flex;
    overflow: hidden;
  }
  .menu-list,
  .social-list {
    opacity: 1;
    gap: 5px;
    display: flex;
    position: relative;
    top: 0;
    width: auto;
  }
  .menu-list a svg,
  .social-list a svg {
    width: 18px;
    height: 18px;
  }
  .email-desktop { display: none; }
  .email-mobile { display: block; }
  .social-list {
    visibility: visible;
    padding-left: 0;
  }
  .social-list::before {
    content: "";
    margin-right: 2px;
    background-color: #DDDDDD;
    width: 1px;
    height: 26px;
    align-self: center;
    display: block;
  }
}
</style>
