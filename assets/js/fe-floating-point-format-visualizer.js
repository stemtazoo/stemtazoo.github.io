document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("[data-fe-fmt-demo]").forEach((demo) => {
    const get = (name) => demo.querySelector("[data-fmt-" + name + "]");
    const buttons = Array.from(demo.querySelectorAll("[data-fmt-bit]"));
    let state = {s:0,e:14,m:1536};
    function render(message) {
      const {s,e,m} = state;
      const exponent = e >= 8 ? e - 16 : e;
      const fraction = m / 2048;
      const value = (s ? -1 : 1) * fraction * 2 ** exponent;
      const set = (name,val) => { get(name).textContent = String(val); };
      buttons.forEach(button => {
        const bit = (state[button.dataset.fmtBit] >> Number(button.dataset.weight)) & 1;
        button.textContent = String(bit);
        button.setAttribute("aria-pressed", String(bit === 1));
      });
      set("sign", s ? "負（符号1）" : "正（符号0）");
      set("exponent", exponent > 0 ? "+" + exponent : exponent);
      set("fraction-bits","0." + m.toString(2).padStart(11,"0"));
      set("fraction",fraction);
      set("normalized",m >= 1024 ? "正規化条件を満たしています。" : "正規化条件を満たしていません。以下は式をそのまま計算した参考値です。");
      set("calc-sign",s ? "−1" : "1");
      set("calc-fraction",fraction);
      set("calc-exponent",exponent);
      set("value",value === 0 ? "0" : value);
      set("hex",((s<<15)|(e<<11)|m).toString(16).toUpperCase().padStart(4,"0"));
      set("feedback",message);
    }
    buttons.forEach(button => button.addEventListener("click", () => {
      const field = button.dataset.fmtBit;
      state[field] ^= 1 << Number(button.dataset.weight);
      render(field === "s" ? "符号部を変更しました。0以外の値では正負が反転します。" : field === "e" ? "指数部を変更しました。2の補数で読み、倍率を求めます。" : "仮数部を変更しました。小数点以下の値が変わります。");
    }));
    get("max").addEventListener("click", () => {
      state = {s:0,e:7,m:2047};
      render("正の最大値：指数は0111（＋7）、仮数はすべて1です。");
    });
    get("reset").addEventListener("click", () => {
      state = {s:0,e:14,m:1536};
      render("最初の状態に戻しました。符号部の0を押してみましょう。");
    });
    render("符号部の0を押してみましょう。");
    demo.hidden = false;
  });
});
