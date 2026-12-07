document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("[data-ec-auction-demo]").forEach((demo) => {
    const mode = demo.querySelector("select");
    const inputs = Array.from(demo.querySelectorAll('input[type="range"]'));
    const values = Array.from(demo.querySelectorAll("[data-ec-value]"));
    const roles = Array.from(demo.querySelectorAll("[data-ec-role]"));
    const condition = demo.querySelector("[data-ec-condition]");
    const result = demo.querySelector("[data-ec-result]");
    const offerBox = demo.querySelector("[data-ec-offer-box]");
    const bidBox = demo.querySelector("[data-ec-bid-box]");
    const offerRole = demo.querySelector("[data-ec-offer-role]");
    const bidRole = demo.querySelector("[data-ec-bid-role]");
    const bidText = demo.querySelector("[data-ec-bid-text]");
    const participants = Array.from(demo.querySelectorAll("[data-ec-participant]"));
    const markers = Array.from(demo.querySelectorAll("[data-ec-winner]"));
    function render() {
      const reverse = mode.value === "reverse";
      const prices = inputs.map(input => Number(input.value));
      const best = reverse ? Math.min(...prices) : Math.max(...prices);
      const role = reverse ? "売り手" : "買い手";
      const winners = prices.map((price, i) => price === best ? role + ["A", "B", "C"][i] : null).filter(Boolean);
      demo.dataset.ecMode = mode.value;
      offerBox.dataset.ecParty = reverse ? "buyer" : "seller";
      bidBox.dataset.ecParty = reverse ? "seller" : "buyer";
      offerRole.textContent = reverse ? "買い手" : "売り手";
      bidRole.textContent = role;
      condition.textContent = reverse ? "購入条件を提示する" : "商品を出品する";
      bidText.textContent = reverse ? "低い供給価格を競う" : "高い購入価格を競う";
      prices.forEach((price, i) => {
        roles[i].textContent = role;
        participants[i].classList.toggle("is-favorable", price === best);
        markers[i].hidden = price !== best;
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
