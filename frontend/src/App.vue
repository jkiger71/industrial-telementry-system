<template>
  <div id="app">
    <banner/>
    <main class="main-content">
        <router-view />
    </main>
  </div>
</template>

<script setup>
import Banner from './components/Banner.vue';
</script>

<style>
/* Global styles only */
body {
  margin: 0;
  background-color: #f8fafc;
  color: #334155;
}

.main-content {
  max-width: 1200px;
  margin: 2rem auto;
  padding: 0 1.5rem;
}
</style>