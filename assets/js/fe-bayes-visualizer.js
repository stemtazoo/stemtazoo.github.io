(() => {
  'use strict';
  const calculate = (prior, detection, falseRate) => {
    // 10,000個換算。整数%を使うので各件数は整数になる。
    const defective = prior * 100;
    const good = 10000 - defective;
    const trueCount = prior * detection;
    const falseCount = (100 - prior) * falseRate;
    const total = trueCount + falseCount;
    return { defective, good, trueCount, falseCount, total,
      posterior: total === 0 ? null : trueCount / total * 100 };
  };
  document.querySelectorAll('[data-fe-bayes]').forEach(root => {
    const get = name => root.querySelector('[data-' + name + ']');
    const fields = ['prior', 'detection', 'false'];
    const inputs = fields.map(get);
    const fmt = n => n.toLocaleString('ja-JP');
    function update() {
      const [p, d, f] = inputs.map(input => Number(input.value));
      const c = calculate(p, d, f);
      fields.forEach((name, i) => { get(name + '-value').textContent = inputs[i].value + '%'; });
      get('true-calc').textContent = fmt(c.defective) + ' × ' + d + '%';
      get('false-calc').textContent = fmt(c.good) + ' × ' + f + '%';
      get('true-count').textContent = fmt(c.trueCount) + '個';
      get('false-count').textContent = fmt(c.falseCount) + '個';
      get('total').textContent = '警報の合計：' + fmt(c.trueCount) + ' + ' + fmt(c.falseCount) + ' = ' + fmt(c.total) + '個';
      get('bar').hidden = c.total === 0;
      get('bar-true').style.width = (c.posterior ?? 0) + '%';
      get('bar-false').style.width = (c.posterior === null ? 0 : 100 - c.posterior) + '%';
      if (c.posterior === null) {
        get('posterior').textContent = '計算できない';
        get('change').textContent = '警報が出る確率は0%';
        get('calculation').textContent = '分母が0なので定義できません。';
        get('explanation').textContent = '警報が出るという条件を満たす製品がありません。';
      } else {
        const value = c.posterior.toFixed(1) + '%';
        get('posterior').textContent = '約' + value;
        get('change').textContent = '事前確率 ' + p + '% → 事後確率 ' + value;
        get('calculation').textContent = fmt(c.trueCount) + ' ÷ ' + fmt(c.total) + ' ≒ ' + value;
        const direction = d > f ? '上がります' : d < f ? '下がります' : '変わりません';
        get('explanation').textContent = '事前確率と比べると、警報後の確率は' + direction + '。検出率の分母は不良品、事後確率の分母は警報全体です。';
      }
    }
    inputs.forEach(input => input.addEventListener('input', update));
    get('reset').addEventListener('click', () => {
      inputs.forEach((input, i) => { input.value = [1, 90, 5][i]; });
      update();
    });
    update();
    root.hidden = false;
  });
})();
