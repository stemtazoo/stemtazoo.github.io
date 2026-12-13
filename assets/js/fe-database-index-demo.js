(() => {
  "use strict";
  const rows = [105, 102, 108, 101, 107, 103, 106, 104];
  document.querySelectorAll("[data-fe-dbidx]").forEach(root => {
    const q = s => root.querySelector(s);
    const target = q("[data-target]"), modes = Array.from(root.querySelectorAll("input[name=dbidx-mode]"));
    const next = q("[data-next]"), reset = q("[data-reset]"), list = q("[data-rows]");
    const status = q("[data-status]"), count = q("[data-count]"), index = q("[data-index]");
    let step = 0;
    function render() {
      const wanted = Number(target.value), pos = rows.indexOf(wanted);
      const indexed = modes.some(m => m.checked && m.value === "index");
      const path = indexed ? (pos < 0 ? [] : [pos]) : rows.slice(0, pos < 0 ? rows.length : pos + 1).map((_, i) => i);
      const done = step >= path.length && (step > 0 || (indexed && pos < 0));
      index.hidden = !indexed;
      index.textContent = indexed ? (pos < 0 ? "索引に該当番号がありません。" : "索引の参照先：" + (pos + 1) + "行目") : "";
      count.textContent = String(step);
      status.textContent = done ? (pos < 0 ? "該当なし。検索終了。" : "発見！ " + (pos + 1) + "行目です。") : step === 0 ? "検索前です。" : "一致しません。次の行を確認します。";
      next.disabled = done;
      list.replaceChildren();
      rows.forEach((value, i) => {
        const li = document.createElement("li");
        const seen = path.slice(0, step).includes(i);
        li.dataset.state = seen ? (value === wanted ? "found" : "seen") : "pending";
        li.textContent = (i + 1) + "行目：" + value + "／" + (seen ? (value === wanted ? "発見" : "不一致") : "未確認");
        list.appendChild(li);
      });
    }
    function restart() { step = 0; render(); }
    target.addEventListener("change", restart);
    modes.forEach(m => m.addEventListener("change", restart));
    reset.addEventListener("click", restart);
    next.addEventListener("click", () => { if (!next.disabled) { step++; render(); } });
    render();
    q("[data-controls]").hidden = false;
  });
})();
