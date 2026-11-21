<script setup>
const emit = defineEmits(["next"]);
</script>

<template>
  <div class="container text-center mt-5">
    <div class="d-flex flex-column flex-md-row gap-3">
      <div class="w-100">
        <div class="card bg-dark border-primary ratio ratio-16x9">
          <div class="d-flex justify-content-center align-items-center p-3">
            <h3 class="text-body-secondary">Карта</h3>
          </div>
        </div>
        <div class="d-flex gap-2 m-2 mt-5">
          <button type="button" class="btn btn-secondary flex-fill">
            Назад
          </button>
          <button type="button" class="btn btn-primary flex-fill">Далее</button>
        </div>
      </div>
      <div class="w-100 p-3">Чтоже тут</div>
    </div>
  </div>
</template>
