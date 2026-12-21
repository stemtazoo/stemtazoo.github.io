document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("[data-triplet-loss-demo]").forEach((demo) => {
    const keys = ["positive", "negative", "margin"];
    const defaults = { positive: 20, negative: 30, margin: 20 };
    const input = Object.fromEntries(keys.map((key) => [key, demo.querySelector(`[data-input="${key}"]`)]));
    const format = (tenths) => (tenths / 10).toFixed(1);
    const setText = (selector, value) => { demo.querySelector(selector).textContent = value; };

    function update() {
      // Use integer tenths to avoid floating-point errors at margin equality.
      const p = Number(input.positive.value);
      const n = Number(input.negative.value);
      const m = Number(input.margin.value);
      const target = p + m;
      const loss = Math.max(0, target - n);
      const state = n >= target
        ? "Easy：必要な差を満たしている。"
        : n <= p
          ? "Hard：負例が正例と同じ距離か、それより近い。"
          : "Semi-hard：順序は正しいが、マージン不足。";

      const values = { positive: p, negative: n, margin: m, target };
      keys.forEach((key) => {
        setText(`[data-value="${key}"]`, format(values[key]));
        input[key].setAttribute("aria-valuetext", format(values[key]));
      });
      ["positive", "negative", "target"].forEach((key) => {
        setText(`[data-chart-value="${key}"]`, format(values[key]));
        demo.querySelector(`[data-bar="${key}"]`).style.width = `${values[key] / 80 * 100}%`;
      });
      setText("[data-target]", format(target));
      setText("[data-loss]", format(loss));
      setText("[data-calculation]", `max(0, ${format(p)} − ${format(n)} + ${format(m)}) = ${format(loss)}`);
      setText("[data-status]", state);
    }

    keys.forEach((key) => input[key].addEventListener("input", update));
    demo.querySelector("[data-reset]").addEventListener("click", () => {
      keys.forEach((key) => { input[key].value = defaults[key]; });
      update();
    });
    update();
    demo.hidden = false;
  });
});
