<script setup>
import { ref, onMounted } from "vue";

const isTranslationFor = ref(false);

const displayText = ref("");

const currentWord = ref(null);
const lastWord = ref(null);

const fetchWord = async () => {
  try {
    const response = await fetch("http://localhost:8001/api/v1/word/random");

    if (!response.ok) {
      throw new Error(`Ошибка HTTP: ${response.status}`);
    }

    const data = await response.json();
    return data;
  } catch (error) {
    console.error("Ошибка запроса:", error);
    return null;
  }
};

const getWord = async () => {
  const result = await fetchWord();
  currentWord.value = result;

  displayText.value = currentWord.value.word;

  if (isTranslationFor.value === true) {
    displayText.value = currentWord.value.translation;
  }
};

const flipCard = () => {
  if (displayText.value === currentWord.value.word) {
    displayText.value = currentWord.value.translation;
  } else {
    displayText.value = currentWord.value.word;
  }
};

onMounted(async () => {
  await getWord();
  lastWord.value = currentWord.value;
});
</script>

<template>
  <div class="container text-center mt-5">
    <div class="d-flex flex-column flex-md-row gap-3">
      <div class="w-100">
        <div
          class="card bg-dark border-primary ratio ratio-16x9"
          @click="flipCard()"
        >
          <div class="d-flex justify-content-center align-items-center p-3">
            <h3 class="text-body-secondary">{{ displayText }}</h3>
          </div>
        </div>
        <div class="d-flex gap-2 m-2 mt-5">
          <button type="button" class="btn btn-secondary flex-fill">
            Назад
          </button>
          <button type="button" class="btn btn-primary flex-fill">Далее</button>
        </div>
      </div>
      <div class="w-100 p-3">
        <h4 class="mb-3">Настройки</h4>
        <div class="form-check form-switch d-flex flex-row gap-2 mx-5">
          <input
            class="form-check-input"
            type="checkbox"
            v-model="isTranslationFor"
            @click="flipCard()"
            id="flexSwitchCheckDefault"
          />
          <label class="form-check-label" for="flexSwitchCheckDefault"
            >Сначала перевод</label
          >
        </div>
      </div>
    </div>
  </div>
</template>
