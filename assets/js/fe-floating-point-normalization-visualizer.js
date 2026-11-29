document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("[data-fe-floatnorm-demo]").forEach((demo) => {
    const get = (name) => demo.querySelector("[data-floatnorm-" + name + "]");
    const next = get("next");
    let step = 0;
    const bits = "00101";
    const last = bits.indexOf("1");
    function render() {
      const fraction = bits.slice(step);
      const exponent = 5 - step;
      const mantissa = parseInt(fraction, 2) / Math.pow(2, fraction.length);
      const factor = Math.pow(2, exponent);
      const value = mantissa * factor;
      get("mantissa").textContent = "0." + fraction;
      get("exponent").textContent = exponent;
      get("step").textContent = step + " / " + last;
      get("value").textContent = value;
      get("calculation").textContent = mantissa + " × " + factor + " = " + value;
      get("status").textContent = step === 0
        ? "小数点の直後に0が2けたあります。値は5です。"
        : step === last
          ? "正規化完了：小数点の直後が1になりました。仮数は2倍、倍率は半分になり、値は変わりません。"
          : "小数点を右へ1けた移動しました。仮数は2倍、倍率は半分になり、値は変わりません。";
      next.disabled = step === last;
    }
    next.addEventListener("click", () => { if (step < last) { step += 1; render(); } });
    get("reset").addEventListener("click", () => { step = 0; render(); });
    render();
    get("controls").hidden = false;
  });
});
