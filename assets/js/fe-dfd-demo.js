(function () {
  'use strict';
  document.querySelectorAll('[data-fe-dfd-demo]').forEach(function (root) {
    var modes = {
      read: {from:'単価データ', to:'売上計算', label:'単価', result:'読み出し：データストアからプロセスへ単価が流れます。売上計算に必要な入力です。'},
      write: {from:'売上計算', to:'売上データ', label:'売上高', result:'書き込み：プロセスからデータストアへ売上高が流れます。計算結果を保存します。'}
    };
    var buttons = root.querySelectorAll('[data-dfd-mode]');
    function render(mode) {
      var item = modes[mode];
      if (!item) return;
      root.querySelector('[data-dfd-store]').textContent = mode === 'read' ? item.from : item.to;
      root.querySelector('[data-dfd-label]').textContent = item.label;
      root.querySelector('[data-dfd-arrow]').setAttribute('d', mode === 'read' ? 'M150 108 V65' : 'M150 65 V108');
      root.querySelector('[data-dfd-desc]').textContent = item.from + 'から' + item.to + 'へ' + item.label + 'が流れる。';
      root.querySelector('[data-dfd-result]').textContent = item.result;
      buttons.forEach(function (button) { button.setAttribute('aria-pressed', String(button.dataset.dfdMode === mode)); });
    }
    buttons.forEach(function (button) { button.addEventListener('click', function () { render(button.dataset.dfdMode); }); });
    root.querySelector('[data-dfd-reset]').addEventListener('click', function () { render('read'); });
    render('read');
    root.querySelector('[data-dfd-controls]').hidden = false;
  });
}());
