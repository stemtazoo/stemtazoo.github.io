(() => {
  "use strict";
  const root = document.getElementById("ds-slice-dice-demo");
  if (!root) return;
  const table = root.querySelector("table");
  const body = table.tBodies[0];
  const headers = table.tHead.rows[0].cells;
  const caption = table.caption;
  const result = root.querySelector("[data-result]");
  const note = root.querySelector("[data-note]");
  const buttons = [...root.querySelectorAll("button[data-mode]")];
  // Read the static table once; the fallback and demo share one dataset.
  const records = [...body.rows].flatMap(row => {
    const [year, region, a, b] = [...row.cells].map(cell => cell.textContent.trim());
    return [{year, region, product:"A", amount:Number(a)}, {year, region, product:"B", amount:Number(b)}];
  });
  const years = [...new Set(records.map(r => r.year))];
  const regions = [...new Set(records.map(r => r.region))];
  const products = [...new Set(records.map(r => r.product))];
  const modes = {
    all: {name:"全体", reason:"条件なし。すべての測定値を表示。"},
    slice: {name:"スライス", reason:"地域を東京に固定。1つの次元で切り出します。"},
    dice: {name:"ダイス", reason:"東京と2024年を指定。2つの次元で切り出します。"},
    pivot: {name:"ピボット", reason:"商品を行、地域を列に変更。全体の測定値は同じです。"}
  };
  if (records.length !== 8 || regions.length !== 2 || products.length !== 2 ||
      records.some(r => !Number.isFinite(r.amount))) return;
  function render(mode) {
    const selected = records.filter(r =>
      mode === "slice" ? r.region === "東京" :
      mode === "dice" ? r.region === "東京" && r.year === "2024" : true);
    const pivot = mode === "pivot";
    const rowKey = pivot ? "product" : "region";
    const colKey = pivot ? "region" : "product";
    const rowValues = pivot ? products : regions;
    const colValues = pivot ? regions : products;
    headers[1].textContent = pivot ? "商品" : "地域";
    colValues.forEach((value, index) => {
      headers[index + 2].textContent = pivot ? value : "商品" + value;
    });
    body.replaceChildren();
    for (const year of years) {
      for (const rowValue of rowValues) {
        const cells = colValues.map(colValue => selected.find(r =>
          r.year === year && r[rowKey] === rowValue && r[colKey] === colValue));
        if (!cells.some(Boolean)) continue;
        const row = body.insertRow();
        [year, rowValue, ...cells.map(r => r ? String(r.amount) : "—")].forEach(text => {
          row.insertCell().textContent = text;
        });
      }
    }
    caption.textContent = "売上データ（万円）：" + (pivot ? "商品 × 地域" : "地域 × 商品");
    const total = selected.reduce((sum, r) => sum + r.amount, 0);
    result.textContent = modes[mode].name + "：対象セル数 " + selected.length + " / " + records.length +
      "、売上合計 " + total + "万円。";
    note.textContent = modes[mode].reason;
    buttons.forEach(button => button.setAttribute("aria-pressed", String(button.dataset.mode === mode)));
  }
  buttons.forEach(button => {
    button.disabled = false;
    button.addEventListener("click", () => render(button.dataset.mode));
  });
  render("all");
})();
