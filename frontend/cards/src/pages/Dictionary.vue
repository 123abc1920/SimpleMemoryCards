<script setup>
const emit = defineEmits(["back"]);
</script>

<template>
  <div class="container text-center mt-5">
    <div class="gap-3">
      <div class="p-3 container">
        <input class="form-control col" type="text" placeholder="Default input" />
        <button type="button col" class="btn btn-primary">Primary</button>
      </div>
      <div class="p-3">Блок 2</div>
      <div class="p-3">Блок 3</div>
    </div>
  </div>
</template>
