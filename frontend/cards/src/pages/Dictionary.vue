<script setup>
import { ref, onMounted } from "vue";

const editRightWord = ref(false);
const editLeftWord = ref(false);

const cards = ref([]);

/*const fetchCards = async () => {
  const response = await fetch("http://localhost:8000/api/v1/search");
  const data = await response.json();

  cards.value = data.map((item) => ({
    ...item,
    isEditingLeft: false,
    isEditingRight: false,
  }));
};*/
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
        <button type="button" class="btn btn-danger">
          <i class="bi bi-trash-fill"></i>
        </button>

        <div class="d-flex flex-row gap-2 w-100">
          <p v-if="!editLeftWord" class="lead text-light w-100 text-start mb-0">
            Слово
          </p>
          <input v-else type="text" class="form-control" value="Слово" />

          <button
            type="button"
            class="btn btn-outline-secondary"
            @click="editLeftWord = !editLeftWord"
          >
            <i v-if="!editLeftWord" class="bi bi-pencil-fill"></i>
            <i v-else class="bi bi-check-lg"></i>
          </button>
        </div>

        <div class="d-flex flex-row gap-2 w-100">
          <p
            v-if="!editRightWord"
            class="lead text-secondary w-100 text-start mb-0"
          >
            Слово
          </p>
          <input v-else type="text" class="form-control" value="Слово" />

          <button
            type="button"
            class="btn btn-outline-secondary"
            @click="editRightWord = !editRightWord"
          >
            <i v-if="!editRightWord" class="bi bi-pencil-fill"></i>
            <i v-else class="bi bi-check-lg"></i>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
