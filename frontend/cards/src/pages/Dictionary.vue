<script setup>
import { ref, onMounted } from "vue";

const editingLeftId = ref(null);
const editingRightId = ref(null);

const wordpairs = ref([
  { id: 1, word: "test1", translation: "ttest1" },
  { id: 2, word: "test2", translation: "ttest2" },
]);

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
      <button type="button" class="btn btn-primary px-5">
        <i class="bi bi-search"></i>
      </button>
      <button type="button" class="btn btn-outline-success" @click="">
        <i class="bi bi-plus"></i>
      </button>
    </div>

    <div
      v-for="wordpair in wordpairs"
      :key="wordpair.id"
      class="d-flex flex-column gap-2 m-2"
    >
      <div class="d-flex flex-row gap-3">
        <button type="button" class="btn btn-danger">
          <i class="bi bi-trash-fill"></i>
        </button>

        <div class="d-flex flex-row gap-2 w-100">
          <p
            v-if="editingLeftId !== wordpair.id"
            class="lead text-light w-100 text-start mb-0"
          >
            {{ wordpair.word }}
          </p>
          <input
            v-else
            v-model="wordpair.word"
            type="text"
            class="form-control"
          />

          <button
            type="button"
            class="btn btn-outline-secondary"
            @click="
              editingLeftId =
                editingLeftId === wordpair.id ? null : wordpair.id;
              editingRightId = null;
            "
          >
            <i
              v-if="editingLeftId !== wordpair.id"
              class="bi bi-pencil-fill"
            ></i>
            <i v-else class="bi bi-check-lg"></i>
          </button>
        </div>

        <div class="d-flex flex-row gap-2 w-100">
          <p
            v-if="editingRightId !== wordpair.id"
            class="lead text-secondary w-100 text-start mb-0"
          >
            {{ wordpair.translation }}
          </p>
          <input
            v-else
            v-model="wordpair.translation"
            type="text"
            class="form-control"
          />

          <button
            type="button"
            class="btn btn-outline-secondary"
            @click="
              editingRightId =
                editingRightId === wordpair.id ? null : wordpair.id;
              editingLeftId = null;
            "
          >
            <i
              v-if="editingRightId !== wordpair.id"
              class="bi bi-pencil-fill"
            ></i>
            <i v-else class="bi bi-check-lg"></i>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
