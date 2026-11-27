<script setup>
import { ref, onMounted } from "vue";
import { motion } from "motion-v";

const isTranslationFirst = ref(false);

const displayText = ref("");

const currentWord = ref(null);
const lastWord = ref(null);

const isOnLast = ref(false);
const isFlipped = ref(false);

const fetchWord = async () => {
  try {
    const response = await fetch("/api/v1/word/random");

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

const getDisplayTest = (word) => {
  if (!word) {
    displayText.value = "Слов не найдено!";
    return;
  }

  let newDisplayText = "";

  if (isTranslationFirst.value === true) {
    if (isFlipped.value === true) {
      newDisplayText = word.word;
    } else {
      newDisplayText = word.translation;
    }
  } else {
    if (isFlipped.value === true) {
      newDisplayText = word.translation;
    } else {
      newDisplayText = word.word;
    }
  }

  displayText.value = newDisplayText;
};

const getWord = async () => {
  const result = await fetchWord();
  currentWord.value = result;
  getDisplayTest(currentWord.value);
};

const flipCard = () => {
  isFlipped.value = !isFlipped.value;
  console.log(isFlipped.value);
  if (isOnLast.value === false) {
    getDisplayTest(currentWord.value);
  } else {
    getDisplayTest(lastWord.value);
  }
};

const nextWordFun = async () => {
  isFlipped.value = false;
  if (isOnLast.value === false) {
    lastWord.value = currentWord.value;
    await getWord();
  }
  isOnLast.value = false;
  getDisplayTest(currentWord.value);
};

const lastWordFun = async () => {
  isFlipped.value = false;
  getDisplayTest(lastWord.value);
  isOnLast.value = true;
};

onMounted(async () => {
  await getWord();
  lastWord.value = currentWord.value;
});

const pulseKey = ref(0);

const isAnimating = ref(false);

const textAngle = ref(0);

function handleFlip() {
  if (isAnimating.value) return;

  textAngle.value = 0;

  isAnimating.value = true;
  pulseKey.value++;

  setTimeout(() => {
    textAngle.value = 180;
    flipCard();
  }, 200);

  setTimeout(() => {
    isAnimating.value = false;
  }, 1000);
}
</script>

<template>
  <div class="container text-center mt-5">
    <div class="d-flex flex-column flex-md-row gap-3">
      <div class="w-100" style="perspective: 1200px">
        <motion.div
          :key="pulseKey"
          :animate="
            pulseKey > 0
              ? {
                  rotateY: [0, -180],
                  originX: [1, 0.5],
                }
              : {}
          "
          :transition="{
            duration: 1,
          }"
          class="card bg-dark border-primary ratio ratio-16x9 rounded-4 bg-gradient"
          @click="handleFlip"
        >
          <div class="d-flex justify-content-center align-items-center p-3">
            <Transition name="text-fade" mode="out-in">
              <h3
                :key="displayText"
                :style="{ transform: `rotateY(${textAngle}deg)` }"
                class="text-body-secondary"
              >
                {{ displayText }}
              </h3>
            </Transition>
          </div>
        </motion.div>

        <div class="d-flex gap-2 m-2 mt-5">
          <button
            type="button"
            class="btn btn-secondary flex-fill"
            @click="lastWordFun()"
          >
            Назад
          </button>
          <button
            type="button"
            class="btn btn-primary flex-fill"
            @click="nextWordFun()"
          >
            Далее
          </button>
        </div>
      </div>
      <div class="w-100 p-3">
        <h4 class="mb-3">Настройки</h4>
        <div class="form-check form-switch d-flex flex-row gap-2 mx-5">
          <input
            class="form-check-input"
            type="checkbox"
            v-model="isTranslationFirst"
            @click="getWord()"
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

<style scoped>
.text-fade-enter-active,
.text-fade-leave-active {
  transition: opacity 0.1s ease;
}

.text-fade-enter-from {
  opacity: 0;
}

.text-fade-leave-to {
  opacity: 0;
}
</style>
