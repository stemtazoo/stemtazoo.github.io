(() => {
  "use strict";
  const panel = document.querySelector("[data-article-share]");
  if (!panel) return;
  const url = panel.dataset.shareUrl;
  const title = panel.dataset.shareTitle;
  const copy = panel.querySelector('[data-share-action="copy"]');
  const native = panel.querySelector('[data-share-action="native"]');
  const status = panel.querySelector("[data-share-status]");
  const fallback = panel.querySelector("[data-share-fallback]");
  const input = fallback.querySelector("input");

  // Intent only: use the site's existing analytics, never transmit title or URL as event data.
  function track(action) {
    try {
      if (typeof window.clarity === "function") window.clarity("event", "article_share_" + action);
    } catch (_) { /* sharing must work without analytics */ }
  }

  function manualCopy(message) {
    status.textContent = message;
    fallback.hidden = false;
    input.focus();
    input.select();
  }

  copy.hidden = false;
  copy.addEventListener("click", async () => {
    track("copy");
    try {
      if (!navigator.clipboard || typeof navigator.clipboard.writeText !== "function") throw new Error("unavailable");
      await navigator.clipboard.writeText(url);
      fallback.hidden = true;
      status.textContent = "URLをコピーしました。";
    } catch (_) {
      manualCopy("自動コピーできませんでした。");
    }
  });

  if (typeof navigator.share === "function") {
    native.hidden = false;
    native.addEventListener("click", async () => {
      track("native");
      status.textContent = "";
      try {
        await navigator.share({ title, url });
      } catch (error) {
        if (error && error.name === "AbortError") return;
        status.textContent = "共有を開けませんでした。URLコピーをご利用ください。";
      }
    });
  }

  panel.querySelectorAll("a[data-share-action]").forEach((anchor) => {
    anchor.addEventListener("click", () => track(anchor.dataset.shareAction));
  });
})();
