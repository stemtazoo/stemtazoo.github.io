(() => {
  const toc = document.querySelector(".article-toc");
  if (!toc) return;

  const layout = toc.closest(".site-layout");
  const sidebar = toc.closest(".site-sidebar");
  const main = layout.querySelector(".site-main");
  const content = main.querySelector(".pagefind-content");
  const list = toc.querySelector(".article-toc__list");
  const desktop = window.matchMedia("(min-width: 1024px)");
  const tocTitle = /^(?:目次|記事の目次|この記事の目次|このページの目次)$/;
  const relatedTitle = /^(?:🔗\s*)?(?:関連記事|関連リンク|次に読むなら)$/;
  const featuredSubheading = /^(?:触って覚える|(?:オリジナル)?確認問題)(?:$|\s|[：:（(])/;

  const headings = [...content.querySelectorAll(
    ":scope > h2, :scope > h3, :scope > [data-article-toc-sections] > section > h2"
  )];
  if (content.querySelector("#markdown-toc, #toc, #table-of-contents, nav[role='doc-toc']") ||
      headings.some((heading) => tocTitle.test(heading.textContent.trim()))) return;

  const sections = [];
  let section;
  for (const heading of headings) {
    const title = heading.textContent.trim();
    const isSection = heading.tagName === "H2";
    const canLink = heading.id && document.getElementById(heading.id) === heading &&
      !heading.matches(".no_toc, [hidden]") && title;

    if (isSection) {
      section = null;
      if (canLink && !relatedTitle.test(title)) {
        section = { heading, title, children: [] };
        sections.push(section);
      }
    } else if (section && canLink &&
               (heading.classList.contains("article-toc-entry") || featuredSubheading.test(title))) {
      section.children.push({ heading, title });
    }
  }

  if (sections.length < 3) return;

  const entries = [];
  function appendEntry({ heading, title }, targetList) {
    const item = document.createElement("li");
    const link = document.createElement("a");
    link.href = "#" + encodeURIComponent(heading.id);
    link.textContent = title;
    heading.classList.add("article-toc-target");
    if (!heading.hasAttribute("tabindex")) heading.tabIndex = -1;
    item.append(link);
    targetList.append(item);
    entries.push({ heading, link });
    return item;
  }

  for (const entry of sections) {
    const item = appendEntry(entry, list);
    if (entry.children.length) {
      const sublist = document.createElement("ul");
      sublist.className = "sidebar-list article-toc__sublist";
      item.append(sublist);
      for (const child of entry.children) appendEntry(child, sublist);
    }
  }

  layout.insertBefore(sidebar, main);
  layout.classList.add("site-layout--article-toc");
  toc.hidden = false;

  let activeLink;
  let frame;

  function updateCurrentSection() {
    frame = undefined;
    if (!desktop.matches) return;

    const offset = parseFloat(getComputedStyle(entries[0].heading).scrollMarginTop) + 1;
    const current = entries.findLast(({ heading }) => heading.getBoundingClientRect().top <= offset);
    if (current?.link !== activeLink) {
      activeLink?.removeAttribute("aria-current");
      activeLink = current?.link;
      activeLink?.setAttribute("aria-current", "location");
    }

    if (activeLink && list.scrollHeight > list.clientHeight && !list.contains(document.activeElement)) {
      const linkRect = activeLink.getBoundingClientRect();
      const listRect = list.getBoundingClientRect();
      if (linkRect.top < listRect.top) {
        list.scrollTop += linkRect.top - listRect.top;
      } else if (linkRect.bottom > listRect.bottom) {
        list.scrollTop += linkRect.bottom - listRect.bottom;
      }
    }
  }

  function scheduleCurrentSection() {
    if (frame === undefined && desktop.matches) {
      frame = window.requestAnimationFrame(updateCurrentSection);
    }
  }

  window.addEventListener("scroll", scheduleCurrentSection, { passive: true });
  window.addEventListener("resize", scheduleCurrentSection);
  window.addEventListener("hashchange", scheduleCurrentSection);
  new ResizeObserver(scheduleCurrentSection).observe(content);
  scheduleCurrentSection();
})();
