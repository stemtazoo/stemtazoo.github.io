// Run: node --test tests/test_portal_freshness.js
const { test } = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const script = fs.readFileSync(path.join(__dirname, "../assets/js/portal-freshness.js"), "utf8");

function fixture(instant, withFilter = true) {
  const categories = ["G検定", "DS検定", "FE試験", "SG試験"];
  const buttons = ["all", ...categories].map(category => ({
    dataset: { category }, attrs: {},
    setAttribute(key, value) { this.attrs[key] = value; },
    addEventListener(type, callback) { this.click = callback; }
  }));
  const items = [...categories, "G検定"].map(category => ({ dataset: { category }, hidden: false }));
  const count = { textContent: "5件を表示中" };
  const filter = { hidden: true, querySelectorAll: () => buttons };
  const section = {
    querySelector: selector => selector === "[data-fresh-filter]" ? (withFilter ? filter : null) : count,
    querySelectorAll: () => items
  };
  const past = { dataset: { pastAfter: "2027-01-08" }, textContent: "" };
  const review = { dataset: { reviewOn: "2027-01-15" }, textContent: "" };
  const document = { querySelectorAll: selector => ({
    "[data-past-after]": [past], "[data-review-on]": [review], "[data-fresh-updates]": [section]
  })[selector] || [] };
  class Clock extends Date { static now() { return Date.parse(instant); } }
  vm.runInNewContext(script, { document, Date: Clock });
  return { buttons, items, count, filter, past, review };
}

test("all filters show only the intended entries and update count and pressed state", () => {
  const { buttons, items, count, filter } = fixture("2026-12-28T00:00:00Z");
  assert.equal(filter.hidden, false);
  for (const button of buttons) {
    button.click();
    const category = button.dataset.category;
    const expected = items.filter(item => category === "all" || category === item.dataset.category);
    assert.deepEqual(items.filter(item => !item.hidden), expected);
    assert.equal(count.textContent, expected.length + "件を表示中");
    assert.equal(button.attrs["aria-pressed"], "true");
    assert.equal(buttons.filter(other => other.attrs["aria-pressed"] === "true").length, 1);
  }
});
test("JST deadline and review boundary never assert actual official reopening", () => {
  assert.equal(fixture("2027-01-08T14:59:59Z").past.textContent, "");
  assert.equal(fixture("2027-01-08T15:00:00Z").past.textContent, "（掲載日程経過）");
  assert.equal(fixture("2027-01-14T14:59:59Z").review.textContent, "");
  assert.equal(fixture("2027-01-14T15:00:00Z").review.textContent, "（再確認時期：最新情報は公式へ）");
});
test("an exam-specific list needs no filter and stays visible", () => {
  const { filter, items } = fixture("2026-12-28T00:00:00Z", false);
  assert.equal(filter.hidden, true);
  assert.equal(items.every(item => !item.hidden), true);
});
