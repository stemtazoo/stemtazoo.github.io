(() => {
  'use strict';
  const questions = [
    ['TCP/IPを使って注文データを送信する。', 0, '通信方法を決めるため、情報伝達規約です。'],
    ['商品コードを8桁で表す。', 1, 'データの形式を決めるため、情報表現規約です。'],
    ['通信障害が発生した場合の復旧・再処理の担当を決める。', 2, '障害時の業務運用を決めるため、業務運用規約です。'],
    ['代金の支払期限を翌月末とする。', 3, '取引条件を決めるため、取引基本規約です。'],
    ['注文データの文字コードをUTF-8とする。', 1, '文字コードはデータの表現に関する取り決めです。'],
    ['システムの稼働時間を9時から18時とする。', 2, 'システムの運用時間に関する取り決めです。']
  ];
  document.querySelectorAll('[data-fe-edi-demo]').forEach(root => {
    const progress = root.querySelector('[data-edi-progress]');
    const question = root.querySelector('[data-edi-question]');
    const options = root.querySelector('[data-edi-options]');
    const choices = Array.from(root.querySelectorAll('[data-edi-choice]'));
    const feedback = root.querySelector('[data-edi-feedback]');
    const next = root.querySelector('[data-edi-next]');
    const reset = root.querySelector('[data-edi-reset]');
    let index = 0, score = 0, answered = false;
    function show() {
      answered = false;
      progress.textContent = (index + 1) + ' / ' + questions.length + '問';
      question.textContent = questions[index][0];
      options.hidden = false;
      options.style.display = 'grid';
      choices.forEach(button => {
        button.disabled = false;
        button.setAttribute('aria-pressed', 'false');
        button.style.opacity = '';
      });
      feedback.textContent = '規約を1つ選んでください。';
      next.disabled = true;
      next.textContent = index === questions.length - 1 ? '結果を見る' : '次の問題';
    }
    choices.forEach(button => button.addEventListener('click', () => {
      if (answered || index >= questions.length) return;
      answered = true;
      const correct = Number(button.dataset.ediChoice) === questions[index][1];
      if (correct) score++;
      choices.forEach(choice => {
        choice.setAttribute('aria-pressed', String(choice === button));
        choice.disabled = true;
      });
      feedback.textContent = (correct ? '正解！ ' : '不正解。正しい規約：' + choices[questions[index][1]].textContent + '。 ') + questions[index][2];
      next.disabled = false;
      next.focus();
    }));
    next.addEventListener('click', () => {
      if (!answered || index >= questions.length) return;
      index++;
      if (index === questions.length) {
        progress.textContent = '全' + questions.length + '問終了';
        question.textContent = score + ' / ' + questions.length + '問 正解';
        options.hidden = true;
        options.style.display = 'none';
        next.disabled = true;
        feedback.textContent = score === questions.length ? '全問正解です！' : '通信・形式・運用・契約の違いを復習しましょう。';
        reset.focus();
      } else {
        show();
        choices[0].focus();
      }
    });
    reset.addEventListener('click', () => {
      index = 0;
      score = 0;
      show();
      choices[0].focus();
    });
    show();
    root.hidden = false;
  });
})();
