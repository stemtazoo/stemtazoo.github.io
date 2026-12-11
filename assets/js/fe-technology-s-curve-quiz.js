(() => {
  "use strict";
  function init() {
    const root = document.querySelector("[data-tsc-quiz]");
    const fallback = document.querySelector("[data-tsc-fallback]");
    if (!root || !fallback) return;
    const choices = Array.from(root.querySelectorAll("[data-tsc-choice]"));
    const labels = Object.fromEntries(choices.map(b => [b.dataset.tscChoice, b.textContent.trim()]));
    const questions = Array.from(fallback.querySelectorAll("details[data-tsc-case]")).map(detail => {
      const p = detail.previousElementSibling;
      const summary = detail.querySelector("summary");
      return { question: p && p.tagName === "P" ? p.textContent.replace(/^事例\d+：\s*/, "").trim() : "",
        answer: detail.dataset.tscCase,
        reason: Array.from(detail.childNodes).filter(n => n !== summary).map(n => n.textContent).join("").trim() };
    });
    const progress = root.querySelector("[data-tsc-progress]");
    const question = root.querySelector("[data-tsc-question]");
    const feedback = root.querySelector("[data-tsc-feedback]");
    const next = root.querySelector("[data-tsc-next]");
    const reset = root.querySelector("[data-tsc-reset]");
    if (questions.length !== 4 || choices.length !== 4 || questions.some(q => !q.question || !q.reason || !Object.prototype.hasOwnProperty.call(labels,q.answer)) || !progress || !question || !feedback || !next || !reset) return;
    let index = 0, score = 0, answered = false;
    function render(focus) {
      answered = false;
      progress.textContent = "第" + (index + 1) + "問 / " + questions.length + "問";
      question.textContent = questions[index].question;
      feedback.textContent = "";
      choices.forEach(b => { b.disabled = false; b.removeAttribute("data-result"); b.textContent = labels[b.dataset.tscChoice]; });
      next.disabled = true;
      next.hidden = index === questions.length - 1;
      if (focus) question.focus();
    }
    choices.forEach(b => b.addEventListener("click", () => {
      if (answered) return;
      answered = true;
      const q = questions[index];
      const correct = b.dataset.tscChoice === q.answer;
      if (correct) score++;
      choices.forEach(c => {
        c.disabled = true;
        if (c.dataset.tscChoice === q.answer) { c.dataset.result = "correct"; c.textContent = labels[c.dataset.tscChoice] + "（正解）"; }
        else if (c === b) { c.dataset.result = "incorrect"; c.textContent = labels[c.dataset.tscChoice] + "（不正解）"; }
      });
      const last = index === questions.length - 1;
      feedback.textContent = (correct ? "正解！ " : "不正解。 ") + q.reason + (last ? " 学習結果：" + score + " / " + questions.length + "問正解。" : "");
      next.disabled = last;
      (last ? reset : next).focus();
    }));
    next.addEventListener("click", () => { if (answered && index < questions.length - 1) { index++; render(true); } });
    reset.addEventListener("click", () => { index = 0; score = 0; render(true); });
    render(false);
    root.hidden = false;
    fallback.hidden = true;
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
