(() => {
  "use strict";
  // Compare civil dates in Japan, regardless of the reader's device time zone.
  const today = new Date(Date.now() + 9 * 60 * 60 * 1000).toISOString().slice(0, 10);
  document.querySelectorAll("[data-past-after]").forEach((node) => {
    if (today > node.dataset.pastAfter) node.textContent = "（掲載日程経過）";
  });
  document.querySelectorAll("[data-review-on]").forEach((node) => {
    if (today >= node.dataset.reviewOn) node.textContent = "（再確認時期：最新情報は公式へ）";
  });

  document.querySelectorAll("[data-fresh-updates]").forEach((section) => {
    const filter = section.querySelector("[data-fresh-filter]");
    if (!filter) return;
    const buttons = Array.from(filter.querySelectorAll("button[data-category]"));
    const items = Array.from(section.querySelectorAll(".fresh-update"));
    const count = section.querySelector("[data-fresh-count]");
    if (!count || !items.length) return;
    buttons.forEach((button) => button.addEventListener("click", () => {
      const selected = button.dataset.category;
      buttons.forEach((other) => other.setAttribute("aria-pressed", String(other === button)));
      let shown = 0;
      items.forEach((item) => {
        item.hidden = selected !== "all" && selected !== item.dataset.category;
        if (!item.hidden) shown += 1;
      });
      count.textContent = shown + "件を表示中";
    }));
    filter.hidden = false;
  });
})();
