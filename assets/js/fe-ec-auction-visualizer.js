document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("[data-ec-auction-demo]").forEach((demo) => {
    const mode = demo.querySelector("select");
    const inputs = Array.from(demo.querySelectorAll('input[type="range"]'));
    const values = Array.from(demo.querySelectorAll("[data-ec-value]"));
    const roles = Array.from(demo.querySelectorAll("[data-ec-role]"));
    const condition = demo.querySelector("[data-ec-condition]");
    const result = demo.querySelector("[data-ec-result]");
    function render() {
      const reverse = mode.value === "reverse";
      const prices = inputs.map(input => Number(input.value));
      const best = reverse ? Math.min(...prices) : Math.max(...prices);
      const role = reverse ? "売り手" : "買い手";
      const winners = prices.map((price, i) => price === best ? role + ["A", "B", "C"][i] : null).filter(Boolean);
      condition.textContent = reverse ? "買い手が購入条件を提示します。" : "売り手が商品を出品します。";
      prices.forEach((price, i) => {
        roles[i].textContent = role;
        values[i].textContent = price.toLocaleString("ja-JP") + "円";
      });
      result.textContent = (reverse ? "最低値：" : "最高値：") + best.toLocaleString("ja-JP") + "円。"
        + winners.join("・") + "が有利です。" + (winners.length > 1 ? " 同額の場合は別の選定条件が必要です。" : "");
    }
    mode.addEventListener("change", render);
    inputs.forEach(input => input.addEventListener("input", render));
    demo.querySelector("[data-ec-reset]").addEventListener("click", () => {
      mode.value = "normal";
      inputs.forEach(input => { input.value = input.defaultValue; });
      render();
    });
    render();
    demo.hidden = false;
  });
});
