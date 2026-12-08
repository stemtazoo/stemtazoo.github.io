(() => {
  'use strict';
  const root = document.getElementById('fe-migration-demo');
  if (!root) return;
  const mode = root.querySelector('select');
  const cells = Array.from(root.querySelectorAll('[data-migration-state]'));
  const button = action => root.querySelector('[data-migration-action="' + action + '"]');
  const stepLabel = root.querySelector('#fe-migration-step');
  const feedback = root.querySelector('#fe-migration-feedback');
  const failureText = root.querySelector('#fe-migration-failure');
  let step = 0;
  let failed = false;
  const labels = ['開始前', '移行①', '移行②', '移行完了'];
  function states(method, time) {
    return [0, 1, 2].map(i => method === 'phase' ? (time > i ? 'new' : 'old') :
      method === 'all' ? (time >= 2 ? 'new' : 'old') :
      time === 0 ? 'old' : time === 3 ? 'new' : 'both');
  }
  function render() {
    const current = states(mode.value, step);
    const affected = current.filter(s => s !== 'old').length;
    stepLabel.textContent = labels[step] + '（' + step + ' / 3）';
    cells.forEach((cell, i) => {
      cell.dataset.state = current[i];
      cell.textContent = {old: '旧システム', new: '新システム', both: '新旧とも稼働'}[current[i]];
      cell.classList.toggle('is-failed', failed && current[i] !== 'old');
      if (failed && current[i] !== 'old') cell.textContent += '（新側に障害）';
    });
    feedback.textContent = step === 0 ? '全ての部門が旧システムを利用しています。' :
      mode.value === 'all' ? (step === 1 ? '切替えの準備中です。まだ全て旧システムです。' : '全3部門を同時に切り替えました。') :
      mode.value === 'phase' ? affected + '部門が新システムへ切替え済みです。残りは旧システムを利用します。' :
      step === 3 ? '結果の照合が済んだ想定で、新システムだけに切り替えました。' : '全3部門で新旧システムを同時に動かし、結果を比較します。';
    button('back').disabled = step === 0;
    button('next').disabled = step === 3 || failed;
    button('failure').disabled = affected === 0;
    button('failure').setAttribute('aria-pressed', String(failed));
    button('failure').textContent = failed ? '障害シナリオを解除' : '新システムで障害を発生させる';
    failureText.textContent = !failed ? '' : mode.value === 'parallel' && step < 3 ?
      '新側で障害が発生しました。旧側も稼働中ですが、結果やデータの整合性を確認して旧側の利用継続を判断します。' :
      '新側で障害が発生しました。この例では' + affected + '部門が影響対象です。切り戻し条件と復旧手順を確認します。';
  }
  function move(value) { step = Math.max(0, Math.min(3, value)); failed = false; render(); }
  mode.addEventListener('change', () => move(0));
  button('back').addEventListener('click', () => move(step - 1));
  button('next').addEventListener('click', () => { if (!failed) move(step + 1); });
  button('reset').addEventListener('click', () => move(0));
  button('failure').addEventListener('click', () => { if (!button('failure').disabled) { failed = !failed; render(); } });
  render();
  root.hidden = false;
})();
