document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("[data-fe-float-demo]").forEach((demo) => {
    const get = (name) => demo.querySelector("[data-float-" + name + "]");
    const input = get("input");
    const radix = get("radix");
    let exponent = 2;
    const min = -5, max = 5;
    const format = (n) => n.toLocaleString("en-US", {maximumFractionDigits: 12});
    function render(reason) {
      const f = Number(input.value);
      const r = Number(radix.value);
      const factor = Math.pow(r, exponent);
      get("mantissa").textContent = f.toString(r);
      get("base").textContent = r;
      get("guide-factor").textContent = r;
      get("exponent").textContent = exponent;
      get("notation").textContent = r === 2
        ? "仮数は2進数で表示しています（10進数では " + f + "）。"
        : "仮数は10進数で表示しています。";
      get("factor").textContent = format(factor);
      get("result").textContent = format(f * factor);
      get("status").textContent = reason + " " + format(f) + "（10進数）× " + format(factor) + " = " + format(f * factor) + "。";
    }
    function step(delta) {
      const next = exponent + delta;
      if (next < min || next > max) {
        render("指数は " + min + " ～ " + max + " の範囲です。反対方向を試してください。");
        return;
      }
      exponent = next;
      render(delta > 0 ? "指数を1増やしたので、結果は" + radix.value + "倍になりました。" : "指数を1減らしたので、結果は" + radix.value + "分の1になりました。");
    }
    input.addEventListener("change", () => render("仮数の値を変更しました。倍率は変わりません。"));
    radix.addEventListener("change", () => render("基数を変更しました。仮数の値と指数は同じです。"));
    get("up").addEventListener("click", () => step(1));
    get("down").addEventListener("click", () => step(-1));
    get("reset").addEventListener("click", () => {
      input.value = "1.25"; radix.value = "10"; exponent = 2;
      render("最初の状態に戻しました。");
    });
    render("まず指数＋1を押してみましょう。");
    get("controls").hidden = false;
  });
});
