<script setup>
import { ref } from "vue";
import Cards from "./pages/Cards.vue";
import Dictionary from "./pages/Dictionary.vue";

import Navbar from "./components/Navbar.vue";

const currentPage = ref("cards");

import particlesConfig from "./assets/background.json";
</script>

<template>
  <Navbar @back="currentPage = 'cards'" @next="currentPage = 'dictionary'" />

  <div class="page-wrapper">
    <vue-particles id="tsparticles" :options="particlesConfig" />

    <main class="content">
      <Cards v-if="currentPage === 'cards'" />
      <Dictionary v-if="currentPage === 'dictionary'" />
    </main>
  </div>
</template>

<style scoped></style>
