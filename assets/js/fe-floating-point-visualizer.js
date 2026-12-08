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
      const digits = f.toString(r).split(".");
      const whole = digits[0];
      const fraction = digits[1] || "";
      const origin = 5 + whole.length - 1;
      const point = origin + exponent;
      const before = get("before");
      if (before) {
        const values = ("00000" + whole + fraction).padEnd(11, "0");
        function renderRow(track, position) {
          const cells = Array.from(values, (value, index) => {
            const cell = document.createElement("span");
            cell.textContent = value;
            if (index >= 5 && index < 5 + whole.length + fraction.length) cell.classList.add("fe-float-demo__significant");
            if (index === position) cell.classList.add("fe-float-demo__point");
            return cell;
          });
          track.replaceChildren(...cells);
        }
        renderRow(before, origin);
        renderRow(get("after"), point);
        const direction = exponent === 0 ? "移動なし" : (exponent > 0 ? "右" : "左") + "に" + Math.abs(exponent) + "桁";
        const afterValue = r === 10 ? (f * factor).toLocaleString("en-US", {useGrouping: false, maximumFractionDigits: 12}) : (f * factor).toString(2);
        get("shift-radix").textContent = r;
        get("before-value").textContent = f.toString(r);
        get("after-value").textContent = afterValue;
        get("after-exponent").textContent = exponent;
        get("direction").textContent = exponent < 0 ? "← " + direction : exponent > 0 ? direction + " →" : direction;
        const arrow = get("arrow");
        arrow.style.setProperty("--shift-left", ((Math.min(origin, point) + 1) / values.length * 100) + "%");
        arrow.style.setProperty("--shift-width", (Math.abs(exponent) / values.length * 100) + "%");
        const line = get("arrow-line");
        line.hidden = exponent === 0;
        line.classList.toggle("fe-float-demo__arrow-left", exponent < 0);
        get("shift-text").textContent = r + "進数の小数点：" + f.toString(r) + " → " + afterValue + "（" + direction + "）";
      }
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
