document.querySelectorAll('[data-gk-gru]').forEach(root => {
  const zField = root.querySelector('[data-gru-z]');
  const rField = root.querySelector('[data-gru-r]');
  const fmt = x => x.toFixed(3);
  const set = (type, key, value) => {
    root.querySelector('[data-gru-' + type + '="' + key + '"]').textContent = value;
  };
  function update() {
    const z = Number(zField.value) / 100, r = Number(rField.value) / 100;
    const past = .6 * r, candidate = Math.tanh(.4 + past);
    const keep = .6 * z, mix = (1-z) * candidate, hidden = keep + mix;
    const values = {z: zField.value + '%', r: rField.value + '%', candidate: fmt(candidate), hidden: fmt(hidden)};
    Object.entries(values).forEach(([key, value]) => set('value', key, value));
    const svg = {r: '× ' + values.r, past: fmt(past), candidate: '候補：' + fmt(candidate),
      z: '過去 × ' + values.z, other: '候補 × ' + (100-Number(zField.value)) + '%',
      keep: fmt(keep), mix: fmt(mix), hidden: fmt(hidden)};
    Object.entries(svg).forEach(([key, value]) => set('svg', key, value));
    const calc = {past: '0.60 × ' + r.toFixed(2) + ' = ' + fmt(past),
      candidate: 'tanh(0.40 + ' + fmt(past) + ') ≈ ' + fmt(candidate),
      keep: '過去：0.60 × ' + z.toFixed(2) + ' = ' + fmt(keep),
      mix: '候補：' + fmt(candidate) + ' × ' + (1-z).toFixed(2) + ' ≈ ' + fmt(mix),
      hidden: fmt(keep) + ' + ' + fmt(mix) + ' ≈ ' + fmt(hidden)};
    Object.entries(calc).forEach(([key, value]) => set('calc', key, value));
    root.querySelector('[data-gru-live]').textContent = '候補状態 ' + fmt(candidate) + '、新しい隠れ状態 ' + fmt(hidden);
  }
  [zField, rField].forEach(el => el.addEventListener('input', update));
  root.querySelector('[data-gru-reset]').addEventListener('click', () => {
    zField.value = 70; rField.value = 50; update();
  });
  update();
});
