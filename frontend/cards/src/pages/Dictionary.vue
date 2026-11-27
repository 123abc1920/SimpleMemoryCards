<script setup>
import { ref, onMounted } from "vue";
import { motion, AnimatePresence } from "motion-v";

const editingId = ref(null);

const isNewWord = ref(false);

const wordpairs = ref([]);

const updateWordPair = async (_id, _word, _translation) => {
  try {
    const response = await fetch("/api/v1/word", {
      method: "PUT",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        id: _id,
        word: _word,
        translation: _translation,
      }),
    });

    if (!response.ok) {
      throw new Error(`Ошибка HTTP: ${response.status}`);
    }

    const updatedWordPair = await response.json();
    const index = wordpairs.value.findIndex(
      (item) => item.id === updatedWordPair.id,
    );
    if (index !== -1) {
      wordpairs.value[index] = updatedWordPair;
    }
  } catch (error) {
    console.error("Ошибка запроса /api/v1/word:", error);
  }
};

const removeWordPair = async (_id) => {
  try {
    const response = await fetch(`/api/v1/word/${_id}`, {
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
    const response = await fetch(`/api/v1/word`, {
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
    const response = await fetch(`/api/v1/word/search?${params}`);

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
  _text ??= "";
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

    <AnimatePresence>
      <motion.div
        v-if="isNewWord"
        :key="isNewWord"
        :initial="{ opacity: 0, height: 0 }"
        :animate="{ opacity: 1, height: 'auto' }"
        :exit="{ opacity: 0, height: 0 }"
        :transition="{ duration: 1 }"
        style="overflow: hidden"
      >
        <div class="d-flex flex-row gap-2 pb-5">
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
            @click="
              addWord(addWordText, addTranslateText);
              addWordText = '';
              addTranslateText = '';
            "
          >
            <i class="bi bi-check-lg"></i>
          </button>
          <button
            type="button"
            class="btn btn-outline-danger"
            @click="
              isNewWord = false;
              addWordText = '';
              addTranslateText = '';
            "
          >
            <i class="bi bi-x-lg"></i>
          </button>
        </div>
      </motion.div>
    </AnimatePresence>

    <div class="d-flex flex-column gap-2">
      <AnimatePresence mode="wait">
        <motion.div
          v-if="wordpairs.length > 0"
          key="list"
          :initial="{ opacity: 0 }"
          :animate="{ opacity: 1 }"
          :exit="{ opacity: 0 }"
          :transition="{ duration: 0.3 }"
          class="d-flex flex-column gap-2"
        >
          <AnimatePresence>
            <motion.div
              v-for="wordpair in wordpairs"
              :key="wordpair.id"
              layout
              :initial="{ opacity: 0, x: -15 }"
              :animate="{ opacity: 1, x: 0 }"
              :exit="{ opacity: 0, x: 15 }"
              :transition="{ duration: 0.5 }"
              class="d-flex flex-row gap-4 align-items-center hoverable"
            >
              <button
                type="button"
                class="btn btn-danger"
                @click="removeWordPair(wordpair.id)"
              >
                <i class="bi bi-trash-fill"></i>
              </button>

              <div class="d-flex flex-row gap-2 w-100 underline-div">
                <p
                  v-if="editingId !== wordpair.id"
                  class="lead text-light w-100 text-start mb-0"
                >
                  {{ wordpair.word }}
                </p>
                <input
                  v-else
                  v-model="wordpair.word"
                  type="text"
                  placeholder="Слово"
                  class="form-control w-100"
                />

                <p
                  v-if="editingId !== wordpair.id"
                  class="lead text-primary w-100 text-start mb-0"
                >
                  {{ wordpair.translation }}
                </p>
                <input
                  v-else
                  v-model="wordpair.translation"
                  type="text"
                  placeholder="Перевод"
                  class="form-control w-100"
                />
              </div>

              <button
                type="button"
                class="btn btn-outline-secondary"
                @click="
                  if (editingId === null) {
                    editingId = wordpair.id;
                  } else {
                    updateWordPair(
                      wordpair.id,
                      wordpair.word,
                      wordpair.translation,
                    );
                    editingId = null;
                  }
                "
              >
                <i
                  v-if="editingId !== wordpair.id"
                  class="bi bi-pencil-fill"
                ></i>
                <i v-else class="bi bi-check-lg"></i>
              </button>
            </motion.div>
          </AnimatePresence>
        </motion.div>

        <motion.div
          v-else
          key="empty"
          :initial="{ opacity: 0 }"
          :animate="{ opacity: 1 }"
          :exit="{ opacity: 0 }"
          :transition="{ duration: 0.3 }"
          class="text-center"
        >
          <i class="bi bi-book-half mb-0 p-0" style="font-size: 16rem"></i>
          <h1 class="mt-0 p-0">Слова не найдены!</h1>
        </motion.div>
      </AnimatePresence>
    </div>
  </div>
</template>

<style scoped></style>
