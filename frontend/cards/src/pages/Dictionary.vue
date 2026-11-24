<script setup>
import { ref, onMounted } from "vue";

const editingLeftId = ref(null);
const editingRightId = ref(null);

const isNewWord = ref(false);

const wordpairs = ref([]);

const removeWordPair = async (_id) => {
  try {
    const response = await fetch(`http://localhost:8001/api/v1/word/${_id}`, {
      method: "DELETE",
    });

    if (!response.ok) {
      throw new Error(`Ошибка HTTP: ${response.status}`);
    }

    let result = await response.json();
    wordpairs.value = wordpairs.value.filter((wordpair) => wordpair.id !== _id);
  } catch (error) {
    console.error("Ошибка запроса /api/v1/word:", error);
  }
};

const addWord = async (_word, _translation) => {
  try {
    const response = await fetch(`http://localhost:8001/api/v1/word`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ word: _word, translation: _translation }),
    });

    if (!response.ok) {
      throw new Error(`Ошибка HTTP: ${response.status}`);
    }

    let result = await response.json();
    wordpairs.value.push(result);
    isNewWord.value = false;
  } catch (error) {
    console.error("Ошибка запроса /api/v1/word:", error);
  }
};

const fetchCards = async (_text) => {
  try {
    const params = new URLSearchParams({ text: _text });
    const response = await fetch(
      `http://localhost:8001/api/v1/search?${params}`,
    );

    if (!response.ok) {
      throw new Error(`HTTP ошибка: ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    console.error("Ошибка запроса /api/v1/search:", error);
    return [];
  }
};

const setWordPairs = async (_text) => {
  const cardsResult = await fetchCards(_text);
  wordpairs.value = cardsResult.wordpairs;
};

onMounted(async () => {
  await setWordPairs("");
});
</script>

<template>
  <div class="container text-center mt-5">
    <div class="d-flex flex-row gap-2 mb-4">
      <input
        v-model="search_line_text"
        class="form-control"
        type="text"
        @keyup.enter="setWordPairs(search_line_text)"
        placeholder="Найти слово"
      />
      <button
        type="button"
        class="btn btn-primary px-5"
        @click="setWordPairs(search_line_text)"
      >
        <i class="bi bi-search"></i>
      </button>
      <button
        type="button"
        class="btn btn-outline-success"
        @click="isNewWord = true"
      >
        <i class="bi bi-plus"></i>
      </button>
    </div>

    <div v-if="isNewWord" class="d-flex flex-row gap-2 mb-5">
      <input
        v-model="addWordText"
        type="text"
        class="form-control"
        placeholder="Слово"
      />
      <input
        v-model="addTranslateText"
        type="text"
        class="form-control"
        placeholder="Перевод"
      />

      <button
        type="button"
        class="btn btn-success ms-2"
        @click="addWord(addWordText, addTranslateText)"
      >
        <i class="bi bi-check-lg"></i>
      </button>
      <button
        type="button"
        class="btn btn-outline-danger"
        @click="isNewWord = false"
      >
        <i class="bi bi-x-lg"></i>
      </button>
    </div>

    <div
      v-for="wordpair in wordpairs"
      :key="wordpair.id"
      class="d-flex flex-column gap-2 m-2"
    >
      <div class="d-flex flex-row gap-3">
        <button
          type="button"
          class="btn btn-danger"
          @click="removeWordPair(wordpair.id)"
        >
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
            placeholder="Слово"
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
            placeholder="Перевод"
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
