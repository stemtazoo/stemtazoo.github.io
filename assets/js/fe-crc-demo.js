(() => {
  "use strict";
  const root = document.getElementById("fe-crc-demo");
  if (!root) return;
  const sent = "1101001";
  const divisor = [1, 0, 1, 1];
  function division(bits) {
    const a = Array.from(bits, Number);
    const steps = [];
    for (let i = 0; i <= a.length - divisor.length; i++) {
      const before = a.join("");
      const active = a[i] === 1;
      if (active) divisor.forEach((v, j) => { a[i + j] ^= v; });
      steps.push({ i, before, active, after: a.join("") });
    }
    return { steps, remainder: a.slice(-3).join("") };
  }
  let received = sent;
  let step = 0;
  const byId = id => document.getElementById("fe-crc-" + id);
  const buttons = Array.from(sent, (_, i) => {
    const button = document.createElement("button");
    button.type = "button";
    button.addEventListener("click", () => {
      received = received.slice(0, i) + (received[i] === "1" ? "0" : "1") + received.slice(i + 1);
      step = 0;
      render();
    });
    byId("received").appendChild(button);
    return button;
  });
  function render() {
    buttons.forEach((button, i) => {
      const changed = received[i] !== sent[i];
      button.textContent = received[i] + (changed ? "反" : "");
      button.classList.toggle("is-changed", changed);
      button.setAttribute("aria-pressed", String(changed));
      button.setAttribute("aria-label", (i + 1) + "番目のビット：" + received[i] + (changed ? "、反転済み" : "") + "。押すと反転");
    });
    const rem = division(received).remainder;
    byId("remainder").textContent = rem;
    byId("status").textContent = rem === "000" ? "誤りを検出しなかった" : "誤りを検出した！";
    byId("detail").textContent = rem !== "000" ? "余りが0ではありません。CRCだけでは誤り位置は特定できません。" :
      received === sent ? "送信時と同じビット列です。" : "送信時と異なるビット列ですが、余りが0です。誤りを見逃しました。";
    root.dataset.result = rem !== "000" ? "detected" : received === sent ? "unchanged" : "missed";
    renderTrace();
  }
  function renderTrace() {
    const { steps, remainder } = division(received);
    const current = steps[step];
    const grid = byId("trace-grid");
    grid.replaceChildren();
    function row(label, bits, type) {
      const heading = document.createElement("span");
      heading.className = "fe-crc-demo__trace-label";
      heading.textContent = label;
      grid.appendChild(heading);
      Array.from(bits).forEach((bit, i) => {
        const cell = document.createElement("span");
        cell.textContent = bit === " " ? "·" : bit;
        cell.className = "fe-crc-demo__trace-bit";
        if (i >= current.i && i < current.i + 4) cell.classList.add("is-window");
        if (type === "xor") cell.classList.add("is-xor");
        if (type === "after" && step === steps.length - 1 && i >= 4) cell.classList.add("is-remainder");
        grid.appendChild(cell);
      });
    }
    byId("step").textContent = "ステップ " + (step + 1) + " / " + steps.length + "（左から" + (step + 1) + "番目）";
    row("計算前", current.before, "before");
    row("XOR", " ".repeat(current.i) + (current.active ? "1011" : "0000") + " ".repeat(3-current.i), "xor");
    row("計算後", current.after, "after");
    let explanation = current.active ? "対象の先頭が1なので、1011とXORします。" : "対象の先頭が0なので、0000とXORし、値を変えずに進みます。";
    if (step === steps.length - 1) {
      explanation += " 最後の3ビットは" + remainder + "です。";
      explanation += remainder !== "000" ? " 余りが0ではないので誤りを検出します。" : received === sent ? " 正常なデータは割り切れました。" : " 反転があっても割り切れてしまいました。CRCは余りだけで判定するため、正常なデータと区別できません。";
    }
    byId("explanation").textContent = explanation;
    byId("back").disabled = step === 0;
    byId("next").disabled = step === steps.length - 1;
    byId("restart").disabled = step === 0;
  }
  byId("back").addEventListener("click", () => { if (step > 0) { step--; renderTrace(); } });
  byId("next").addEventListener("click", () => { if (step < 3) { step++; renderTrace(); } });
  byId("restart").addEventListener("click", () => { step = 0; renderTrace(); });
  byId("single").addEventListener("click", () => { received = "1101000"; step = 0; render(); });
  byId("reset").addEventListener("click", () => { received = sent; step = 0; render(); });
  byId("missed").addEventListener("click", () => {
    received = Array.from(sent, (v, i) => String(Number(v) ^ Number("0001011"[i]))).join("");
    step = 0;
    render();
  });
  render();
  byId("trace").hidden = false;
})();
