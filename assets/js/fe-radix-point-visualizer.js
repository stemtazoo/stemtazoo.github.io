(() => {
  "use strict";
  document.querySelectorAll("[data-fe-radix-point]").forEach((root) => {
    const find = (name) => root.querySelector("[data-point-" + name + "]");
    const buttons = Array.from(root.querySelectorAll("button[data-shift]"));
    const digits = "10100";
    function render(shift) {
      const position = 1 + shift;
      const binary = digits.slice(0, position) + "." + digits.slice(position);
      const factor = 2 ** shift;
      const decimal = 1.25 * factor;
      const x = 68 + 52 * shift;
      buttons.forEach((button) => button.setAttribute("aria-pressed", String(Number(button.dataset.shift) === shift)));
      find("marker").setAttribute("transform", "translate(" + x + " 0)");
      find("arrow").setAttribute("d", shift ? "M68 110 H" + x + " M" + (x - 7) + " 105 L" + x + " 110 L" + (x - 7) + " 115" : "");
      const direction = shift ? "右へ" + shift + "ビット移動" : "移動なし";
      find("direction").textContent = direction;
      find("binary").textContent = binary;
      find("decimal").textContent = String(decimal);
      find("calc").textContent = "1.25 × " + factor + " = " + decimal;
      find("reason").textContent = shift ? "小数点を右へ" + shift + "ビット動かすと、元の値の" + factor + "倍になります。" : "1倍では小数点は移動しません。";
      find("desc").textContent = binary + "、" + direction + "。数字の並びは固定です。";
    }
    buttons.forEach((button) => button.addEventListener("click", () => render(Number(button.dataset.shift))));
    render(0);
    find("controls").hidden = false;
  });
})();
