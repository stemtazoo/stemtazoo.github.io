(() => {
  "use strict";
  function init() {
    const root = document.querySelector("[data-usb-quiz]");
    const fallback = document.querySelector("[data-usb-fallback]");
    if (!root || !fallback) return;
    const questions = Array.from(fallback.querySelectorAll("details[data-usb-case]")).map(detail => {
      const p = detail.previousElementSibling;
      const summary = detail.querySelector("summary");
      const question = p && p.tagName === "P" ? p.textContent.replace(/^事例\d+：\s*/, "").trim() : "";
      const reason = Array.from(detail.childNodes).filter(node => node !== summary).map(node => node.textContent).join("").trim();
      return { question, reason, answer: detail.dataset.usbCase };
    });
    const progress = root.querySelector("[data-usb-progress]");
    const question = root.querySelector("[data-usb-question]");
    const feedback = root.querySelector("[data-usb-feedback]");
    const choices = Array.from(root.querySelectorAll("[data-usb-choice]"));
    const next = root.querySelector("[data-usb-next]");
    const reset = root.querySelector("[data-usb-reset]");
    if (questions.length !== 5 || questions.some(q => !q.question || !q.reason || !["control","bulk","interrupt","isochronous"].includes(q.answer)) || !progress || !question || !feedback || choices.length !== 4 || !next || !reset) return;
    const labels = {control: "コントロール転送", bulk: "バルク転送", interrupt: "インタラプト転送", isochronous: "アイソクロナス転送"};
    let index = 0, score = 0, answered = false;
    function render(focus) {
      answered = false;
      progress.textContent = "第" + (index + 1) + "問 / " + questions.length + "問";
      question.textContent = questions[index].question;
      feedback.textContent = "";
      choices.forEach(btn => {
        btn.disabled = false;
        btn.removeAttribute("data-result");
        btn.textContent = labels[btn.dataset.usbChoice];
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
      const correct = btn.dataset.usbChoice === current.answer;
      if (correct) score++;
      choices.forEach(choice => {
        choice.disabled = true;
        if (choice.dataset.usbChoice === current.answer) {
          choice.dataset.result = "correct";
          choice.textContent = labels[choice.dataset.usbChoice] + "（正解）";
        } else if (choice === btn) {
          choice.dataset.result = "incorrect";
          choice.textContent = labels[choice.dataset.usbChoice] + "（不正解）";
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
