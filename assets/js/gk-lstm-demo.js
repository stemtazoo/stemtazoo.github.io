document.querySelectorAll('[data-gk-lstm]').forEach(root => {
  const keys = ['forget', 'input', 'candidate', 'output'];
  const fields = keys.map(key => root.querySelector('[data-' + key + ']'));
  const result = root.querySelector('[data-result]');
  const set = (attribute, key, value) => {
    const el = root.querySelector('[' + attribute + '="' + key + '"]');
    if (el) el.textContent = value;
  };
  const format = value => value.toFixed(3);
  function update() {
    const [f, i, g, o] = fields.map(field => Number(field.value) / 100);
    const prev = 0.6;
    const retained = f * prev, added = i * g;
    const next = retained + added, activated = Math.tanh(next);
    const hidden = o * activated;
    fields.forEach((field, index) => {
      const display = root.querySelector('[data-value-' + keys[index] + ']');
      if (display) display.textContent = field.value + '%';
    });
    const values = {
      candidate: g.toFixed(2), forget: fields[0].value + '%',
      input: fields[1].value + '%', retained: '残す：' + format(retained),
      added: '追加：' + format(added), cell: format(next),
      tanh: 'tanh：' + format(activated), output: '出力ゲート × ' + fields[3].value + '%',
      hidden: format(hidden)
    };
    Object.entries(values).forEach(([key, value]) => set('data-lstm-value', key, value));
    set('data-lstm-summary', 'cell', format(next));
    set('data-lstm-summary', 'hidden', format(hidden));
    const formulas = {
      retained: '0.60 × ' + f.toFixed(2) + ' = ' + format(retained),
      added: g.toFixed(2) + ' × ' + i.toFixed(2) + ' = ' + format(added),
      cell: format(retained) + ' + ' + format(added) + ' ≈ ' + format(next),
      tanh: 'tanh(' + format(next) + ') ≈ ' + format(activated),
      hidden: format(activated) + ' × ' + o.toFixed(2) + ' ≈ ' + format(hidden)
    };
    Object.entries(formulas).forEach(([key, value]) => set('data-lstm-calc', key, value));
    result.textContent = '新しいセル状態 Cₜ = ' + format(next) + ' ／ 出力 hₜ ≈ ' + format(hidden);
  }
  fields.forEach(field => field.addEventListener('input', update));
  const reset = root.querySelector('[data-lstm-reset]');
  if (reset) reset.addEventListener('click', () => {
    fields.forEach((field, index) => { field.value = [80, 50, 40, 70][index]; });
    update();
  });
  update();
});
