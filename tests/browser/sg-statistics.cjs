const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const http = require("node:http");
const { chromium } = require("playwright");
const root = path.resolve("_site");
const mime = {".html":"text/html; charset=utf-8",".js":"application/javascript",".css":"text/css",".json":"application/json",".svg":"image/svg+xml"};
const server = http.createServer((req,res)=>{
  try {
    let file=path.resolve(root,"."+decodeURIComponent(new URL(req.url,"http://localhost").pathname));
    if(file!==root&&!file.startsWith(root+path.sep)){res.writeHead(403).end();return;}
    if(fs.statSync(file).isDirectory())file=path.join(file,"index.html");
    res.writeHead(200,{"Content-Type":mime[path.extname(file)]||"application/octet-stream"});
    fs.createReadStream(file).pipe(res);
  }catch(e){res.writeHead(404).end();}
});
(async()=>{
  await new Promise(resolve=>server.listen(0,"127.0.0.1",resolve));
  const origin="http://127.0.0.1:"+server.address().port;
  const browser=await chromium.launch({headless:true});
  try{
    const data=JSON.parse(fs.readFileSync(path.join(root,"data/ipa-statistics/sg/monthly.json"),"utf8"));
    assert.equal(data.exam,"SG");
    const last=data.records.at(-1), year=last.fiscal_year;
    for(const width of [320,375,768,1280]){
      const context=await browser.newContext({viewport:{width,height:900},serviceWorkers:"block"});
      await context.route("**/*",route=>route.request().url().startsWith(origin+"/")?route.continue():route.abort());
      const page=await context.newPage();
      const errors=[];
      page.on("pageerror",e=>errors.push(e.message));
      await page.goto(origin+"/sg/statistics/");
      await page.waitForFunction(()=>document.querySelector("#fs-age-year")?.disabled===false && document.querySelector("#fs-exp-year")?.disabled===false && document.querySelector("#fs-years")?.disabled===false);
      await page.locator("#fs-annual svg").waitFor();
      assert.match(await page.locator("#fs-kpis").innerText(),new RegExp(last.examinees.toLocaleString("ja-JP")));
      assert.equal(await page.locator("#fs-annual svg rect").count(),data.source_totals.length);
      assert.equal(await page.locator("#fs-age .fs-bar-row").count(),7);
      await page.selectOption("#fs-age-mode","single");
      assert.equal(await page.locator("#fs-age .fs-bar-row").count(),66);
      await page.selectOption("#fs-exp-metric","examinees");
      assert.equal(await page.locator("#fs-exp .fs-bar-row").count(),16);
      const ys=data.source_totals.map(r=>r.fiscal_year);
      const checkboxes=page.locator("#fs-year-options input");
      const lines=page.locator("#fs-monthly svg path.fs-year-series");
      assert.equal(await checkboxes.count(),ys.length);
      assert.equal(await lines.count(),ys.length);
      assert.equal(await page.locator("#fs-monthly table thead th").count(),ys.length+1);
      const latestMonths=data.records.filter(r=>r.fiscal_year===year).length;
      assert.equal(await page.locator('#fs-monthly svg circle[data-year="'+year+'年度"]').count(),latestMonths);
      const colors=await lines.evaluateAll(nodes=>nodes.map(n=>n.getAttribute("stroke")));
      assert.equal(new Set(colors).size,Math.min(ys.length,6));
      await page.click("#fs-recent-years");
      assert.equal(await lines.count(),Math.min(ys.length,2));
      await page.selectOption("#fs-metric","passed");
      const latestTotal=data.records.filter(r=>r.fiscal_year===year).reduce((a,r)=>a+r.passed,0);
      assert.match(await page.locator("#fs-monthly .fs-year-totals").innerText(),new RegExp(latestTotal.toLocaleString("ja-JP")));
      assert.match(await page.locator("#fs-period-comparison").innerText(),new RegExp(latestMonths+"か月"));
      await page.locator('#fs-year-options input[value="'+(year-1)+'"]').uncheck();
      assert.equal(await lines.count(),1);
      assert.equal(await page.locator('#fs-year-options input[value="'+year+'"]').isDisabled(),true);
      await page.click("#fs-all-years");
      assert.equal(await lines.count(),ys.length);
      assert.deepEqual(await lines.evaluateAll(nodes=>nodes.map(n=>n.getAttribute("stroke"))),colors);
      await page.locator("#fs-monthly details summary").click();
      assert.equal(await page.locator("#fs-monthly table tbody tr").count(),12);
      if(latestMonths<12)assert.equal(await page.locator("#fs-monthly table tbody tr").last().locator("td").last().innerText(),"—");
      const revision=await page.locator("#fe-statistics").getAttribute("data-revision");
      for(const selector of ['script[src*="/assets/js/fe-statistics.js"]','link[href*="/assets/css/fe-statistics.css"]']){
        const asset=page.locator(selector);
        const url=await asset.getAttribute(selector.startsWith("script")?"src":"href");
        assert.equal(new URL(url,origin).searchParams.get("v"),revision);
      }
      if(revision){
        const requests=await page.evaluate(()=>performance.getEntriesByType("resource").map(r=>r.name));
        for(const name of ["monthly","age","experience"]){
          assert.ok(requests.some(url=>new URL(url).pathname.endsWith("/"+name+".json")&&new URL(url).searchParams.get("v")===revision),"Missing versioned JSON: "+name);
        }
      }
      const overflow=await page.locator("#fe-statistics").evaluate(e=>e.scrollWidth>e.clientWidth+2);
      assert.equal(overflow,false,"dashboard overflow at "+width);
      assert.deepEqual(errors,[]);
      await context.close();
      console.log("Dashboard passed at "+width+"px");
    }
    const context=await browser.newContext({javaScriptEnabled:false,serviceWorkers:"block"});
    await context.route("**/*",route=>route.request().url().startsWith(origin+"/")?route.continue():route.abort());
    const page=await context.newPage();
    await page.goto(origin+"/sg/statistics/");
    assert.match(await page.locator("body").innerText(),/年度別の基本統計/);
    assert.equal(await page.getByRole("link",{name:/IPA 統計情報/}).count(),1);
    await context.close();
  }finally{await browser.close();server.close();}
})().catch(e=>{console.error(e);server.close();process.exitCode=1;});
