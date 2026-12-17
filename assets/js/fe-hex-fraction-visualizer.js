(() => {
  "use strict";
  const initial = [2, 11, 6, 12];
  const weights = [4096, 256, 16, 1];
  const weightText = ["16", "1", "1/16", "1/256"];
  const labels = ["整数第2位", "整数第1位", "小数第1位", "小数第2位"];
  const hex = "0123456789ABCDEF";
  function gcd(a, b) {
    while (b !== 0) {
      const remainder = a % b;
      a = b;
      b = remainder;
    }
    return a;
  }
  document.querySelectorAll("[data-fe-hex-fraction]").forEach((root) => {
    const digits = initial.slice();
    const find = (name) => root.querySelector("[data-hex-" + name + "]");
    const buttons = Array.from(root.querySelectorAll("button[data-hex-step]"));
    const digitOutputs = Array.from(root.querySelectorAll("[data-hex-digit]"));
    const termOutputs = Array.from(root.querySelectorAll("[data-hex-term]"));
    const reset = find("reset");
    const outputs = ["value", "common", "reduced", "decimal", "change"];
    if (!reset || buttons.length !== 8 || digitOutputs.length !== 4 ||
        termOutputs.length !== 4 || outputs.some((name) => !find(name))) return;
    function render(message) {
      const n = digits.reduce((sum, value, index) => sum + value * weights[index], 0);
      const divisor = gcd(n, 256);
      digitOutputs.forEach((output, i) => { output.textContent = hex[digits[i]]; });
      const terms = [String(digits[0] * 16), String(digits[1]), digits[2] + "/16", digits[3] + "/256"];
      termOutputs.forEach((output, i) => { output.textContent = terms[i]; });
      find("value").textContent = hex[digits[0]] + hex[digits[1]] + "." + hex[digits[2]] + hex[digits[3]];
      find("common").textContent = n + "/256";
      find("reduced").textContent = 256 / divisor === 1 ? String(n / divisor) : n / divisor + "/" + 256 / divisor;
      find("decimal").textContent = String(n / 256);
      find("change").textContent = message;
      buttons.forEach((button) => {
        const index = Number(button.dataset.hexIndex);
        const step = Number(button.dataset.hexStep);
        button.disabled = (step < 0 && digits[index] === 0) || (step > 0 && digits[index] === 15);
      });
    }
    buttons.forEach((button) => {
      button.addEventListener("click", () => {
        const i = Number(button.dataset.hexIndex);
        const step = Number(button.dataset.hexStep);
        const next = digits[i] + step;
        if (next < 0 || next > 15) return;
        digits[i] = next;
        render(labels[i] + "を1" + (step > 0 ? "増やした" : "減らした") +
          "ので、全体の値は " + weightText[i] + " " + (step > 0 ? "増えました。" : "減りました。"));
      });
    });
    reset.addEventListener("click", () => {
      initial.forEach((value, i) => { digits[i] = value; });
      render("初期値に戻しました。");
    });
    render("初期値。各桁の値を足した結果です。");
    buttons.forEach((button) => { button.hidden = false; });
    reset.hidden = false;
  });
})();
