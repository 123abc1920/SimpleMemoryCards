<script setup>
import { ref } from "vue";
import Cards from "./pages/Cards.vue";
import Dictionary from "./pages/Dictionary.vue";

import { AnimatePresence, motion } from "motion-v";

import Navbar from "./components/Navbar.vue";

const currentPage = ref("cards");

import particlesConfig from "./assets/background.json";
</script>

<template>
  <Navbar @back="currentPage = 'cards'" @next="currentPage = 'dictionary'" />

  <main class="page-wrapper">
    <vue-particles
      class="z-n1 position-absolute"
      id="tsparticles"
      :options="particlesConfig"
    />

    <AnimatePresence mode="popLayout">
      <motion.div
        :key="currentPage"
        :initial="{ opacity: 0, y: 50 }"
        :animate="{ opacity: 1, y: 0 }"
        :exit="{ opacity: 0, y: -50 }"
        :transition="{ duration: 1 }"
      >
        <Cards v-if="currentPage === 'cards'" />
        <Dictionary v-else />
      </motion.div>
    </AnimatePresence>
  </main>
</template>

<style scoped></style>
