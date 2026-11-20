<script setup>
import { ref } from "vue";
import Cards from "./pages/Cards.vue";
import Dictionary from "./pages/Dictionary.vue";

const currentPage = ref("first");
</script>

<template>
  <Transition name="fade" mode="out-in">
    <Cards v-if="currentPage === 'first'" @next="currentPage = 'second'" />
    <Dictionary v-else @back="currentPage = 'first'" />
  </Transition>
</template>

<style scoped></style>
