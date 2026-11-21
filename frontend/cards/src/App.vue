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

  <main class="page-wrapper">
    <vue-particles class="z-n1 position-absolute" id="tsparticles" :options="particlesConfig" />

    <div class="content">
      <Cards v-if="currentPage === 'cards'" />
      <Dictionary v-if="currentPage === 'dictionary'" />
    </div>
  </main>
</template>

<style scoped></style>
