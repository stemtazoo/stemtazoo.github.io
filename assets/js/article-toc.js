(() => {
  const layout = document.querySelector(".site-layout--article-toc");
  if (!layout) return;

  const sidebar = layout.querySelector(".site-sidebar");
  const toc = sidebar.querySelector(".article-toc");
  const list = toc.querySelector(".article-toc__list");
  const content = layout.querySelector(".pagefind-content");

  if (content.querySelector("#markdown-toc, nav[role='doc-toc']")) return;

  const headings = [...content.querySelectorAll(
    ":scope > h2[id], :scope > h3.article-toc-entry[id]"
  )].filter((heading) => !heading.matches(".no_toc, [hidden]"));
  if (headings.filter((heading) => heading.tagName === "H2").length < 3) return;

  const entries = [];
  let parentItem;
  let sublist;

  for (const heading of headings) {
    const isSection = heading.tagName === "H2";
    if (!isSection && !parentItem) continue;

    const item = document.createElement("li");
    const link = document.createElement("a");
    link.href = "#" + encodeURIComponent(heading.id);
    link.textContent = heading.textContent.trim();
    heading.tabIndex = -1;
    item.append(link);
    entries.push({ heading, link });

    if (isSection) {
      list.append(item);
      parentItem = item;
      sublist = null;
    } else {
      if (!sublist) {
        sublist = document.createElement("ul");
        sublist.className = "sidebar-list article-toc__sublist";
        parentItem.append(sublist);
      }
      sublist.append(item);
    }
  }

  toc.hidden = false;
  const desktop = window.matchMedia("(min-width: 1024px)");

  function updateStickyPosition() {
    if (!desktop.matches) return;

    const inset = parseFloat(getComputedStyle(sidebar).top);
    const gap = parseFloat(getComputedStyle(toc).marginBottom);
    const minimumStudyNavHeight = 160;
    const fits = toc.offsetHeight + gap + minimumStudyNavHeight + inset * 2 <= window.innerHeight;
    sidebar.classList.toggle("site-sidebar--static", !fits);
    sidebar.classList.toggle("site-sidebar--bounded", fits);
  }

  let activeLink;
  let frame;

  function updateCurrentSection() {
    frame = undefined;
    if (!desktop.matches) return;

    const offset = parseFloat(getComputedStyle(entries[0].heading).scrollMarginTop) + 1;
    const current = entries.findLast(({ heading }) => heading.getBoundingClientRect().top <= offset);
    if (current?.link === activeLink) return;

    activeLink?.removeAttribute("aria-current");
    activeLink = current?.link;
    activeLink?.setAttribute("aria-current", "location");
  }

  function scheduleCurrentSection() {
    if (frame === undefined && desktop.matches) {
      frame = window.requestAnimationFrame(updateCurrentSection);
    }
  }

  function updateLayout() {
    updateStickyPosition();
    scheduleCurrentSection();
  }

  window.addEventListener("scroll", scheduleCurrentSection, { passive: true });
  window.addEventListener("resize", updateLayout);
  window.addEventListener("hashchange", scheduleCurrentSection);
  const observer = new ResizeObserver(updateLayout);
  observer.observe(toc);
  observer.observe(content);
  updateLayout();
})();
