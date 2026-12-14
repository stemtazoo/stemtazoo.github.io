(() => {
  "use strict";
  document.querySelectorAll("[data-raid-capacity]").forEach(root => {
    const get = selector => root.querySelector(selector);
    const button = action => get('[data-action="' + action + '"]');
    let count = 8;
    const mode = () => get('input[name="raid-capacity-mode"]:checked').value;
    const size = () => Number(get('input[name="raid-capacity-size"]:checked').value);
    const minimum = () => mode() === "5" ? 3 : 2;
    const step = () => mode() === "1" ? 2 : 1;
    function draw() {
      if (mode() === "1" && count % 2) count += 1;
      count = Math.max(minimum(), Math.min(12, count));
      const c = size(), m = mode();
      const data = m === "1" ? count / 2 : m === "5" ? count - 1 : count;
      get("[data-count]").textContent = count + "台";
      get("[data-constraint]").textContent = m === "1" ? "2台ずつ増減します（2〜12台）。" : minimum() + "〜12台で変更できます。";
      get("[data-result]").textContent = "総容量：" + count*c + "TB ／ 実効容量：" + data*c + "TB ／ 容量効率：" + Number((100*data/count).toFixed(1)) + "%";
      get("[data-calculation]").textContent = "実効容量：" + (m === "1" ? count + " × " + c + " ÷ 2" : m === "5" ? "(" + count + " − 1) × " + c : count + " × " + c) + " = " + data*c + "TB";
      const cards = Array.from({length:count}, (_, i) => {
        const card = document.createElement("li");
        const redundant = m === "1" ? i % 2 === 1 : i >= data;
        const label = m === "1" ? "組" + (Math.floor(i/2)+1) + "：" : "";
        card.textContent = label + (redundant ? (m === "1" ? "複製" : "パリティ相当") : "データ") + " " + c + "TB";
        card.classList.toggle("is-included", !redundant);
        return card;
      });
      get("[data-board]").replaceChildren(...cards);
      get("[data-note]").textContent = m === "5" ? "パリティは実際には全ディスクに分散されます。ここでは容量1台分として表示しています。" : m === "1" ? "各組のデータと複製は同じ内容です。" : "すべてデータ用です。冗長化容量はありません。";
      button("decrease").disabled = count - step() < minimum();
      button("increase").disabled = count + step() > 12;
    }
    root.addEventListener("change", draw);
    button("decrease").addEventListener("click", () => { count -= step(); draw(); });
    button("increase").addEventListener("click", () => { count += step(); draw(); });
    button("reset").addEventListener("click", () => {
      count = 8;
      get('input[name="raid-capacity-mode"][value="1"]').checked = true;
      get('input[name="raid-capacity-size"][value="1"]').checked = true;
      draw();
    });
    draw();
    root.hidden = false;
  });
})();
