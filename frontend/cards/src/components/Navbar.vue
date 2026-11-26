<script setup>
const emit = defineEmits(["next", "back"]);
</script>

<template>
  <nav class="navbar navbar-expand-lg bg-primary px-4">
    <h3 class="text-white">Cards</h3>
    <ul class="nav nav-tabs m-2" role="tablist">
      <li class="nav-item" role="presentation">
        <button
          class="nav-link active text-white rounded-3"
          data-bs-toggle="tab"
          aria-selected="true"
          role="tab"
          @click="emit('back')"
        >
          Home
        </button>
      </li>
      <li class="nav-item" role="presentation">
        <button
          class="nav-link text-white rounded-3"
          data-bs-toggle="tab"
          aria-selected="false"
          role="tab"
          tabindex="-1"
          @click="emit('next')"
        >
          Profile
        </button>
      </li>
    </ul>
  </nav>
</template>

<style scoped></style>
