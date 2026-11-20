<script setup>
const emit = defineEmits(["next"]);
</script>

<template>
  <div class="container text-center mt-5">
    <h1>Первая страница</h1>
    <button @click="emit('next')" class="btn btn-primary">
      Перейти дальше →
    </button>
  </div>
</template>
