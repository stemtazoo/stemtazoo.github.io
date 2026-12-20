/* Subtraction-based Euclidean algorithm: one update per step. */
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("[data-fe-euclidean-demo]").forEach((demo) => {
    const get = (name) => demo.querySelector("[data-euclid-" + name + "]");
    const a = get("a"), b = get("b"), m = get("m"), n = get("n");
    const mBar = get("m-bar"), nBar = get("n-bar");
    const count = get("count"), status = get("status");
    const next = get("next"), back = get("back"), reset = get("reset"), defaults = get("default");
    if (![a,b,m,n,mBar,nBar,count,status,next,back,reset,defaults].every(Boolean)) return;

    let states = [], index = 0, scale = 1;
    const valid = (input) => /^[0-9]+$/.test(input.value) && input.validity.valid &&
      Number.isInteger(input.valueAsNumber) && input.valueAsNumber >= 1 && input.valueAsNumber <= 100;

    function render() {
      const state = states[index];
      next.disabled = !state || state.m === state.n;
      back.disabled = !state || index === 0;
      reset.disabled = !state || index === 0;
      m.parentElement.parentElement.classList.toggle("is-updated", !!state && state.changed === "m");
      n.parentElement.parentElement.classList.toggle("is-updated", !!state && state.changed === "n");
      m.textContent = state ? state.m : "—";
      n.textContent = state ? state.n : "—";
      mBar.max = nBar.max = scale;
      mBar.value = state ? state.m : 0;
      nBar.value = state ? state.n : 0;
      count.textContent = state ? "更新回数：" + index + "回" : "更新回数：—";
      if (!state) {
        status.textContent = "a と b に1〜100の正の整数を入力してください。";
        return;
      }
      const operation = index ? state.operation + "。" : "初期状態。";
      if (state.m === state.n) {
        status.textContent = operation + "m = n なので終了。最大公約数は " + state.m + " です。";
      } else {
        status.textContent = operation + "次はどちらの値を更新するか予想しましょう。";
      }
    }
    function start() {
      index = 0;
      states = [];
      const av = valid(a), bv = valid(b);
      a.setAttribute("aria-invalid", String(!av));
      b.setAttribute("aria-invalid", String(!bv));
      if (av && bv) {
        let x = a.valueAsNumber, y = b.valueAsNumber;
        scale = Math.max(x,y);
        states.push({m:x,n:y});
        while (x !== y) {
          if (x > y) {
            const operation = "m ← " + x + " − " + y + " = " + (x-y);
            x -= y;
            states.push({m:x,n:y,changed:"m",operation});
          } else {
            const operation = "n ← " + y + " − " + x + " = " + (y-x);
            y -= x;
            states.push({m:x,n:y,changed:"n",operation});
          }
        }
      }
      render();
    }
    a.addEventListener("input", start);
    b.addEventListener("input", start);
    next.addEventListener("click", () => { if (index + 1 < states.length) { index++; render(); } });
    back.addEventListener("click", () => { if (index > 0) { index--; render(); } });
    reset.addEventListener("click", () => { index = 0; render(); });
    defaults.addEventListener("click", () => { a.value = "8"; b.value = "12"; start(); });
    start();
    demo.hidden = false;
  });
});
