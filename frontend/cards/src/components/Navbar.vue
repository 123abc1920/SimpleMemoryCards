<script setup>
import { ref } from "vue";
import { motion } from "motion-v";

const emit = defineEmits(["back", "next"]);
const activeTab = ref("home");
</script>

<template>
  <nav class="navbar navbar-expand-lg bg-primary px-4">
    <h3 class="text-white">Cards</h3>

    <ul class="nav nav-tabs m-2" role="tablist">
      <li class="nav-item position-relative" role="presentation">
        <button
          type="button"
          class="nav-link border-0 text-white rounded-3 position-relative z-1 bg-transparent"
          role="tab"
          @click="
            activeTab = 'home';
            emit('back');
          "
        >
          Cards
        </button>
        <motion.div
          v-if="activeTab === 'home'"
          layout-id="tab-indicator"
          :transition="{ type: 'spring', stiffness: 180, damping: 25 }"
          class="position-absolute top-0 start-0 w-100 h-100 border border-bottom-0 rounded-3 bg-secondary"
        />
      </li>

      <li class="nav-item position-relative" role="presentation">
        <button
          type="button"
          class="nav-link border-0 text-white rounded-3 position-relative z-1 bg-transparent"
          role="tab"
          @click="
            activeTab = 'profile';
            emit('next');
          "
        >
          Dictionary
        </button>
        <motion.div
          v-if="activeTab === 'profile'"
          layout-id="tab-indicator"
          :transition="{ type: 'spring', stiffness: 180, damping: 25 }"
          class="position-absolute top-0 start-0 w-100 h-100 border border-bottom-0 rounded-3 bg-secondary"
        />
      </li>
    </ul>
  </nav>
</template>

<style scoped></style>
