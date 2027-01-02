document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("[data-fe-check-digit-demo]").forEach((demo) => {
    const WEIGHTS = [1, 3, 1, 3];
    const ORIGINAL_CHECK = 9;
    const CASES = {
      original: { digits: [1, 6, 1, 7], label: "元の番号" },
      error: { digits: [1, 6, 1, 8], label: "1桁を間違える" },
      transposed: { digits: [6, 1, 1, 7], label: "隣の数字を入れ替える" },
    };
    let current = "original";
    const buttons = Array.from(demo.querySelectorAll("[data-cd-case]"));
    const resetButton = demo.querySelector("[data-cd-reset]");
    const cells = Array.from(demo.querySelectorAll("[data-cd-cell]"));
    const summary = demo.querySelector("[data-cd-summary]");
    const result = demo.querySelector("[data-cd-result]");

    function calculate(digits) {
      const products = digits.map((digit, i) => digit * WEIGHTS[i]);
      const sum = products.reduce((total, value) => total + value, 0);
      const remainder = sum % 10;
      const check = (10 - remainder) % 10;
      return { products, sum, remainder, check };
    }

    function render() {
      const digits = CASES[current].digits;
      const calc = calculate(digits);
      buttons.forEach((button) => {
        button.setAttribute("aria-pressed", String(button.dataset.cdCase === current));
      });
      cells.forEach((cell, i) => {
        cell.querySelector("[data-cd-digit]").textContent = String(digits[i]);
        cell.querySelector("[data-cd-weight]").textContent = `重み ×${WEIGHTS[i]}`;
        cell.querySelector("[data-cd-product]").textContent = `積 ${calc.products[i]}`;
      });
      summary.textContent =
        `データ ${digits.join("")}：積の合計（重み付き合計）${calc.sum}、` +
        `${calc.sum} mod 10 = ${calc.remainder}、再計算したチェックディジットは ` +
        `(10 − ${calc.remainder}) mod 10 = ${calc.check} です。` +
        `元のチェックディジットは ${ORIGINAL_CHECK} のまま変えません。`;
      let className;
      let message;
      if (calc.check !== ORIGINAL_CHECK) {
        className = "fe-cd-demo__result fe-cd-demo__result--mismatch";
        message =
          `不一致：誤りを検出しました。再計算した ${calc.check} が、元の ${ORIGINAL_CHECK} と合いません。` +
          "ただし、どの桁が間違っているかまでは分かりません。";
      } else if (current === "transposed") {
        className = "fe-cd-demo__result fe-cd-demo__result--undetected";
        message =
          `一致：検査を通過しましたが、誤りを検出できませんでした。` +
          `先頭の「16」を「61」へ入れ替えても、再計算した ${calc.check} が元の ${ORIGINAL_CHECK} と一致します。` +
          "一致したからといって、誤りが全くないとは限りません。";
      } else {
        className = "fe-cd-demo__result fe-cd-demo__result--match";
        message =
          `一致：検査を通過しました。再計算した ${calc.check} が、元の ${ORIGINAL_CHECK} と一致します。`;
      }
      result.className = className;
      result.textContent = message;
    }

    buttons.forEach((button) => {
      button.disabled = false;
      button.addEventListener("click", () => {
        current = button.dataset.cdCase;
        render();
      });
    });
    if (resetButton) {
      resetButton.disabled = false;
      resetButton.addEventListener("click", () => {
        current = "original";
        render();
      });
    }
    render();
  });
});
