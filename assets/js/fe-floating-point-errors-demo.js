(function () {
  "use strict";
  const root = document.getElementById("fe-floating-errors-demo");
  if (!root || root.dataset.initialized === "true") return;
  root.dataset.initialized = "true";

  const modes = {
    rounding: { title: "丸め誤差", label: "保持する有効数字", min: 1, max: 8, initial: 3 },
    loss: { title: "情報落ち", label: "保持する有効数字", min: 3, max: 8, initial: 4 },
    cancellation: { title: "桁落ち", label: "入力値の有効数字", min: 3, max: 8, initial: 6 },
    overflow: { title: "桁あふれ", label: "250に加える整数", min: 1, max: 10, initial: 6 }
  };
  let mode = "rounding";
  const buttons = Array.from(root.querySelectorAll("[data-fe-fpe-mode]"));
  const slider = root.querySelector("#fe-fpe-slider");
  const controlLabel = root.querySelector("#fe-fpe-control-label");
  const controlValue = root.querySelector("#fe-fpe-control-value");
  const input = root.querySelector("#fe-fpe-input");
  const result = root.querySelector("#fe-fpe-result");
  const note = root.querySelector("#fe-fpe-note");
  const reset = root.querySelector("#fe-fpe-reset");
  const difference = root.querySelector("#fe-fpe-difference");
  const differenceLabel = root.querySelector("#fe-fpe-difference-label");
  const resultLabel = root.querySelector("#fe-fpe-result-label");

  // 10進の有効数字で丸める教育用モデル。IEEE 754の2進演算を模倣するものではない。
  function roundSig(x, n) { return Number(x.toPrecision(n)); }
  function fmt(x) { return Number.isInteger(x) ? String(x) : String(Number(x.toPrecision(12))); }
  function render() {
    const n = Number(slider.value);
    controlValue.textContent = String(n) + (mode === "overflow" ? "" : "桁");
    resultLabel.textContent = mode === "overflow" ? "格納できるか" : "有限桁での結果";
    differenceLabel.textContent = mode === "overflow" ? "最大値255との差" : "絶対誤差";
    if (mode === "rounding") {
      const exact = 1 / 3;
      const stored = roundSig(exact, n);
      input.textContent = "1 ÷ 3 = 0.333333…";
      result.textContent = fmt(stored);
      difference.textContent = "約 " + Math.abs(exact - stored).toExponential(2);
      note.textContent = "桁数を増やすと丸め誤差が小さくなります。";
    } else if (mode === "loss") {
      const exact = 1234 + 0.01;
      const stored = roundSig(exact, n);
      input.textContent = "1234 + 0.01 = 1234.01";
      result.textContent = fmt(stored);
      difference.textContent = fmt(Math.abs(Math.round(stored * 100) - 123401) / 100);
      note.textContent = stored === 1234 ? "小さい 0.01 が結果に反映されません。" : stored === exact ? "0.01 まで保持できました。" : "下位桁の一部が丸められています。";
    } else if (mode === "cancellation") {
      const a = roundSig(1.2345678, n);
      const b = roundSig(1.2345666, n);
      // Decimal inputs have at most seven fractional places. Subtract scaled integers to avoid unrelated binary rounding noise.
      const computed = (Math.round(a * 10000000) - Math.round(b * 10000000)) / 10000000;
      const exact = 0.0000012;
      input.textContent = "1.2345678 − 1.2345666 = " + fmt(exact);
      result.textContent = fmt(a) + " − " + fmt(b) + " = " + fmt(computed);
      const error = Math.abs(Math.round(computed * 10000000) - 12) / 10000000;
      difference.textContent = fmt(error);
      note.textContent = error === 0 ? "この桁数では本来の差を保持できました。差が小さいだけで必ず誤差になるわけではありません。" : "入力を先に丸めたため、近い値の減算で誤差が目立ちます。";
    } else {
      const sum = 250 + n;
      input.textContent = "8ビット符号なし整数の範囲：0〜255 ／ 250 + " + n + " = " + sum;
      result.textContent = sum > 255 ? "範囲外（" + sum + "）" : String(sum);
      difference.textContent = sum > 255 ? (sum - 255) + " 超過" : (255 - sum) + " 余裕";
      note.textContent = sum > 255 ? "最大値255を超えました。ここでは折り返し値を仮定しません。" : "255以下なので表現できます。";
    }
  }
  function select(next) {
    mode = next;
    const cfg = modes[mode];
    buttons.forEach(b => { b.setAttribute("aria-pressed", String(b.dataset.feFpeMode === mode)); });
    slider.min = String(cfg.min);
    slider.max = String(cfg.max);
    slider.value = String(cfg.initial);
    controlLabel.textContent = cfg.label;
    render();
  }
  buttons.forEach(b => b.addEventListener("click", () => select(b.dataset.feFpeMode)));
  slider.addEventListener("input", render);
  reset.addEventListener("click", () => select(mode));
  select(mode);
  root.hidden = false;
})();
