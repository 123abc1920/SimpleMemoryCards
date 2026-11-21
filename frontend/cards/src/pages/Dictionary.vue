<script setup>
const emit = defineEmits(["back"]);
</script>

<template>
  <div class="container text-center mt-5">
    <div class="d-flex flex-row gap-2 mb-4">
      <input class="form-control" type="text" placeholder="Найти слово" />
      <button type="button" class="btn btn-primary">
        <i class="bi bi-search"></i>
      </button>
    </div>

    <div class="d-flex flex-column gap-2 m-2">
      <div class="d-flex flex-row gap-3">
        <div class="d-flex flex-row gap-2 w-100">
          <p class="lead text-primary w-100 text-start mb-0">Слово</p>
          <button type="button" class="btn btn-outline-secondary">
            <i class="bi bi-pencil-fill"></i>
          </button>
        </div>
        <div class="d-flex flex-row gap-2 w-100">
          <p class="lead text-secondary w-100 text-start mb-0">Слово</p>
          <button type="button" class="btn btn-outline-secondary">
            <i class="bi bi-pencil-fill"></i>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
