(() => {
  "use strict";
  const root = document.getElementById("fe-qc-choice");
  const fallback = document.getElementById("fe-qc-fallback");
  if (!root || !fallback) return;
  const questions = [["製品の不良が増えた理由を、人・設備・材料・方法に分けて考えたい。",0,"原因候補を体系的に整理するため、特性要因図を使います。"],["日ごとの測定値から工程の異常の兆候を調べたい。",1,"時系列と管理限界線を使って工程を監視する管理図が適切です。"],["部品の寸法がどの範囲に多く集まるかを知りたい。",2,"数値を区間に分けて度数を確認するヒストグラムが適切です。"],["不良の種類別の件数から優先的に対策する項目を選びたい。",3,"件数の降順と累積割合で重点項目を見つけるパレート図が適切です。"]];
  const options = ["特性要因図","管理図","ヒストグラム","パレート図"];
  const progress = root.querySelector("[data-progress]");
  const question = root.querySelector("[data-question]");
  const feedback = root.querySelector("[data-feedback]");
  const next = root.querySelector("[data-next]");
  const buttons = Array.from(root.querySelectorAll("[data-choice]"));
  let index = 0;
  let answered = false;
  function render() {
    answered = false;
    progress.textContent = (index + 1) + " / " + questions.length + " 問";
    question.textContent = questions[index][0];
    feedback.textContent = "";
    next.hidden = true;
    buttons.forEach(button => { button.disabled = false; });
  }
  buttons.forEach(button => button.addEventListener("click", () => {
    if (answered) return;
    answered = true;
    const chosen = Number(button.dataset.choice);
    const [, correct, explanation] = questions[index];
    feedback.textContent = (chosen === correct ? "正解！ " : "不正解。正解は " + options[correct] + "。 ") + explanation;
    buttons.forEach(item => { item.disabled = true; });
    next.textContent = index === questions.length - 1 ? "最初から挑戦" : "次の問題";
    next.hidden = false;
    next.focus();
  }));
  next.addEventListener("click", () => {
    if (!answered) return;
    index = (index + 1) % questions.length;
    render();
    buttons[0].focus();
  });
  render();
  fallback.hidden = true;
  root.hidden = false;
})();
