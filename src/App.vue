<template>
  <nav class="game-nav">
    <template v-if="showNav">
      <RouterLink to="/dategolf" class="nav-link">DateGolf</RouterLink>
      <RouterLink to="/datepick" class="nav-link">DatePick</RouterLink>
      <!-- Also highlighted on the /dateflow/play game pages -->
      <RouterLink to="/dateflow" class="nav-link" :class="{ 'router-link-active': route.path.startsWith('/dateflow') }">DateFlow</RouterLink>
    </template>
    <!-- Welcome popup and streak/calendar only on the daily games; key re-mounts it when the route's game changes -->
    <genwise-auth
      v-if="authGame"
      :key="authGame"
      class="auth"
      :game="authGame"
      :stats="welcomeOn ? route.path.split('/')[1] : null"
      :welcome="welcomeOn ? '' : null"
      welcome-text="Sign in to use one GenWise account across all the games, or play as a guest."
    />
  </nav>
  <RouterView />
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { RouterView, RouterLink, useRoute } from 'vue-router'

const route = useRoute()

const subdomains = ['dategolf.', 'datepick.', 'dateflow.']
const showNav = !subdomains.some((s) => window.location.hostname.startsWith(s))

const GAMES: Record<string, string> = { dategolf: 'DateGolf', datepick: 'DatePick', dateflow: 'DateFlow' }
// Empty until the router resolves, so the popup doesn't open with the wrong game's name
const authGame = computed(() => GAMES[route.path.split('/')[1] ?? ''] ?? (route.name ? 'DateGolf' : ''))
const welcomeOn = computed(() => route.path.startsWith('/dategolf') || route.path.startsWith('/datepick'))
</script>

<style scoped>
/* 40px: the views size themselves as calc(100dvh - 40px) */
.game-nav {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 1.5rem;
  height: 40px;
  padding: 0 1rem;
  background: #09090b;
  border-bottom: 1px solid #27272a;
}

.nav-link {
  font-size: 0.8rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  color: #71717a;
  text-decoration: none;
  padding: 0.25rem 0.75rem;
  border-radius: 0.375rem;
  transition: color 0.15s, background 0.15s;
}

.auth {
  position: absolute;
  right: 0.75rem;
  color: #a1a1aa;
}

.auth::part(signin) {
  padding: 4px 12px;
  font-size: 0.8rem;
}

.nav-link:hover {
  color: #fff;
}

.nav-link.router-link-active {
  color: #fff;
  background: #27272a;
}
</style>
