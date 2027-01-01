document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("[data-ds-kpi-demo]").forEach((demo) => {
    const GOAL_YEN = 3000000;
    const DEFAULTS = { visitors: 30000, rate: 1.5, amount: 5000 };
    const inputs = {
      visitors: demo.querySelector("[data-kpi-visitors]"),
      rate: demo.querySelector("[data-kpi-rate]"),
      amount: demo.querySelector("[data-kpi-amount]"),
    };
    const values = {
      visitors: demo.querySelector("[data-kpi-visitors-value]"),
      rate: demo.querySelector("[data-kpi-rate-value]"),
      amount: demo.querySelector("[data-kpi-amount-value]"),
    };
    const readout = demo.querySelector("[data-kpi-readout]");
    const barFill = demo.querySelector("[data-kpi-bar-fill]");
    const resetButton = demo.querySelector("[data-kpi-reset]");

    function clamp(input) {
      const min = Number(input.min);
      const max = Number(input.max);
      let value = Number(input.value);
      if (!Number.isFinite(value)) value = min;
      return Math.min(max, Math.max(min, value));
    }

    function formatNumber(value, digits) {
      return value.toLocaleString("ja-JP", {
        minimumFractionDigits: digits,
        maximumFractionDigits: digits,
      });
    }

    // 売上は円単位を正とし、1万円以上では万円も併記する。
    // 万円表示だけだと100円のような小さい売上が「0万円」に見えるため。
    function formatSales(yen) {
      const yenText = `${formatNumber(yen, 0)}円`;
      if (yen < 10000) return yenText;
      const man = Math.round((yen / 10000) * 100) / 100;
      const manText = man
        .toFixed(2)
        .replace(/0+$/, "")
        .replace(/\.$/, "");
      const manNumber = Number(manText);
      return `${yenText}（${formatNumber(manNumber, manText.includes(".") ? manText.split(".")[1].length : 0)}万円）`;
    }

    // 達成率は小数第4位まで表示し、末尾の0を取り除く。
    // 99.96%が「100%」に見えるような丸めで未達・達成を誤解させないため。
    function formatAchievement(value) {
      if (value === 0) return "0";
      return value
        .toFixed(4)
        .replace(/0+$/, "")
        .replace(/\.$/, "");
    }

    function render() {
      const visitors = clamp(inputs.visitors);
      const rate = clamp(inputs.rate);
      const amount = clamp(inputs.amount);
      // 購入率は0.1%刻みなので、10倍した整数で計算して浮動小数点誤差を避ける。
      // 売上は円単位の整数にそろえ、達成・未達の判定は丸め前のこの値で行う。
      const rateTenths = Math.round(rate * 10);
      const buyers = Math.round((visitors * rateTenths) / 1000);
      const salesYen = Math.round((visitors * rateTenths * amount) / 1000);
      const achievement = (salesYen / GOAL_YEN) * 100;
      const diffYen = salesYen - GOAL_YEN;
      const judgment =
        diffYen < 0
          ? `未達、あと${formatNumber(-diffYen, 0)}円不足`
          : diffYen === 0
            ? "達成（目標ちょうど）"
            : `達成、目標を${formatNumber(diffYen, 0)}円超過`;
      const buyersText =
        buyers === 0 ? "0人" : `約${formatNumber(buyers, 0)}人`;

      values.visitors.textContent = `${formatNumber(visitors, 0)}人`;
      values.rate.textContent = `${formatNumber(rate, 1)}%`;
      values.amount.textContent = `${formatNumber(amount, 0)}円`;
      readout.textContent =
        `訪問者数${formatNumber(visitors, 0)}人 × 購入率${formatNumber(rate, 1)}%` +
        `（購入者数 ${buyersText}）× 平均購入額${formatNumber(amount, 0)}円` +
        ` ＝ 売上試算 ${formatSales(salesYen)}／KGI達成率 ${formatAchievement(achievement)}%` +
        `（目標300万円：${judgment}）`;
      if (barFill) {
        barFill.style.width = `${Math.min(100, Math.max(0, achievement))}%`;
      }
    }

    Object.values(inputs).forEach((input) => {
      input.disabled = false;
      input.addEventListener("input", render);
    });
    if (resetButton) {
      resetButton.disabled = false;
      resetButton.addEventListener("click", () => {
        inputs.visitors.value = String(DEFAULTS.visitors);
        inputs.rate.value = String(DEFAULTS.rate);
        inputs.amount.value = String(DEFAULTS.amount);
        render();
      });
    }
    render();
  });
});
