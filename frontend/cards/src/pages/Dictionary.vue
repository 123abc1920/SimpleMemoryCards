<script setup>
const emit = defineEmits(["back"]);
</script>

<template>
  <div class="container text-center mt-5">
    <h1>Вторая страница</h1>
    <button @click="emit('back')" class="btn btn-primary">
      Перейти дальше →
    </button>
  </div>
</template>
