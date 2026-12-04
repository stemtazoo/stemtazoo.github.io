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
    const data=JSON.parse(fs.readFileSync(path.join(root,"data/ipa-statistics/fe/monthly.json"),"utf8"));
    const last=data.records.at(-1), year=last.fiscal_year;
    for(const width of [320,375,768,1280]){
      const context=await browser.newContext({viewport:{width,height:900},serviceWorkers:"block"});
      await context.route("**/*",route=>route.request().url().startsWith(origin+"/")?route.continue():route.abort());
      const page=await context.newPage();
      const errors=[];
      page.on("pageerror",e=>errors.push(e.message));
      await page.goto(origin+"/fe/statistics/");
      await page.waitForFunction(()=>document.querySelector("#fs-age-year")?.disabled===false && document.querySelector("#fs-exp-year")?.disabled===false && document.querySelector("#fs-years")?.disabled===false && document.querySelector("#fs-pref-region")?.disabled===false && document.querySelector("#fs-industry-group")?.disabled===false && document.querySelector("#fs-occ-group")?.disabled===false && document.querySelector("#fs-student-school")?.disabled===false && document.querySelector("#fs-education-school")?.disabled===false && document.querySelector("#fs-company-year")?.disabled===false);
      await page.locator("#fs-annual svg").waitFor();
      const score=JSON.parse(fs.readFileSync(path.join(root,"data/ipa-score-distribution/fe/latest.json"),"utf8"));
      if(score.as_of===data.as_of){
        await page.locator("#fs-score-chart .fs-score-bin").first().waitFor();
        assert.equal(await page.locator("#fs-score-chart .fs-score-bin").count(),14);
        for(const [i,b] of score.bins.entries()){
          const rows=page.locator("#fs-score-chart .fs-score-bin").nth(i).locator(".fs-bar-number");
          assert.equal(await rows.nth(0).innerText(),b.a.toLocaleString("ja-JP")+"人");
          assert.equal(await rows.nth(1).innerText(),b.b.toLocaleString("ja-JP")+"人");
        }
        await page.locator("#fs-score-chart summary").click();
        assert.equal(await page.locator("#fs-score-chart tbody tr").count(),15);
        const scoreChart=page.locator("#fs-score-chart");
        const originalWidths=await scoreChart.locator(".fs-bar-fill").evaluateAll(ns=>ns.map(n=>n.style.width));
        for(const [idx,key] of ["a","b"].entries()){
          await page.selectOption("#fs-score-subject",key);
          assert.equal(await scoreChart.locator(".fs-score-pair").count(),14);
          assert.equal(await scoreChart.locator("details").evaluate(e=>e.open),true);
          assert.equal(await scoreChart.locator("thead th").count(),2);
          assert.match(await scoreChart.locator("thead").innerText(),new RegExp("科目"+key.toUpperCase()+"試験"));
          assert.match(await page.locator("#fs-score-period").innerText(),new RegExp(score.totals[key].toLocaleString("ja-JP")));
          assert.deepEqual(await scoreChart.locator(".fs-bar-number").allTextContents(),score.bins.map(b=>b[key].toLocaleString("ja-JP")+"人"));
          assert.deepEqual(await scoreChart.locator(".fs-bar-fill").evaluateAll(ns=>ns.map(n=>n.style.width)),originalWidths.filter((_,i)=>i%2===idx));
          assert.equal(await scoreChart.locator("tbody tr").count(),15);
        }
        await page.selectOption("#fs-score-subject","both");
        assert.equal(await scoreChart.locator(".fs-score-pair").count(),28);
        assert.equal(await scoreChart.locator("thead th").count(),3);
        assert.equal(await scoreChart.locator("details").evaluate(e=>e.open),true);
        await scoreChart.locator("summary").click();
        await page.selectOption("#fs-score-subject","a");
        assert.equal(await scoreChart.locator("details").evaluate(e=>e.open),false);
        await page.selectOption("#fs-score-subject","both");
        assert.equal(await scoreChart.locator("details").evaluate(e=>e.open),false);
        await page.selectOption("#fs-score-metric","share");
        const percent=(b,k)=>score.totals[k]>0?(100*b[k]/score.totals[k]).toFixed(1)+"%":"—";
        assert.deepEqual(await scoreChart.locator(".fs-bar-number").allTextContents(),score.bins.flatMap(b=>["a","b"].map(k=>percent(b,k))));
        const ratioWidths=await scoreChart.locator(".fs-bar-fill").evaluateAll(ns=>ns.map(n=>n.style.width));
        await scoreChart.locator("summary").click();
        for(const [idx,key] of ["a","b"].entries()){
          await page.selectOption("#fs-score-subject",key);
          assert.deepEqual(await scoreChart.locator(".fs-bar-number").allTextContents(),score.bins.map(b=>percent(b,key)));
          assert.deepEqual(await scoreChart.locator(".fs-bar-fill").evaluateAll(ns=>ns.map(n=>n.style.width)),ratioWidths.filter((_,i)=>i%2===idx));
          assert.equal(await scoreChart.locator("details").evaluate(e=>e.open),true);
          assert.equal(await scoreChart.locator("tbody tr").last().locator("td").innerText(),score.totals[key]>0?"100.0%":"—");
        }
        await page.selectOption("#fs-score-subject","both");
        await page.selectOption("#fs-score-metric","count");
        assert.deepEqual(await scoreChart.locator(".fs-bar-fill").evaluateAll(ns=>ns.map(n=>n.style.width)),originalWidths);
        assert.equal(await scoreChart.locator("details").evaluate(e=>e.open),true);
      }else{
        await page.waitForFunction(()=>document.querySelector("#fs-score-period").textContent.includes("未取得"));
        assert.equal(await page.locator("#fs-score-chart .fs-score-bin").count(),0);
        assert.equal(await page.locator("#fs-score-subject").isDisabled(),true);
        assert.equal(await page.locator("#fs-score-metric").isDisabled(),true);
      }
      const history=JSON.parse(fs.readFileSync(path.join(root,"data/ipa-score-distribution/fe/history.json"),"utf8"));
      await page.waitForFunction(()=>document.querySelector("#fs-score-history-status").textContent.includes("保存済み"));
      assert.equal(await page.locator("#fs-score-history-controls").isVisible(),history.months.length>=2);
      if(history.months.length===1)assert.match(await page.locator("#fs-score-history-status").innerText(),/2か月以上/);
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
      const pref=JSON.parse(fs.readFileSync(path.join(root,"data/ipa-statistics/fe/prefecture.json"),"utf8"));
      const currentPref=pref.years.at(-1);
      const category=currentPref.sheets[0].groups.filter(g=>g.role==="category");
      assert.equal(await page.locator("#fs-pref-region option").count(),47);
      assert.equal(await page.locator("#fs-pref-region").inputValue(),"東京都");
      const local=category.find(g=>g.label==="東京都");
      const national=currentPref.sheets[0].groups.find(g=>g.role==="total");
      const displayRate=v=>v[1]?(100*v[2]/v[1]).toFixed(1)+"%":"—";
      assert.deepEqual(await page.locator("#fs-pref .fs-bar-number").allTextContents(),[displayRate(national.total),displayRate(local.total)]);
      await page.selectOption("#fs-pref-metric","examinees");
      assert.deepEqual(await page.locator("#fs-pref .fs-bar-number").allTextContents(),[national.total[1],local.total[1]].map(v=>v.toLocaleString("ja-JP")+"人"));
      await page.selectOption("#fs-pref-region","愛媛県");
      const ehime=category.find(g=>g.label==="愛媛県");
      assert.equal(await page.locator("#fs-pref .fs-bar-label").last().innerText(),"愛媛県");
      assert.equal(await page.locator("#fs-pref .fs-bar-number").last().innerText(),ehime.total[1].toLocaleString("ja-JP")+"人");
      await page.locator("#fs-pref-all > summary").click();
      assert.equal(await page.locator("#fs-pref-list .fs-bar-row").count(),47);
      await page.selectOption("#fs-pref-sort","desc");
      const expected=[...category].sort((a,b)=>b.total[1]-a.total[1]).map(g=>g.label);
      assert.deepEqual(await page.locator("#fs-pref-list .fs-bar-label").allTextContents(),expected);
      await page.selectOption("#fs-pref-sort","asc");
      const ascending=[...category].sort((a,b)=>a.total[1]-b.total[1]).map(g=>g.label);
      assert.deepEqual(await page.locator("#fs-pref-list .fs-bar-label").allTextContents(),ascending);
      const past=pref.years.at(-2);
      await page.selectOption("#fs-pref-year",String(past.fiscal_year));
      assert.equal(await page.locator("#fs-pref-region").inputValue(),"愛媛県");
      assert.match(await page.locator("#fs-pref-period").innerText(),new RegExp(past.fiscal_year+"年度"));
      assert.deepEqual(await page.locator("#fs-pref .fs-bar-number").allTextContents(),["total","category"].map((role,i)=>past.sheets[0].groups.find(g=>g.role===role&&(!i||g.label==="愛媛県")).total[1].toLocaleString("ja-JP")+"人"));
      const industry=JSON.parse(fs.readFileSync(path.join(root,"data/ipa-statistics/fe/industry.json"),"utf8"));
      const industryLatest=industry.years.at(-1);
      const industryGroups=industryLatest.sheets[0].groups;
      const industryTotals=[industryGroups.find(g=>g.role==="total"),...["社会人","学生"].map(p=>industryGroups.find(g=>g.role==="subtotal"&&g.parent===p))];
      assert.deepEqual(await page.locator("#fs-industry .fs-bar-label").allTextContents(),["全国","社会人","学生"]);
      assert.deepEqual(await page.locator("#fs-industry .fs-bar-number").allTextContents(),industryTotals.map(g=>displayRate(g.total)));
      const adults=industryGroups.filter(g=>g.role==="category"&&g.parent==="社会人");
      assert.deepEqual(await page.locator("#fs-industry-breakdown .fs-bar-label").allTextContents(),adults.map(g=>g.label));
      assert.deepEqual(await page.locator("#fs-industry-breakdown .fs-bar-number").allTextContents(),adults.map(g=>displayRate(g.total)));
      await page.selectOption("#fs-industry-metric","examinees");
      await page.selectOption("#fs-industry-group","学生");
      const students=industryGroups.filter(g=>g.role==="category"&&g.parent==="学生");
      assert.deepEqual(await page.locator("#fs-industry-breakdown .fs-bar-label").allTextContents(),students.map(g=>g.label));
      assert.deepEqual(await page.locator("#fs-industry-breakdown .fs-bar-number").allTextContents(),students.map(g=>g.total[1].toLocaleString("ja-JP")+"人"));
      await page.selectOption("#fs-industry-sort","desc");
      assert.deepEqual(await page.locator("#fs-industry-breakdown .fs-bar-label").allTextContents(),[...students].sort((a,b)=>b.total[1]-a.total[1]).map(g=>g.label));
      await page.selectOption("#fs-industry-sort","asc");
      assert.deepEqual(await page.locator("#fs-industry-breakdown .fs-bar-label").allTextContents(),[...students].sort((a,b)=>a.total[1]-b.total[1]).map(g=>g.label));
      const industryPast=industry.years.at(-2);
      await page.selectOption("#fs-industry-year",String(industryPast.fiscal_year));
      assert.equal(await page.locator("#fs-industry-group").inputValue(),"学生");
      assert.match(await page.locator("#fs-industry-period").innerText(),new RegExp(industryPast.fiscal_year+"年度"));
      const pastStudents=industryPast.sheets[0].groups.filter(g=>g.role==="category"&&g.parent==="学生").sort((a,b)=>a.total[1]-b.total[1]);
      assert.deepEqual(await page.locator("#fs-industry-breakdown .fs-bar-number").allTextContents(),pastStudents.map(g=>g.total[1].toLocaleString("ja-JP")+"人"));
      await page.locator("#fs-industry-breakdown details summary").click();
      assert.equal(await page.locator("#fs-industry-breakdown table tbody tr").count(),pastStudents.length);
      const occupation=JSON.parse(fs.readFileSync(path.join(root,"data/ipa-statistics/fe/occupation.json"),"utf8"));
      const occLatest=occupation.years.at(-1), occGroups=occLatest.sheets[0].groups;
      const occTotal=occGroups.find(g=>g.role==="total");
      const occSub=[34,61].map(row=>occGroups.find(g=>g.role==="subtotal"&&g.source_row===row));
      assert.deepEqual(await page.locator("#fs-occ .fs-bar-number").allTextContents(),[occTotal,...occSub].map(g=>displayRate(g.total)));
      const occCategories=occGroups.filter(g=>g.role==="category");
      assert.equal(occCategories.length,18);
      assert.deepEqual(await page.locator("#fs-occ-breakdown .fs-bar-label").allTextContents(),occCategories.map(g=>g.label));
      assert.deepEqual(await page.locator("#fs-occ-breakdown .fs-bar-number").allTextContents(),occCategories.map(g=>displayRate(g.total)));
      await page.selectOption("#fs-occ-metric","examinees");
      for(const row of [34,61]){
        await page.selectOption("#fs-occ-group",String(row));
        const subset=occCategories.filter(g=>g.parent==="小計（行"+row+"）");
        assert.equal(subset.length,row===34?10:8);
        assert.deepEqual(await page.locator("#fs-occ-breakdown .fs-bar-label").allTextContents(),subset.map(g=>g.label));
        assert.deepEqual(await page.locator("#fs-occ-breakdown .fs-bar-number").allTextContents(),subset.map(g=>g.total[1].toLocaleString("ja-JP")+"人"));
      }
      await page.selectOption("#fs-occ-group","all");
      await page.selectOption("#fs-occ-sort","desc");
      assert.deepEqual(await page.locator("#fs-occ-breakdown .fs-bar-label").allTextContents(),[...occCategories].sort((a,b)=>b.total[1]-a.total[1]).map(g=>g.label));
      await page.selectOption("#fs-occ-sort","asc");
      assert.deepEqual(await page.locator("#fs-occ-breakdown .fs-bar-label").allTextContents(),[...occCategories].sort((a,b)=>a.total[1]-b.total[1]).map(g=>g.label));
      const occPast=occupation.years.at(-2);
      await page.selectOption("#fs-occ-year",String(occPast.fiscal_year));
      assert.match(await page.locator("#fs-occ-period").innerText(),new RegExp(occPast.fiscal_year+"年度"));
      assert.equal(await page.locator("#fs-occ .fs-bar-number").first().innerText(),occPast.sheets[0].groups.find(g=>g.role==="total").total[1].toLocaleString("ja-JP")+"人");
      await page.locator("#fs-occ-breakdown details summary").click();
      assert.equal(await page.locator("#fs-occ-breakdown table tbody tr").count(),18);
      const student=JSON.parse(fs.readFileSync(path.join(root,"data/ipa-statistics/fe/student.json"),"utf8"));
      const studentLatest=student.years.at(-1), studentGroups=studentLatest.sheets[0].groups;
      const studentTotal=studentGroups.find(g=>g.role==="total");
      const studentCategories=studentGroups.filter(g=>g.role==="category");
      assert.equal(studentCategories.length,18);
      assert.equal(await page.locator("#fs-student-school").inputValue(),"大学");
      const university=studentCategories.filter(g=>g.label.split("(")[0]==="大学");
      const sumStudent=gs=>gs.reduce((a,g)=>a.map((v,i)=>v+g.total[i]),[0,0,0]);
      assert.equal(university.length,4);
      assert.deepEqual(await page.locator("#fs-student .fs-bar-number").allTextContents(),[studentTotal.total,sumStudent(university)].map(displayRate));
      assert.deepEqual(await page.locator("#fs-student-breakdown .fs-bar-label").allTextContents(),university.map(g=>g.label));
      assert.deepEqual(await page.locator("#fs-student-breakdown .fs-bar-number").allTextContents(),university.map(g=>displayRate(g.total)));
      assert.deepEqual(studentTotal.total,industryTotals[2].total);
      for(const school of ["大学院","短大","高専","専門学校","高校","小・中学校","その他無記入"]){
        await page.selectOption("#fs-student-school",school);
        const subset=studentCategories.filter(g=>g.label.split("(")[0]===school);
        assert.deepEqual(await page.locator("#fs-student-breakdown .fs-bar-label").allTextContents(),subset.map(g=>g.label));
        assert.deepEqual(sumStudent(subset),students.find(g=>g.label===school).total);
      }
      await page.selectOption("#fs-student-school","all");
      assert.equal(await page.locator("#fs-student .fs-bar-row").count(),1);
      assert.equal(await page.locator("#fs-student-breakdown .fs-bar-row").count(),18);
      await page.selectOption("#fs-student-metric","examinees");
      await page.selectOption("#fs-student-sort","desc");
      assert.deepEqual(await page.locator("#fs-student-breakdown .fs-bar-label").allTextContents(),[...studentCategories].sort((a,b)=>b.total[1]-a.total[1]).map(g=>g.label));
      await page.selectOption("#fs-student-sort","asc");
      assert.deepEqual(await page.locator("#fs-student-breakdown .fs-bar-label").allTextContents(),[...studentCategories].sort((a,b)=>a.total[1]-b.total[1]).map(g=>g.label));
      const studentPast=student.years.at(-2);
      await page.selectOption("#fs-student-year",String(studentPast.fiscal_year));
      assert.match(await page.locator("#fs-student-period").innerText(),new RegExp(studentPast.fiscal_year+"年度"));
      assert.equal(await page.locator("#fs-student .fs-bar-number").first().innerText(),studentPast.sheets[0].groups.find(g=>g.role==="total").total[1].toLocaleString("ja-JP")+"人");
      await page.locator("#fs-student-breakdown details summary").click();
      assert.equal(await page.locator("#fs-student-breakdown table tbody tr").count(),18);
      const education=JSON.parse(fs.readFileSync(path.join(root,"data/ipa-statistics/fe/education.json"),"utf8"));
      const educationLatest=education.years.at(-1), eduGroups=educationLatest.sheets[0].groups;
      const eduTotal=eduGroups.find(g=>g.role==="total"), eduCategories=eduGroups.filter(g=>g.role==="category");
      assert.equal(eduCategories.length,18);
      assert.deepEqual(eduTotal.total,industryTotals[1].total);
      assert.equal(await page.locator("#fs-education-school").inputValue(),"大学");
      const eduUniversity=eduCategories.filter(g=>g.label.split("(")[0]==="大学");
      assert.equal(eduUniversity.length,4);
      assert.deepEqual(await page.locator("#fs-education .fs-bar-number").allTextContents(),[eduTotal.total,sumStudent(eduUniversity)].map(displayRate));
      assert.deepEqual(await page.locator("#fs-education-breakdown .fs-bar-number").allTextContents(),eduUniversity.map(g=>displayRate(g.total)));
      for(const school of ["大学院","短大","高専","専門学校","高校","小・中学校","その他"]){
        await page.selectOption("#fs-education-school",school);
        const subset=eduCategories.filter(g=>g.label.split("(")[0]===school);
        assert.deepEqual(await page.locator("#fs-education-breakdown .fs-bar-label").allTextContents(),subset.map(g=>g.label));
        assert.deepEqual(await page.locator("#fs-education .fs-bar-number").allTextContents(),[eduTotal.total,sumStudent(subset)].map(displayRate));
      }
      await page.selectOption("#fs-education-school","all");
      assert.equal(await page.locator("#fs-education .fs-bar-row").count(),1);
      assert.equal(await page.locator("#fs-education-breakdown .fs-bar-row").count(),18);
      await page.selectOption("#fs-education-metric","examinees");
      for(const order of ["desc","asc"]){
        await page.selectOption("#fs-education-sort",order);
        assert.deepEqual(await page.locator("#fs-education-breakdown .fs-bar-label").allTextContents(),[...eduCategories].sort((a,b)=>order==="desc"?b.total[1]-a.total[1]:a.total[1]-b.total[1]).map(g=>g.label));
      }
      const eduPast=education.years.at(-2);
      await page.selectOption("#fs-education-year",String(eduPast.fiscal_year));
      assert.match(await page.locator("#fs-education-period").innerText(),new RegExp(eduPast.fiscal_year+"年度"));
      assert.equal(await page.locator("#fs-education .fs-bar-number").first().innerText(),eduPast.sheets[0].groups.find(g=>g.role==="total").total[1].toLocaleString("ja-JP")+"人");
      await page.locator("#fs-education-breakdown details summary").click();
      assert.equal(await page.locator("#fs-education-breakdown table tbody tr").count(),18);
      const company=JSON.parse(fs.readFileSync(path.join(root,"data/ipa-statistics/fe/company-size.json"),"utf8"));
      const coLatest=company.years.at(-1), coGroups=coLatest.sheets[0].groups;
      const coTotal=coGroups.find(g=>g.role==="total"), coCats=coGroups.filter(g=>g.role==="category");
      assert.equal(coCats.length,9);
      assert.deepEqual(coTotal.total,industryTotals[1].total);
      const answered=sumStudent(coCats.filter(g=>g.label!=="無記入"));
      assert.deepEqual(await page.locator("#fs-company .fs-bar-number").allTextContents(),[coTotal.total,answered].map(displayRate));
      assert.deepEqual(await page.locator("#fs-company-breakdown .fs-bar-number").allTextContents(),coCats.map(g=>displayRate(g.total)));
      await page.selectOption("#fs-company-metric","examinees");
      for(const order of ["desc","asc"]){
        await page.selectOption("#fs-company-sort",order);
        assert.deepEqual(await page.locator("#fs-company-breakdown .fs-bar-label").allTextContents(),[...coCats].sort((a,b)=>order==="desc"?b.total[1]-a.total[1]:a.total[1]-b.total[1]).map(g=>g.label));
      }
      const coPast=company.years.at(-2);
      await page.selectOption("#fs-company-year",String(coPast.fiscal_year));
      assert.equal(await page.locator("#fs-company .fs-bar-number").first().innerText(),coPast.sheets[0].groups.find(g=>g.role==="total").total[1].toLocaleString("ja-JP")+"人");
      await page.locator("#fs-company-breakdown details summary").click();
      assert.equal(await page.locator("#fs-company-breakdown table tbody tr").count(),9);
      const regional=JSON.parse(fs.readFileSync(path.join(root,"data/ipa-statistics/fe/industry-prefecture.json"),"utf8"));
      const regionalLatest=regional.years.at(-1);
      assert.equal(await page.locator("#fs-regional-region").isDisabled(),true);
      assert.equal(await page.evaluate(()=>performance.getEntriesByType("resource").some(r=>new URL(r.name).pathname.endsWith("/industry-prefecture.json"))),false);
      await page.locator("#fs-regional-load > summary").click();
      await page.waitForFunction(()=>document.querySelector("#fs-regional-region")?.disabled===false);
      assert.equal(await page.locator("#fs-regional-region option").count(),47);
      assert.equal(await page.locator("#fs-regional-region").inputValue(),"東京都");
      assert.equal(await page.locator("#fs-regional-category").inputValue(),"ソフトウェア業");
      assert.equal(await page.locator("#fs-regional-category option").count(),16);
      const regionalRows=(entry,parent,label)=>entry.sheets.map(s=>({label:s.name,total:s.groups.find(g=>g.role==="category"&&g.parent===parent&&g.label===label).total}));
      const software=regionalRows(regionalLatest,"社会人","ソフトウェア業");
      const tokyoSoftware=software.find(g=>g.label==="東京都");
      assert.deepEqual(sumStudent(software),industryGroups.find(g=>g.label==="ソフトウェア業"&&g.role==="category").total);
      assert.deepEqual(await page.locator("#fs-regional .fs-bar-number").allTextContents(),[sumStudent(software),tokyoSoftware.total].map(displayRate));
      assert.equal(await page.locator("#fs-regional-breakdown .fs-bar-row").count(),47);
      await page.selectOption("#fs-regional-group","学生");
      assert.equal(await page.locator("#fs-regional-category option").count(),8);
      assert.equal(await page.locator("#fs-regional-category").inputValue(),"大学");
      await page.selectOption("#fs-regional-region","愛媛県");
      await page.selectOption("#fs-regional-metric","examinees");
      const universities=regionalRows(regionalLatest,"学生","大学");
      assert.deepEqual(await page.locator("#fs-regional .fs-bar-number").allTextContents(),[sumStudent(universities),universities.find(g=>g.label==="愛媛県").total].map(v=>v[1].toLocaleString("ja-JP")+"人"));
      for(const order of ["desc","asc"]){
        await page.selectOption("#fs-regional-sort",order);
        assert.deepEqual(await page.locator("#fs-regional-breakdown .fs-bar-label").allTextContents(),[...universities].sort((a,b)=>order==="desc"?b.total[1]-a.total[1]:a.total[1]-b.total[1]).map(g=>g.label));
      }
      await page.selectOption("#fs-regional-category","短大");
      await page.selectOption("#fs-regional-metric","rate");
      const colleges=regionalRows(regionalLatest,"学生","短大");
      const zero=colleges.find(g=>g.total[1]===0);
      if(zero){
        await page.selectOption("#fs-regional-region",zero.label);
        assert.equal(await page.locator("#fs-regional .fs-bar-number").last().innerText(),"—");
      }
      const regPast=regional.years.at(-2);
      await page.selectOption("#fs-regional-year",String(regPast.fiscal_year));
      assert.match(await page.locator("#fs-regional-period").innerText(),new RegExp(regPast.fiscal_year+"年度"));
      assert.equal(await page.locator("#fs-regional-category").inputValue(),"短大");
      assert.equal(await page.locator("#fs-regional .fs-bar-number").first().innerText(),displayRate(sumStudent(regionalRows(regPast,"学生","短大"))));
      await page.locator("#fs-regional-breakdown details summary").click();
      assert.equal(await page.locator("#fs-regional-breakdown table tbody tr").count(),47);
      const revision=await page.locator("#fe-statistics").getAttribute("data-revision");
      for(const selector of ['script[src*="/assets/js/fe-statistics.js"]','link[href*="/assets/css/fe-statistics.css"]']){
        const asset=page.locator(selector);
        const url=await asset.getAttribute(selector.startsWith("script")?"src":"href");
        assert.equal(new URL(url,origin).searchParams.get("v"),revision);
      }
      if(revision){
        const requests=await page.evaluate(()=>performance.getEntriesByType("resource").map(r=>r.name));
        for(const name of ["monthly","age","experience","prefecture","industry","occupation","student","education","company-size","industry-prefecture"]){
          assert.ok(requests.some(url=>new URL(url).pathname.endsWith("/"+name+".json")&&new URL(url).searchParams.get("v")===revision),"Missing versioned JSON: "+name);
        }
      }
      const overflow=await page.locator("#fe-statistics").evaluate(e=>e.scrollWidth>e.clientWidth+2);
      assert.equal(overflow,false,"dashboard overflow at "+width);
      assert.deepEqual(errors,[]);
      await context.close();
      console.log("Dashboard passed at "+width+"px");
    }
    // Synthetic past month exists only inside this isolated browser test.
    const score=JSON.parse(fs.readFileSync(path.join(root,"data/ipa-score-distribution/fe/latest.json"),"utf8"));
    const previous=structuredClone(score);
    previous.as_of=data.records.at(-2).month;
    previous.source=score.source.replace(score.as_of.replace("-",""),previous.as_of.replace("-",""));
    previous.bins=previous.bins.map((b,i)=>({...b,a:i===0?b.a+100:b.a,b:i===13?b.b+50:b.b}));
    previous.totals={a:score.totals.a+100,b:score.totals.b+50};
    for(const width of [320,1280]){
      const comparison=await browser.newContext({viewport:{width,height:900},serviceWorkers:"block"});
      await comparison.route("**/*",route=>route.request().url().startsWith(origin+"/")?route.continue():route.abort());
      await comparison.route("**/data/ipa-score-distribution/fe/history.json*",route=>route.fulfill({json:{schema_version:1,exam:"FE",months:[previous,score]}}));
      const p=await comparison.newPage();
      await p.goto(origin+"/fe/statistics/");
      const chart=p.locator("#fs-score-history-chart");
      await chart.locator(".fs-score-history-pair").first().waitFor();
      assert.equal(await chart.locator(".fs-score-history-pair").count(),28);
      assert.equal(await p.locator("#fs-score-history-first").inputValue(),previous.as_of);
      assert.equal(await p.locator("#fs-score-history-second").inputValue(),score.as_of);
      assert.equal(await p.locator("#fs-score-history-metric").inputValue(),"share");
      const ratio=(d,i,k)=>d.totals[k]?(100*d.bins[i][k]/d.totals[k]).toFixed(1)+"%":"—";
      assert.deepEqual(await chart.locator(".fs-bar-number").allTextContents(),score.bins.flatMap((_,i)=>[previous,score].map(d=>ratio(d,i,"a"))));
      await chart.locator("summary").click();
      await p.selectOption("#fs-score-history-subject","b");
      assert.deepEqual(await chart.locator(".fs-bar-number").allTextContents(),score.bins.flatMap((_,i)=>[previous,score].map(d=>ratio(d,i,"b"))));
      await p.selectOption("#fs-score-history-metric","count");
      assert.deepEqual(await chart.locator(".fs-bar-number").allTextContents(),score.bins.flatMap((_,i)=>[previous,score].map(d=>d.bins[i].b.toLocaleString("ja-JP")+"人")));
      const max=Math.max(1,...[previous,score].flatMap(d=>d.bins.map(b=>b.b)));
      const widths=await chart.locator(".fs-bar-fill").evaluateAll(ns=>ns.map(n=>parseFloat(n.style.width)));
      widths.forEach((v,i)=>assert.ok(Math.abs(v-100*[previous,score][i%2].bins[Math.floor(i/2)].b/max)<0.001));
      assert.equal(await chart.locator("details").evaluate(e=>e.open),true);
      assert.equal(await chart.locator("tbody tr").count(),14);
      assert.equal(await p.locator("#fs-score-history").evaluate(e=>e.scrollWidth>e.clientWidth+2),false);
      await comparison.close();
      console.log("Score history comparison passed at "+width+"px");
    }
    const context=await browser.newContext({javaScriptEnabled:false,serviceWorkers:"block"});
    await context.route("**/*",route=>route.request().url().startsWith(origin+"/")?route.continue():route.abort());
    const page=await context.newPage();
    await page.goto(origin+"/fe/statistics/");
    assert.match(await page.locator("body").innerText(),/年度別の基本統計/);
    assert.equal(await page.getByRole("link",{name:/IPA 統計情報/}).count(),1);
    await context.close();
  }finally{await browser.close();server.close();}
})().catch(e=>{console.error(e);server.close();process.exitCode=1;});
