(() => {
  "use strict";
  function init() {
    const root = document.getElementById("cc-quiz-ui");
    const fallback = document.getElementById("cc-quiz-fallback");
    if (!root || !fallback) return;
    const questions = Array.from(fallback.querySelectorAll("details")).map(detail => {
      const list = detail.previousElementSibling;
      const question = list && list.previousElementSibling;
      const summary = detail.querySelector("summary");
      const reason = Array.from(detail.childNodes).filter(node => node !== summary).map(node => node.textContent).join("").trim();
      const match = reason.match(/正解[：:]([アイ])/);
      return { question: question && question.textContent, choices: list && list.tagName === "UL" ? Array.from(list.querySelectorAll("li"), li => li.textContent) : [], reason, answer: match && (match[1] === "ア" ? 0 : 1) };
    });
    if (questions.length !== 2 || questions.some(q => !q.question || q.choices.length !== 2 || q.answer === null)) return;
    const progress = root.querySelector("#cc-quiz-progress");
    const question = root.querySelector("#cc-quiz-question");
    const choices = root.querySelector(".cc-quiz-buttons");
    const feedback = root.querySelector("#cc-quiz-feedback");
    const next = root.querySelector("#cc-quiz-next");
    const reset = root.querySelector("#cc-quiz-reset");
    if (!progress || !question || !choices || !feedback || !next || !reset) return;
    let index = 0, score = 0, answered = false;
    function render(focus) {
      answered = false;
      const q = questions[index];
      progress.textContent = "第" + (index + 1) + "問 / " + questions.length + "問";
      question.textContent = q.question;
      feedback.textContent = "";
      choices.replaceChildren();
      next.disabled = true;
      next.hidden = index === questions.length - 1;
      q.choices.forEach((label, i) => {
        const button = document.createElement("button");
        button.type = "button";
        button.textContent = label;
        button.addEventListener("click", () => {
          if (answered) return;
          answered = true;
          const correct = i === q.answer;
          if (correct) score++;
          Array.from(choices.children).forEach((btn, j) => {
            btn.disabled = true;
            if (j === q.answer) { btn.dataset.result = "correct"; btn.textContent += "（正解）"; }
            else if (j === i) { btn.dataset.result = "incorrect"; btn.textContent += "（不正解）"; }
          });
          const last = index === questions.length - 1;
          feedback.textContent = (correct ? "正解！ " : "不正解。 ") + q.reason + (last ? " 学習結果：" + score + " / " + questions.length + "問正解。" : "");
          next.disabled = last;
          (last ? reset : next).focus();
        });
        choices.appendChild(button);
      });
      if (focus) question.focus();
    }
    next.addEventListener("click", () => { if (answered && index < questions.length - 1) { index++; render(true); } });
    reset.addEventListener("click", () => { index = 0; score = 0; render(true); });
    render(false);
    root.hidden = false;
    fallback.hidden = true;
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
