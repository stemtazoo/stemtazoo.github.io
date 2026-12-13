(() => {
  const demo = document.getElementById('fe-fp-demo');
  if (demo) {
    const items = [...demo.querySelectorAll('.fe-fp-item')];
    const factor = demo.querySelector('[data-factor]');
    const format = value => Number(value.toFixed(2)).toString();
    const render = () => {
      const parts = items.map(item => {
        const input = item.querySelector('[data-count]');
        const count = Math.max(0, Math.min(99, Math.trunc(Number(input.value) || 0)));
        const weights = item.dataset.weights.split(',').map(Number);
        const subtotal = count * weights[Number(item.querySelector('[data-level]').value)];
        item.querySelector('[data-subtotal]').textContent = String(subtotal);
        return subtotal;
      });
      const total = parts.reduce((sum, part) => sum + part, 0);
      demo.querySelector('[data-total]').textContent = String(total);
      demo.querySelector('[data-adjusted]').textContent = format(total * Number(factor.value));
      demo.querySelector('[data-expression]').textContent = parts.join(' + ') + ' = ' + total;
    };
    demo.addEventListener('submit', event => event.preventDefault());
    demo.addEventListener('input', render);
    demo.addEventListener('change', event => {
      if (event.target.matches('[data-count]')) {
        event.target.value = String(Math.max(0, Math.min(99, Math.trunc(Number(event.target.value) || 0))));
      }
      render();
    });
    demo.addEventListener('reset', () => requestAnimationFrame(render));
    render();
    demo.hidden = false;
  }
  const questions = {
    calculation: {
      correct: 'a',
      explanations: {
        a: '正解！ 重み付き合計32に0.8を掛けると25.6 FPです。',
        b: '不正解：32は補正前の値です。',
        c: '不正解：補正係数で割るのではなく掛けます。',
        d: '不正解：0.8を掛けるので、結果は補正前の32より小さくなります。'
      }
    },
    method: {
      correct: 'd',
      explanations: {
        a: '不正解：標準タスク法は作業を分解し、工数を積み上げます。',
        b: '不正解：類推見積法は過去の類似例を基準にします。',
        c: '不正解：プログラムステップ法はコードのステップ数を基準にします。',
        d: '正解！ 機能の数と複雑さを基準にするのがFP法です。'
      }
    }
  };
  document.querySelectorAll('.fe-fp-quiz[data-quiz]').forEach(quiz => {
    const question = questions[quiz.dataset.quiz];
    if (!question) return;
    const feedback = quiz.querySelector('[data-feedback]');
    const clearFeedback = () => {
      feedback.textContent = '';
      delete feedback.dataset.state;
    };
    quiz.querySelector('[data-check]').addEventListener('click', () => {
      const selected = quiz.querySelector('input:checked');
      feedback.textContent = selected ? question.explanations[selected.value] : '選択肢を選んでください。';
      feedback.dataset.state = !selected ? 'empty' : selected.value === question.correct ? 'correct' : 'incorrect';
    });
    quiz.addEventListener('change', clearFeedback);
    quiz.querySelector('[data-retry]').addEventListener('click', () => {
      quiz.querySelectorAll('input').forEach(input => { input.checked = false; });
      clearFeedback();
      quiz.querySelector('input').focus();
    });
    quiz.querySelector('.fe-fp-quiz-actions').hidden = false;
    feedback.hidden = false;
  });
})();
