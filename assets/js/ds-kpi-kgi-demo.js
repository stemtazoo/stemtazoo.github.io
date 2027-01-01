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

    function formatManYen(yen) {
      const man = yen / 10000;
      const rounded = Math.round(man * 10) / 10;
      const digits = Number.isInteger(rounded) ? 0 : 1;
      return `${formatNumber(rounded, digits)}万円`;
    }

    function render() {
      const visitors = clamp(inputs.visitors);
      const rate = clamp(inputs.rate);
      const amount = clamp(inputs.amount);
      const buyers = (visitors * rate) / 100;
      const sales = buyers * amount;
      const achievement = (sales / GOAL_YEN) * 100;
      const achievementRounded = Math.round(achievement * 10) / 10;
      const achievementDigits = Number.isInteger(achievementRounded) ? 0 : 1;

      values.visitors.textContent = `${formatNumber(visitors, 0)}人`;
      values.rate.textContent = `${formatNumber(rate, 1)}%`;
      values.amount.textContent = `${formatNumber(amount, 0)}円`;
      readout.textContent =
        `訪問者数${formatNumber(visitors, 0)}人 × 購入率${formatNumber(rate, 1)}%` +
        `（購入者数 約${formatNumber(Math.round(buyers), 0)}人）× 平均購入額${formatNumber(amount, 0)}円` +
        ` ＝ 売上試算 ${formatManYen(sales)}／KGI達成率 ${formatNumber(achievementRounded, achievementDigits)}%` +
        `（目標300万円）`;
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
