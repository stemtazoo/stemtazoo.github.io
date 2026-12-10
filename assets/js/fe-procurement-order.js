(function () {
  const root = document.getElementById('fe-procurement-demo');
  if (!root) return;
  const steps = ['提案評価方法の決定', '提案依頼書（RFP）の発行', '提案評価', '調達先の選定', '調達の実施'];
  const options = [3, 1, 4, 0, 2];
  const hints = ['提案を依頼する前に、評価基準を決めます。', '提案を評価するには、まず提案を依頼する必要があります。', '調達先を決める前に提案書を比較します。', '評価結果を基に調達先を決めます。', '調達先を決めてから契約・発注を進めます。'];
  const choices = root.querySelector('[data-choices]');
  const sequence = root.querySelector('[data-sequence]');
  const status = root.querySelector('[data-status]');
  const check = root.querySelector('[data-check]');
  const undo = root.querySelector('[data-undo]');
  const reset = root.querySelector('[data-reset]');
  const picked = [];
  const buttons = options.map(function (id) {
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = steps[id];
    button.addEventListener('click', function () {
      if (picked.includes(id)) return;
      picked.push(id);
      render();
      const next = buttons.find(function (b) { return !b.disabled; });
      (next || check).focus();
    });
    choices.appendChild(button);
    return button;
  });
  function render() {
    buttons.forEach(function (button, i) {
      button.disabled = picked.includes(options[i]);
      button.setAttribute('aria-pressed', String(button.disabled));
    });
    sequence.textContent = '';
    picked.forEach(function (id) {
      const li = document.createElement('li');
      li.textContent = steps[id];
      sequence.appendChild(li);
    });
    check.disabled = picked.length !== steps.length;
    undo.disabled = reset.disabled = picked.length === 0;
    status.dataset.result = '';
    status.textContent = picked.length === 0 ? '最初の工程を選んでください。' : picked.length + ' / 5 工程を選択済み。' + (check.disabled ? '次の工程を選んでください。' : '「判定する」を押してください。');
  }
  check.addEventListener('click', function () {
    if (picked.length !== steps.length) return;
    const first = picked.findIndex(function (id, i) { return id !== i; });
    Array.from(sequence.children).forEach(function (li, i) {
      const correct = picked[i] === i;
      li.dataset.result = correct ? 'ok' : 'retry';
      li.textContent = steps[picked[i]] + (correct ? '（正しい位置）' : '（位置を見直す）');
    });
    status.dataset.result = first === -1 ? 'ok' : 'retry';
    status.textContent = first === -1 ? '正解！ 評価基準を決め、提案を依頼し、比較してから調達先を選び、調達を実施します。' : '不正解：' + (first + 1) + '番目から見直しましょう。ヒント：' + hints[first];
  });
  undo.addEventListener('click', function () {
    const id = picked.pop();
    render();
    if (id !== undefined) buttons[options.indexOf(id)].focus();
  });
  reset.addEventListener('click', function () {
    picked.length = 0;
    render();
    buttons[0].focus();
  });
  render();
  root.hidden = false;
})();
