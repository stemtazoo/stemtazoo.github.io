(() => {
  "use strict";
  document.querySelectorAll("[data-fe-proc-demo]").forEach((demo) => {
    const controls = demo.querySelector("[data-proc-controls]");
    const count = demo.querySelector("[data-proc-count]");
    const modes = Array.from(demo.querySelectorAll('input[name="fe-proc-mode"]'));
    const reset = demo.querySelector("[data-proc-reset]");
    const requests = demo.querySelector("[data-proc-requests]");
    const sql = demo.querySelector("[data-proc-sql]");
    const message = demo.querySelector("[data-proc-message]");
    const flow = demo.querySelector("[data-proc-flow]");
    if (!controls || !count || modes.length !== 2 || !reset || !requests || !sql || !message || !flow) return;
    function row(labels, internal = false) {
      const li = document.createElement("li");
      if (internal) li.setAttribute("data-internal", "");
      labels.forEach((label) => {
        const span = document.createElement("span");
        span.textContent = label;
        li.appendChild(span);
      });
      return li;
    }
    function render() {
      const n = Number(count.value);
      const mode = modes.find((input) => input.checked);
      if (!Number.isInteger(n) || n < 1 || n > 5 || !mode) return;
      const bundled = mode.value === "procedure";
      requests.textContent = (bundled ? 1 : n) + "回";
      sql.textContent = n + "件";
      message.textContent = bundled
        ? "要求は1回（個別SQLより" + (n - 1) + "回少ない）。DBMS内のSQL処理は" + n + "件のままです。"
        : "個別SQLでは" + n + "回の要求・応答が必要です。";
      flow.replaceChildren();
      if (bundled) {
        flow.appendChild(row(["CALL →", "保存済み手続きを開始"]));
        for (let i = 1; i <= n; i++) {
          flow.appendChild(row(["通信なし", "SQL " + i + " 実行"], true));
        }
        flow.appendChild(row(["← 結果", "処理完了"]));
      } else {
        for (let i = 1; i <= n; i++) {
          flow.appendChild(row(["SQL " + i + " →", "SQL " + i + " 実行", "← 結果"]));
        }
      }
    }
    modes.forEach((input) => input.addEventListener("change", render));
    count.addEventListener("change", render);
    reset.addEventListener("click", () => {
      modes.forEach((input) => { input.checked = input.value === "individual"; });
      count.value = "3";
      render();
    });
    render();
    controls.hidden = false;
  });
})();
