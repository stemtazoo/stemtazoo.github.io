#!/usr/bin/env python3
"""Ad-isolated, report-only responsive layout pilot on built HTML."""
import argparse
import json
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from urllib.parse import urlsplit

WIDTHS = (320, 390, 640, 641, 1280)
PAGES = ("/fe/cpu-scheduling/", "/fe/risc-cisc/", "/gk/confusion-matrix/",
         "/ds/sql-ddl-dml/", "/sg/dummy-activity/")

MEASURE = r"""() => {
  const viewport = document.documentElement.clientWidth;
  const issues = [];
  // A deliberately clipped 1px semantic header is not a visual box.
  // Keep its accessibility semantics; do not suppress ordinary clipped content.
  const clippedHeader = e => {
    const h = e.closest('thead');
    if (!h || !h.closest('table.study-comparison')) return false;
    const s = getComputedStyle(h), r = h.getBoundingClientRect();
    return s.position === 'absolute' && r.width <= 2 && r.height <= 2
      && s.overflow === 'hidden' && s.clipPath === 'inset(50%)';
  };
  const visible = e => {
    if (clippedHeader(e)) return false;
    const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && s.visibility === 'visible'
      && s.display !== 'none' && !e.closest('[aria-hidden="true"]');
  };
  const add = (kind,e,extra={}) => issues.push({
    kind, tag:e.tagName.toLowerCase(), id:e.id, className:e.getAttribute('class'),
    text:(e.textContent || '').trim().slice(0,80), ...extra
  });
  const scrollParent = e => {
    for(let p=e.parentElement;p && p!==document.body;p=p.parentElement) {
      const s=getComputedStyle(p);
      if(['auto','scroll'].includes(s.overflowX) && p.scrollWidth>p.clientWidth+1)
        return p;
    }
    return null;
  };
  // Record self-scroll separately from an ancestor. Keep legacy containment
  // semantics until the evidence is evaluated; a bounded box is not proof
  // of intentional or operable scrolling.
  const scrollBox = e => {
    if (!e) return null;
    const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    return {tag:e.tagName.toLowerCase(), id:e.id,
      className:e.getAttribute('class'), overflowX:s.overflowX,
      clientWidth:e.clientWidth, scrollWidth:e.scrollWidth,
      scrollPixels:Math.max(0,e.scrollWidth-e.clientWidth),
      left:r.left, right:r.right,
      inViewport:r.width>0 && r.left>=-1 && r.right<=viewport+1,
      scrollableX:['auto','scroll'].includes(s.overflowX)
        && e.clientWidth>0 && e.scrollWidth>e.clientWidth+1};
  };
  const width = document.documentElement.scrollWidth;
  if(width > viewport+1) add('page-overflow',document.documentElement,{pixels:width-viewport});
  const root=document.querySelector('.post-content, .page-content, article, main') || document.body;
  for(const e of root.querySelectorAll('table,pre,img,svg,button,input:not([type=hidden]),select,td,th')) {
    if(!visible(e)) continue;
    const r=e.getBoundingClientRect(), parent=scrollParent(e);
    if((r.left < -1 || r.right > viewport+1) && !parent)
      add('element-outside-viewport',e,{left:r.left,right:r.right});
    if(['TABLE','PRE'].includes(e.tagName) && (parent || e.scrollWidth>e.clientWidth+1))
      add('scroll-review',e,{contained:!!parent, scrollEvidence:{self:scrollBox(e), ancestor:scrollBox(parent)}});
    if(['TD','TH','BUTTON'].includes(e.tagName) && e.clientWidth>0 &&
       e.scrollWidth>e.clientWidth+1 && !parent &&
       ['hidden','clip'].includes(getComputedStyle(e).overflowX))
      add('possible-text-clipping',e,{pixels:e.scrollWidth-e.clientWidth});
    if(e.tagName==='BUTTON' && !e.disabled && (r.width<24 || r.height<24))
      add('small-target-review',e,{width:r.width,height:r.height});
  }
  const tables = Array.from(root.querySelectorAll('table')).filter(visible).map(e => {
    const p = scrollParent(e);
    const pixels = Math.max(0, e.scrollWidth-e.clientWidth,
      p ? p.scrollWidth-p.clientWidth : 0);
    return {id:e.id, text:e.textContent.trim().replace(/\s+/g,' ').slice(0,500),
      scroll:pixels>1, pixels};
  });
  return {viewport, documentWidth:width, findings:issues, tables};
}"""

def fixture_checks(browser):
    page = browser.new_page(viewport={"width": 320, "height": 700})
    try:
        page.set_content('<style>body{margin:0} table{width:700px} .scroll{overflow-x:auto}</style><main><div class="scroll"><table><tr><td>1</td></tr></table></div></main>')
        good = page.evaluate(MEASURE)["findings"]
        assert any(x["kind"] == "scroll-review" for x in good), good
        assert not any(x["kind"] in ("page-overflow", "element-outside-viewport") for x in good), good
        page.set_content('<style>body{margin:0} button{width:700px}</style><main><button>Wide</button></main>')
        bad = page.evaluate(MEASURE)["findings"]
        assert {"page-overflow", "element-outside-viewport"} <= {x["kind"] for x in bad}, bad
        page.set_content('<style>button{width:18px;height:18px;padding:0}td{display:block;width:30px;overflow:hidden;white-space:nowrap}</style><main><button>X</button><table><tr><td>LongUnbreakableText</td></tr></table></main>')
        small = page.evaluate(MEASURE)["findings"]
        assert {"small-target-review", "possible-text-clipping"} <= {x["kind"] for x in small}, small
        page.set_content('<style>body{margin:0}thead{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)} th{min-width:700px}</style><main><table class="study-comparison"><thead><tr><th id="semantic-header">Hidden header</th></tr></thead><tbody><tr><td>Visible value</td></tr></tbody></table></main>')
        hidden = page.evaluate(MEASURE)["findings"]
        assert not any(x["id"] == "semantic-header" for x in hidden), hidden
        page.set_content('<style>body{margin:0}th{min-width:700px}</style><main><table class="study-comparison"><thead><tr><th id="visible-header">Visible header</th></tr></thead></table></main>')
        visible = page.evaluate(MEASURE)["findings"]
        assert any(x["id"] == "visible-header" and x["kind"] == "element-outside-viewport" for x in visible), visible
        # Distinguish a self-scrolling box from hidden overflow and a
        # scrollable ancestor. Probe actual movement in the isolated fixture,
        # not in article pages (which may have scroll event handlers).
        page.set_content('<style>body{margin:0}pre{width:200px;white-space:pre;overflow-x:auto}</style><main><pre id="self">' + 'x'*100 + '</pre></main>')
        self_find = next(x for x in page.evaluate(MEASURE)["findings"] if x["id"] == "self" and x["kind"] == "scroll-review")
        box = self_find["scrollEvidence"]["self"]
        assert box["scrollableX"] and box["inViewport"] and box["scrollPixels"] > 0, self_find
        assert not self_find["contained"] and self_find["scrollEvidence"]["ancestor"] is None, self_find
        assert page.locator("#self").evaluate("e => { e.scrollLeft = e.scrollWidth; return e.scrollLeft > 0; }"), self_find
        page.set_content('<style>body{margin:0}pre{width:200px;white-space:pre;overflow-x:hidden}</style><main><pre id="hidden">' + 'x'*100 + '</pre></main>')
        hidden_find = next(x for x in page.evaluate(MEASURE)["findings"] if x["id"] == "hidden" and x["kind"] == "scroll-review")
        assert hidden_find["scrollEvidence"]["self"]["scrollPixels"] > 0 and not hidden_find["scrollEvidence"]["self"]["scrollableX"], hidden_find
        page.set_content('<style>body{margin:0}.scroll{width:200px;overflow-x:auto}table{width:700px}</style><main><div id="wrapper" class="scroll"><table id="nested"><tr><td>1</td></tr></table></div></main>')
        nested_find = next(x for x in page.evaluate(MEASURE)["findings"] if x["id"] == "nested" and x["kind"] == "scroll-review")
        ancestor = nested_find["scrollEvidence"]["ancestor"]
        assert nested_find["contained"] and ancestor["id"] == "wrapper" and ancestor["scrollableX"] and ancestor["inViewport"], nested_find
        assert not nested_find["scrollEvidence"]["self"]["scrollableX"], nested_find
        assert page.locator("#wrapper").evaluate("e => { e.scrollLeft = e.scrollWidth; return e.scrollLeft > 0; }"), nested_find
        page.set_content('<style>body{margin:0}.scroll{width:400px;overflow-x:auto}table{width:700px}</style><main><div class="scroll"><table id="wide"><tr><td>1</td></tr></table></div></main>')
        wide = page.evaluate(MEASURE)["findings"]
        wide_find = next(x for x in wide if x["id"] == "wide" and x["kind"] == "scroll-review")
        assert not wide_find["scrollEvidence"]["ancestor"]["inViewport"], wide_find
        assert any(x["kind"] == "page-overflow" for x in wide), wide
        return {"status": "passed", "cases": 9}
    finally:
        page.close()

def main():
    from playwright.sync_api import sync_playwright
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, default=Path("_site"))
    parser.add_argument("--output", type=Path, default=Path("artifacts/mobile-layout"))
    parser.add_argument("--page", action="append", help="Local study permalink; repeatable")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    if not args.site.is_dir():
        raise SystemExit("Missing built site")
    pages = args.page or PAGES
    for path in pages:
        if not path.startswith(("/fe/", "/gk/", "/ds/", "/sg/")) or not path.endswith("/") or ".." in path or urlsplit(path).query or urlsplit(path).fragment:
            raise SystemExit("Invalid study permalink: " + path)
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(args.site.resolve())))
    Thread(target=server.serve_forever, daemon=True).start()
    origin = f"http://127.0.0.1:{server.server_port}"
    report = {"mode":"report-only", "pages":list(pages), "widths":WIDTHS, "records":[], "fixtures":{"status":"not_run"}}
    failed = False
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            report["browser"] = browser.version
            report["fixtures"] = fixture_checks(browser)
            for path in pages:
                for width in WIDTHS:
                    record = {"page":path, "width":width, "status":"not_run"}
                    report["records"].append(record)
                    context = browser.new_context(viewport={"width":width,"height":850}, service_workers="block")
                    blocked = []
                    def route_request(route):
                        url = urlsplit(route.request.url)
                        if f"{url.scheme}://{url.netloc}" == origin:
                            route.continue_()
                        else:
                            blocked.append(url.netloc)
                            route.abort()
                    context.route("**/*", route_request)
                    try:
                        page = context.new_page()
                        response = page.goto(origin+path, wait_until="load", timeout=30000)
                        if not response or not response.ok or not page.url.startswith(origin+"/"):
                            raise RuntimeError("Local page unavailable")
                        page.evaluate("document.fonts.ready")
                        record.update(page.evaluate(MEASURE))
                        record["status"] = "measured"
                        name = path.strip("/").replace("/","-") + f"-{width}.png"
                        page.screenshot(path=str(args.output/name), full_page=False, animations="disabled")
                        record["screenshot"] = name
                    except Exception as exc:
                        record.update(status="error", error=str(exc))
                        failed = True
                    finally:
                        record["blocked_external_hosts"] = sorted(set(blocked))
                        context.close()
            browser.close()
    except Exception as exc:
        report["execution_error"] = str(exc)
        failed = True
    finally:
        server.shutdown()
        server.server_close()
        (args.output/"report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"Recorded {len(report['records'])} page-width checks; review findings in report.json")
    return int(failed)

if __name__ == "__main__":
    raise SystemExit(main())
