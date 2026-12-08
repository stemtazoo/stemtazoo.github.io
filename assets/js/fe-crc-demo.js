(() => {
  "use strict";
  const root = document.getElementById("fe-crc-demo");
  if (!root) return;
  const sent = "1101001";
  const divisor = [1, 0, 1, 1];
  function remainder(bits) {
    const a = Array.from(bits, Number);
    for (let i = 0; i <= a.length - divisor.length; i++) {
      if (a[i]) divisor.forEach((v, j) => { a[i + j] ^= v; });
    }
    return a.slice(-3).join("");
  }
  let received = sent;
  const byId = id => document.getElementById("fe-crc-" + id);
  const buttons = Array.from(sent, (_, i) => {
    const button = document.createElement("button");
    button.type = "button";
    button.addEventListener("click", () => {
      received = received.slice(0, i) + (received[i] === "1" ? "0" : "1") + received.slice(i + 1);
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
    const rem = remainder(received);
    byId("remainder").textContent = rem;
    byId("status").textContent = rem === "000" ? "誤りを検出しなかった" : "誤りを検出した！";
    byId("detail").textContent = rem !== "000" ? "余りが0ではありません。CRCだけでは誤り位置は特定できません。" :
      received === sent ? "送信時と同じビット列です。" : "送信時と異なるビット列ですが、余りが0です。誤りを見逃しました。";
    root.dataset.result = rem !== "000" ? "detected" : received === sent ? "unchanged" : "missed";
  }
  byId("reset").addEventListener("click", () => { received = sent; render(); });
  byId("missed").addEventListener("click", () => {
    received = Array.from(sent, (v, i) => String(Number(v) ^ Number("0001011"[i]))).join("");
    render();
  });
  render();
})();
