/* Representative character encodings; legacy encodings are fixed examples. */
document.addEventListener("DOMContentLoaded", () => {
  const examples = new Map([
    ["A", ["41", "41", "41", "41", "英字Aは4方式で同じバイト列になります。"]],
    ["あ", [null, "82 A0", "A4 A2", "E3 81 82", "ASCIIでは表せません。日本語を扱える方式でもバイト列や長さが違います。"]],
    ["漢", [null, "8A BF", "B4 C1", "E6 BC A2", "漢字も方式によってバイト列が異なります。"]],
    ["😀", [null, null, null, "F0 9F 98 80", "この絵文字はUTF-8では4バイトです。従来の3方式では表せません。"]]
  ]);
  const encodings = ["ASCII", "Shift_JIS", "EUC-JP", "UTF-8"];
  document.querySelectorAll("[data-fe-encoding-demo]").forEach(demo => {
    const select = demo.querySelector("select");
    const point = demo.querySelector("[data-fe-encoding-point]");
    const rows = demo.querySelector("[data-fe-encoding-rows]");
    const note = demo.querySelector("[data-fe-encoding-note]");
    if (!select || !point || !rows || !note) return;
    function render() {
      const char = select.value;
      const example = examples.get(char);
      if (!example) return;
      point.textContent = "U+" + char.codePointAt(0).toString(16).toUpperCase().padStart(4, "0");
      rows.textContent = "";
      encodings.forEach((name, i) => {
        const row = document.createElement("div");
        row.style.cssText = "border:1px solid rgba(11,111,174,.28);border-radius:8px;padding:.6rem;margin:.5rem 0;";
        const label = document.createElement("strong");
        const bytes = example[i] ? example[i].split(" ") : [];
        label.textContent = name + " — " + (bytes.length ? bytes.length + " バイト" : "表現できない");
        row.append(label);
        if (bytes.length) {
          const values = document.createElement("div");
          values.style.cssText = "display:flex;flex-wrap:wrap;gap:.35rem;margin-top:.4rem;";
          bytes.forEach(byte => {
            const cell = document.createElement("code");
            cell.style.cssText = "display:inline-block;border:1px solid #0b6fae;border-radius:4px;padding:.2rem .45rem;";
            cell.textContent = byte;
            values.append(cell);
          });
          row.append(values);
        }
        rows.append(row);
      });
      note.textContent = example[4];
    }
    select.addEventListener("change", render);
    render();
    demo.hidden = false;
  });
});
