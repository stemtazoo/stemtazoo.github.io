(() => {
  "use strict";
  function init() {
    const root = document.querySelector("[data-strain-quiz]");
    const fallback = document.querySelector("[data-strain-fallback]");
    if (!root || !fallback) return;
    const questions = Array.from(fallback.querySelectorAll("details[data-strain-case]")).map(detail => {
      const p = detail.previousElementSibling;
      const summary = detail.querySelector("summary");
      const question = p && p.tagName === "P" ? p.textContent.replace(/^事例\d+：\s*/, "").trim() : "";
      const reason = Array.from(detail.childNodes).filter(node => node !== summary).map(node => node.textContent).join("").trim();
      return { question, reason, answer: detail.dataset.strainCase };
    });
    const progress = root.querySelector("[data-strain-progress]");
    const question = root.querySelector("[data-strain-question]");
    const feedback = root.querySelector("[data-strain-feedback]");
    const choices = Array.from(root.querySelectorAll("[data-strain-choice]"));
    const next = root.querySelector("[data-strain-next]");
    const reset = root.querySelector("[data-strain-reset]");
    if (questions.length !== 4 || questions.some(q => !q.question || !q.reason || !["thermistor","gyro","strain","hall"].includes(q.answer)) || !progress || !question || !feedback || choices.length !== 4 || !next || !reset) return;
    const labels = {"thermistor":"サーミスタ","gyro":"ジャイロセンサー","strain":"ひずみゲージ","hall":"ホール素子"};
    let index = 0, score = 0, answered = false;
    function render(focus) {
      answered = false;
      progress.textContent = "第" + (index + 1) + "問 / " + questions.length + "問";
      question.textContent = questions[index].question;
      feedback.textContent = "";
      choices.forEach(btn => {
        btn.disabled = false;
        btn.removeAttribute("data-result");
        btn.textContent = labels[btn.dataset.strainChoice];
      });
      next.textContent = "次の問題";
      next.disabled = true;
      next.hidden = index === questions.length - 1;
      if (focus) question.focus();
    }
    choices.forEach(btn => btn.addEventListener("click", () => {
      if (answered) return;
      answered = true;
      const current = questions[index];
      const correct = btn.dataset.strainChoice === current.answer;
      if (correct) score++;
      choices.forEach(choice => {
        choice.disabled = true;
        if (choice.dataset.strainChoice === current.answer) {
          choice.dataset.result = "correct";
          choice.textContent = labels[choice.dataset.strainChoice] + "（正解）";
        } else if (choice === btn) {
          choice.dataset.result = "incorrect";
          choice.textContent = labels[choice.dataset.strainChoice] + "（不正解）";
        }
      });
      const last = index === questions.length - 1;
      feedback.textContent = (correct ? "正解！ " : "不正解。 ") + current.reason + (last ? " 学習結果：" + score + " / " + questions.length + "問正解。" : "");
      next.disabled = last;
      if (last) reset.focus(); else next.focus();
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
