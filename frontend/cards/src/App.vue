<script setup>
import { ref } from "vue";
import Cards from "./pages/Cards.vue";
import Dictionary from "./pages/Dictionary.vue";

import Navbar from "./components/Navbar.vue";

const currentPage = ref("cards");
</script>

<template>
  <Navbar @back="currentPage = 'cards'" @next="currentPage = 'dictionary'" />

  <Cards v-if="currentPage === 'cards'" />
  <Dictionary v-if="currentPage === 'dictionary'" />
</template>

<style scoped></style>
