document.addEventListener("DOMContentLoaded", () => {
  const toast = document.getElementById("toast");
  let toastTimer;

  function showToast(message) {
    if (!toast) return;
    toast.textContent = message;
    toast.classList.add("visible");
    window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(() => toast.classList.remove("visible"), 3200);
  }

  const answerCards = Array.from(document.querySelectorAll(".answer-card"));
  const progressText = document.getElementById("score-progress");
  const progressFill = document.getElementById("progress-fill");
  const completeButton = document.getElementById("complete-button");
  const actionHint = document.getElementById("action-hint");
  const scores = new Map();

  function updateProgress() {
    const scored = scores.size;
    if (progressText) progressText.innerHTML = `${scored} <small>/ ${answerCards.length} scored</small>`;
    if (progressFill) progressFill.style.width = `${answerCards.length ? (scored / answerCards.length) * 100 : 0}%`;
    if (completeButton) completeButton.disabled = scored !== answerCards.length;
    if (actionHint) {
      actionHint.textContent = scored === answerCards.length
        ? "All answers scored. You can complete this evaluation."
        : `Score all ${answerCards.length} answers to complete this evaluation.`;
    }
  }

  answerCards.forEach((card, index) => {
    card.querySelectorAll(".rating-button").forEach((button) => {
      button.addEventListener("click", () => {
        const score = button.dataset.score;
        scores.set(index, score);
        card.querySelectorAll(".rating-button").forEach((option) => {
          const selected = option === button;
          option.classList.toggle("selected", selected);
          option.setAttribute("aria-pressed", String(selected));
        });
        const status = card.querySelector(".answer-status");
        status.textContent = `SCORED · ${score}/5`;
        status.classList.add("scored");
        updateProgress();
      });
    });
  });

  completeButton?.addEventListener("click", () => {
    showToast("Preview only — scores are not saved.");
  });

  document.getElementById("invalid-button")?.addEventListener("click", () => {
    showToast("Preview only — invalid-question decisions are not saved.");
  });

  document.getElementById("nickname-form")?.addEventListener("submit", (event) => {
    event.preventDefault();
    showToast("Preview only — nickname changes are not saved.");
  });
});
