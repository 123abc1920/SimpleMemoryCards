import "bootstrap/dist/js/bootstrap.bundle.min.js";
import "bootstrap-icons/font/bootstrap-icons.css";
import "./assets/custom.scss";

import { createApp } from "vue";
import App from "./App.vue";
import Particles from "@tsparticles/vue3";
import { loadFull } from "tsparticles";

import confetti from "canvas-confetti";

const app = createApp(App);

app.use(Particles, {
  init: async (engine) => {
    await loadFull(engine);
  },
});

window.addEventListener("click", (event) => {
  confetti({
    particleCount: 10,
    spread: 360,
    ticks: 50,
    gravity: 0.5,
    decay: 0.9,
    startVelocity: 10,
    scalar: 0.5,
    shapes: ["star"],
    colors: ["7ed9df", "e43b81", "5ac769", "e93f58", "f8f9fa"],
    origin: {
      x: event.clientX / window.innerWidth,
      y: event.clientY / window.innerHeight,
    },
  });
});

app.mount("#app");
