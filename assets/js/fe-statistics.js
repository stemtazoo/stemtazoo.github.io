(() => {
  "use strict";
  const root = document.getElementById("fe-statistics");
  if (!root) return;
  const $ = id => document.getElementById("fs-" + id);
  const el = (tag, text, cls) => {
    const node = document.createElement(tag);
    if (text != null) node.textContent = text;
    if (cls) node.className = cls;
    return node;
  };
  const fmt = n => n.toLocaleString("ja-JP");
  const fields = ["applicants", "examinees", "passed"];
  const names = {applicants:"応募者数", examinees:"受験者数", passed:"合格者数", rate:"合格率"};
  const sum = rows => rows.reduce((a,v) => a.map((n,i) => n+v[i]), [0,0,0]);
  const vector = r => fields.map(k => r[k]);
  const rate = v => v[1] ? 100*v[2]/v[1] : null;
  const value = (v,k) => k === "rate" ? rate(v) : v[fields.indexOf(k)];
  const format = (v,k) => v == null ? "—" : k === "rate" ? v.toFixed(1)+"%" : fmt(v)+"人";
  const month = m => Number(m.slice(5))+"月";
  const dateLabel = m => m.slice(0,4)+"年"+month(m);
  const period = ms => ms.length === 12 ? "4月〜翌年3月（通年）" : "4〜"+month(ms[ms.length-1])+"（年度途中）";
  const periodShort = ms => ms.length === 12 ? "通年" : "4〜"+month(ms[ms.length-1]);
  const get = async name => {
    const url = root.dataset.source+name+".json";
    const revision = root.dataset.revision;
    const res = await fetch(url+(revision?"?v="+encodeURIComponent(revision):""));
    if (!res.ok) throw new Error(name+": "+res.status);
    const d = await res.json();
    if (d.schema_version !== 1 || d.exam !== (root.dataset.exam || "FE")) throw new Error("Unsupported data");
    return d;
  };
  function options(select, years) {
    select.replaceChildren(...years.map(y => {
      const option = el("option",y+"年度"); option.value = y; return option;
    }));
    select.value = years[years.length-1]; select.disabled = false;
  }
  function table(headers, rows, caption) {
    const detail = el("details");
    detail.append(el("summary","数値を表で確認する"));
    const wrap = el("div",null,"fs-table-wrap");
    wrap.tabIndex = 0; wrap.setAttribute("role","region"); wrap.setAttribute("aria-label",caption);
    const t = el("table"); t.append(el("caption",caption));
    const head = el("thead"), tr = el("tr");
    headers.forEach(h => { const c=el("th",h); c.scope="col"; tr.append(c); });
    head.append(tr); t.append(head);
    const body=el("tbody");
    rows.forEach(r => {
      const tr=el("tr");
      r.forEach((v,i) => { const c=el(i?"td":"th",v); if(!i)c.scope="row"; tr.append(c); });
      body.append(tr);
    });
    t.append(body); wrap.append(t); detail.append(wrap); return detail;
  }
  function bars(target, rows, metric, caption) {
    const chart=el("div",null,"fs-bars");
    chart.setAttribute("role","list"); chart.setAttribute("aria-label",caption);
    const max=metric==="rate"?100:Math.max(1,...rows.map(r=>value(r.v,metric)||0));
    rows.forEach(r => {
      const v=value(r.v,metric), item=el("div",null,"fs-bar-row");
      item.setAttribute("role","listitem");
      const header=el("div",null,"fs-bar-header");
      header.append(el("span",r.label,"fs-bar-label"),
        el("span",format(v,metric),"fs-bar-number"));
      item.append(header);
      const track=el("div",null,"fs-bar-track"), fill=el("span",null,"fs-bar-fill"+(r.current?" fs-current":""));
      track.setAttribute("aria-hidden","true"); fill.style.width=(v==null?0:100*v/max)+"%";
      track.append(fill); item.append(track);
      if(metric==="rate") item.append(el("div","受験 "+fmt(r.v[1])+"人 / 合格 "+fmt(r.v[2])+"人"+(r.v[1]>0&&r.v[1]<30?"（少人数）":""),"fs-note"));
      chart.append(item);
    });
    target.replaceChildren(chart,table(["区分","応募者数","受験者数","合格者数","合格率"],
      rows.map(r=>[r.label,...r.v.map(fmt),format(rate(r.v),"rate")]),caption));
  }
  const ns="http://www.w3.org/2000/svg";
  function svgNode(tag,attrs={},text) {
    const node=document.createElementNS(ns,tag);
    Object.entries(attrs).forEach(([k,v])=>node.setAttribute(k,v));
    if(text!=null)node.textContent=text;
    return node;
  }
  function graph(target,series,labels,metric,caption,barMode=false) {
    const w=340,h=220,left=48,right=12,top=24,bottom=42;
    const pw=w-left-right,ph=h-top-bottom;
    const maxV=Math.max(1,...series.flatMap(s=>s.values.filter(v=>v!=null)));
    const step=10**Math.floor(Math.log10(maxV));
    const max=metric==="rate"?100:Math.ceil(maxV/step)*step;
    const x=i=>left+pw*(i+.5)/labels.length, y=v=>top+ph*(1-v/max);
    const svg=svgNode("svg",{viewBox:"0 0 "+w+" "+h,class:"fs-chart",role:"img","aria-label":caption+"。詳細な数値は表で確認できます。"});
    for(let i=0;i<=4;i++){
      const v=max*i/4, yy=y(v);
      svg.append(svgNode("line",{x1:left,x2:w-right,y1:yy,y2:yy,class:"fs-gridline"}),
        svgNode("text",{x:left-5,y:yy+4,"text-anchor":"end",class:"fs-axis"},metric==="rate"?v+"%":fmt(Math.round(v))));
    }
    labels.forEach((label,i)=>svg.append(svgNode("text",{x:x(i),y:h-bottom+16,"text-anchor":"middle",class:"fs-axis",...(barMode?{}:{"font-size":"9","style":"font-size:9px"})},label)));
    series.forEach(s=>{
      if(barMode){
        s.values.forEach((v,i)=>{
          if(v==null)return;
          const bw=Math.min(42,pw/labels.length*.55);
          svg.append(svgNode("rect",{x:x(i)-bw/2,y:y(v),width:bw,height:Math.max(0,top+ph-y(v)),rx:2,class:s.classes[i]}),
            svgNode("text",{x:x(i),y:y(v)-6,"text-anchor":"middle",class:"fs-value"},format(v,metric)));
        });
      }else{
        let path="",open=false;
        s.values.forEach((v,i)=>{
          if(v==null){open=false;return;}
          path+=(open?" L":" M")+x(i)+" "+y(v);open=true;
        });
        svg.append(svgNode("path",{d:path,class:"fs-line "+s.cls,...(s.color?{stroke:s.color,"stroke-dasharray":s.dash}:{}),"data-year":s.label}));
        s.values.forEach((v,i)=>{
          if(v!=null)svg.append(svgNode("circle",{cx:x(i),cy:y(v),r:2.8,class:s.cls,...(s.color?{fill:s.color,stroke:s.color}:{}),"data-year":s.label}));
        });
      }
    });
    target.replaceChildren(svg);
    if(!barMode){
      const legend=el("div",null,"fs-legend");
      series.forEach(s=>{const item=el("span",null,"fs-legend-item"); const line=el("span",null,"fs-year-swatch");line.style.color=s.color;line.style.borderTopStyle=s.dash==="none"?"solid":s.dash==="2 3"?"dotted":"dashed";line.setAttribute("aria-hidden","true");item.append(line,el("span",s.label));legend.append(item);});
      target.append(legend);
    }
  }
  function latest(data) {
    const r=data.records[data.records.length-1], v=vector(r);
    $("latest-period").textContent=dateLabel(r.month)+"の実績（全体）";
    fields.concat("rate").forEach(k=>{
      const box=el("div",null,"fs-kpi");
      box.append(el("dt",names[k]),el("dd",format(value(v,k),k)));
      $("kpis").append(box);
    });
    const prev=data.records.find(p=>p.month===(Number(r.month.slice(0,4))-1)+r.month.slice(4));
    if(prev&&rate(v)!=null&&rate(vector(prev))!=null){
      const diff=rate(v)-rate(vector(prev));
      $("latest-comparison").textContent="前年同月の合格率 "+format(rate(vector(prev)),"rate")+"（"+(diff>=0?"+":"")+diff.toFixed(1)+"ポイント）";
    }
    $("status").textContent="データ対象：2023年4月〜"+dateLabel(r.month)+"（IPA公表資料を加工）";
  }
  function trends(data) {
    const by=new Map();
    data.records.forEach(r=>{if(!by.has(r.fiscal_year))by.set(r.fiscal_year,[]);by.get(r.fiscal_year).push(r);});
    const years=[...by.keys()], last=years[years.length-1];
    const annual=years.map(y=>({year:y,months:by.get(y).map(r=>r.month),v:sum(by.get(y).map(vector))}));
    graph($("annual"),[{values:annual.map(r=>rate(r.v)),classes:annual.map(r=>r.year===last&&r.months.length<12?"fs-current":"fs-past")}],years.map(String),"rate","年度別合格率",true);
    $("annual").append(el("p",annual.map(r=>r.year+"年度："+periodShort(r.months)).join(" ／ "),"fs-note"),
      table(["年度","期間","受験者数","合格者数","合格率"],annual.map(r=>[r.year+"年度",periodShort(r.months),fmt(r.v[1]),fmt(r.v[2]),format(rate(r.v),"rate")]),"年度別合格率"));
    const palette = ["#8054a0","#a35d10","#245e99","#087b73","#a23d61","#52647a"];
    const dashes = ["2 3","8 3","5 3","none","8 3 2 3","3 2 1 2"];
    const styleFor = y => {
      const i=(y-years[0])%palette.length;
      return {color:palette[i],dash:dashes[i]};
    };
    const selected=new Set(years);
    const checks=new Map();
    years.forEach(y=>{
      const label=el("label",null,"fs-year-option");
      const check=el("input"); check.type="checkbox"; check.value=y; check.checked=true;
      const swatch=el("span",null,"fs-year-swatch");
      const st=styleFor(y);
      swatch.style.color=st.color;
      swatch.style.borderTopStyle=st.dash==="none"?"solid":st.dash==="2 3"?"dotted":"dashed";
      swatch.setAttribute("aria-hidden","true");
      label.append(check,swatch,el("span",y+"年度"));
      $("year-options").append(label); checks.set(y,check);
      check.addEventListener("change",()=>{
        if(check.checked) selected.add(y);
        else if(selected.size>1) selected.delete(y);
        else check.checked=true;
        render();
      });
    });
    $("years").disabled=false; $("metric").disabled=false;
    const labels=Array.from({length:12},(_,i)=>((i+3)%12+1)+"月");
    const render=()=>{
      const ys=years.filter(y=>selected.has(y)), k=$("metric").value;
      checks.forEach((check,y)=>{check.checked=selected.has(y);check.disabled=selected.size===1&&check.checked;});
      const series=ys.map(y=>({
        label:y+"年度",...styleFor(y),cls:"fs-year-series",
        values:labels.map((_,i)=>by.get(y)[i]?value(vector(by.get(y)[i]),k):null)
      }));
      graph($("monthly"),series,labels,k,names[k]+"の月別推移");
      const common=Math.min(...ys.map(y=>by.get(y).length));
      const totals=ys.map(y=>({year:y,v:sum(by.get(y).slice(0,common).map(vector))}));
      $("period-comparison").textContent="共通集計期間：4月〜"+(common===12?"翌年3月":labels[common-1])+"（"+common+"か月）";
      const summary=el("div",null,"fs-year-totals");
      totals.forEach(r=>{
        const item=el("div",null,"fs-year-total");
        item.append(el("span",r.year+"年度"),el("strong",format(value(r.v,k),k)));
        item.style.borderLeftColor=styleFor(r.year).color; summary.append(item);
      });
      $("monthly").append(summary,table(["月",...ys.map(y=>y+"年度")],
        labels.map((m,i)=>[m,...ys.map(y=>by.get(y)[i]?format(value(vector(by.get(y)[i]),k),k):"—")]),"月別"+names[k]));
    };
    const choose=ys=>{selected.clear();ys.forEach(y=>selected.add(y));render();};
    $("all-years").addEventListener("click",()=>choose(years));
    $("recent-years").addEventListener("click",()=>choose(years.slice(-2)));
    $("metric").addEventListener("change",render);render();
  }
  function ageRows(groups,mode) {
    if(mode==="single")return groups.map(g=>({label:g.label.replace("才","歳"),v:g.total}));
    const bins=new Map();
    groups.forEach(g=>{
      const a=Number.parseInt(g.label,10);
      if(!Number.isFinite(a))throw new Error("Unknown age group: "+g.label);
      const label=a<20?"19歳以下":a>=70?"70歳以上":Math.floor(a/10)*10+"代";
      const v=bins.get(label)||[0,0,0]; bins.set(label,sum([v,g.total]));
    });
    return [...bins].map(([label,v])=>({label,v}));
  }
  function attributes(data,id,isAge) {
    options($(id+"-year"),data.years.map(y=>y.fiscal_year));
    $(id+"-metric").disabled=false; if(isAge)$("age-mode").disabled=false;
    const render=()=>{
      const y=data.years.find(y=>y.fiscal_year===Number($(id+"-year").value));
      const groups=y.sheets[0].groups.filter(g=>g.role==="category");
      const rows=isAge?ageRows(groups,$("age-mode").value):groups.map(g=>({label:g.label,v:g.total}));
      $(id+"-period").textContent=y.fiscal_year+"年度 "+period(y.months)+" ／ "+(isAge?"全体":"社会人");
      bars($(id),rows,$(id+"-metric").value,isAge?"年齢別統計":"経験年数別統計");
    };
    [id+"-year",id+"-metric",...(isAge?["age-mode"]:[])].forEach(k=>$(k).addEventListener("change",render));render();
  }
  function prefectures(data) {
    const year=$("pref-year"), region=$("pref-region"), metric=$("pref-metric"), sort=$("pref-sort");
    options(year,data.years.map(y=>y.fiscal_year));
    const entry=()=>data.years.find(y=>y.fiscal_year===Number(year.value));
    const categories=y=>y.sheets[0].groups.filter(g=>g.role==="category");
    function regions() {
      const previous=region.value;
      const labels=categories(entry()).map(g=>g.label);
      region.replaceChildren(...labels.map(label=>{
        const option=el("option",label);option.value=label;return option;
      }));
      region.value=labels.includes(previous)?previous:labels.includes("東京都")?"東京都":labels[0];
    }
    const render=()=>{
      const y=entry(), k=metric.value, groups=categories(y);
      const national=y.sheets[0].groups.find(g=>g.role==="total");
      const local=groups.find(g=>g.label===region.value);
      $("pref-period").textContent=y.fiscal_year+"年度 "+period(y.months)+" ／ 全体";
      bars($("pref"),[
        {label:"全国",v:national.total},
        {label:local.label,v:local.total,current:true}
      ],k,"全国と"+local.label+"の比較");
      if(k==="rate"&&rate(local.total)!=null&&rate(national.total)!=null){
        const diff=rate(local.total)-rate(national.total);
        const rounded=Number(diff.toFixed(1));
        $("pref").append(el("p",local.label+"と全国の合格率の差："+(rounded>0?"+":"")+rounded.toFixed(1)+"ポイント","fs-note"));
      }
      const rows=groups.map(g=>({label:g.label,v:g.total,current:g.label===local.label}));
      if(sort.value!=="source"){
        rows.sort((a,b)=>{
          const av=value(a.v,k),bv=value(b.v,k);
          if(av==null)return bv==null?0:1;
          if(bv==null)return -1;
          return sort.value==="desc"?bv-av:av-bv;
        });
      }
      bars($("pref-list"),rows,k,"都道府県別"+names[k]);
    };
    regions();
    [region,metric,sort].forEach(control=>{control.disabled=false;control.addEventListener("change",render);});
    year.addEventListener("change",()=>{regions();render();});
    render();
  }
  function industries(data) {
    const year=$("industry-year"), metric=$("industry-metric");
    const group=$("industry-group"), sort=$("industry-sort");
    options(year,data.years.map(y=>y.fiscal_year));
    const render=()=>{
      const y=data.years.find(y=>y.fiscal_year===Number(year.value));
      const k=metric.value, groups=y.sheets[0].groups;
      const national=groups.find(g=>g.role==="total");
      const subtotals=["社会人","学生"].map(parent=>{
        const g=groups.find(g=>g.role==="subtotal"&&g.parent===parent);
        return {label:parent,v:g.total,current:parent===group.value};
      });
      $("industry-period").textContent=y.fiscal_year+"年度 "+period(y.months)+" ／ 全体";
      bars($("industry"),[{label:"全国",v:national.total},...subtotals],k,"社会人・学生と全国の比較");
      const rows=groups.filter(g=>g.role==="category"&&g.parent===group.value)
        .map(g=>({label:g.label,v:g.total,current:group.value==="学生"}));
      if(sort.value!=="source")rows.sort((a,b)=>{
        const av=value(a.v,k),bv=value(b.v,k);
        if(av==null)return bv==null?0:1;
        if(bv==null)return -1;
        return sort.value==="desc"?bv-av:av-bv;
      });
      bars($("industry-breakdown"),rows,k,group.value+"の勤務先・学校別"+names[k]);
    };
    [year,metric,group,sort].forEach(control=>{
      control.disabled=false;control.addEventListener("change",render);
    });
    render();
  }
  function occupations(data) {
    const year=$("occ-year"), metric=$("occ-metric"), group=$("occ-group"), sort=$("occ-sort");
    options(year,data.years.map(y=>y.fiscal_year));
    const labels={34:"システム関連業務（第1小計）",61:"その他の業務（第2小計）"};
    const render=()=>{
      const y=data.years.find(y=>y.fiscal_year===Number(year.value)), k=metric.value;
      const groups=y.sheets[0].groups;
      const total=groups.find(g=>g.role==="total");
      const subtotals=[34,61].map(row=>{
        const g=groups.find(g=>g.role==="subtotal"&&g.source_row===row);
        if(!g)throw new Error("Missing occupation subtotal "+row);
        return {label:labels[row],v:g.total,current:group.value===String(row)};
      });
      $("occ-period").textContent=y.fiscal_year+"年度 "+period(y.months)+" ／ 社会人";
      bars($("occ"),[{label:"社会人全体",v:total.total},...subtotals],k,"社会人の業務区分比較");
      const rows=groups.filter(g=>g.role==="category"&&(group.value==="all"||g.parent==="小計（行"+group.value+"）"))
        .map(g=>({label:g.label,v:g.total,current:g.parent==="小計（行61）"}));
      if(sort.value!=="source")rows.sort((a,b)=>{
        const av=value(a.v,k),bv=value(b.v,k);
        if(av==null)return bv==null?0:1;
        if(bv==null)return -1;
        return sort.value==="desc"?bv-av:av-bv;
      });
      bars($("occ-breakdown"),rows,k,"業務別"+names[k]);
    };
    [year,metric,group,sort].forEach(control=>{control.disabled=false;control.addEventListener("change",render);});
    render();
  }
  function schoolBackground(data,id,population) {
    const year=$(id+"-year"), school=$(id+"-school"), metric=$(id+"-metric"), sort=$(id+"-sort");
    options(year,data.years.map(y=>y.fiscal_year));
    const render=()=>{
      const y=data.years.find(y=>y.fiscal_year===Number(year.value)), k=metric.value;
      const groups=y.sheets[0].groups, total=groups.find(g=>g.role==="total");
      const categories=groups.filter(g=>g.role==="category");
      const chosen=categories.filter(g=>school.value==="all"||g.label.split("(")[0]===school.value);
      $(id+"-period").textContent=y.fiscal_year+"年度 "+period(y.months)+" ／ "+population;
      const summary=[{label:population+"全体",v:total.total}];
      if(school.value!=="all")summary.push({label:school.value,v:sum(chosen.map(g=>g.total)),current:true});
      bars($(id),summary,k,population+"全体と選択学校の比較");
      const rows=chosen.map(g=>({label:g.label,v:g.total}));
      if(sort.value!=="source")rows.sort((a,b)=>{
        const av=value(a.v,k),bv=value(b.v,k);
        if(av==null)return bv==null?0:1;
        if(bv==null)return -1;
        return sort.value==="desc"?bv-av:av-bv;
      });
      bars($(id+"-breakdown"),rows,k,(id==="student"?"在学中の学校・専攻別":"最終学歴・専攻別")+names[k]);
    };
    [year,school,metric,sort].forEach(control=>{control.disabled=false;control.addEventListener("change",render);});
    render();
  }
  function companySizes(data) {
    const year=$("company-year"), metric=$("company-metric"), sort=$("company-sort");
    options(year,data.years.map(y=>y.fiscal_year));
    const render=()=>{
      const y=data.years.find(y=>y.fiscal_year===Number(year.value)), k=metric.value;
      const groups=y.sheets[0].groups, total=groups.find(g=>g.role==="total");
      const categories=groups.filter(g=>g.role==="category");
      const missing=categories.find(g=>g.label==="無記入");
      const answered=sum(categories.filter(g=>g.label!=="無記入").map(g=>g.total));
      $("company-period").textContent=y.fiscal_year+"年度 "+period(y.months)+" ／ 社会人";
      bars($("company"),[{label:"社会人全体",v:total.total},{label:"従業員数の回答あり",v:answered,current:true}],k,"社会人全体と回答ありの比較");
      if(missing&&total.total[1])$("company").append(el("p","受験者の無記入割合："+(100*missing.total[1]/total.total[1]).toFixed(1)+"%","fs-note"));
      const rows=categories.map(g=>({label:g.label,v:g.total,current:g.label==="無記入"}));
      if(sort.value!=="source")rows.sort((a,b)=>{
        const av=value(a.v,k),bv=value(b.v,k);
        if(av==null)return bv==null?0:1;
        if(bv==null)return -1;
        return sort.value==="desc"?bv-av:av-bv;
      });
      bars($("company-breakdown"),rows,k,"従業員数別"+names[k]);
    };
    [year,metric,sort].forEach(control=>{control.disabled=false;control.addEventListener("change",render);});
    render();
  }
  function regionalIndustries(data) {
    const year=$("regional-year"), region=$("regional-region"), group=$("regional-group");
    const category=$("regional-category"), metric=$("regional-metric"), sort=$("regional-sort");
    options(year,data.years.map(y=>y.fiscal_year));
    const entry=()=>data.years.find(y=>y.fiscal_year===Number(year.value));
    function fill(select,labels,fallback) {
      const previous=select.value;
      select.replaceChildren(...labels.map(label=>{const o=el("option",label);o.value=label;return o;}));
      select.value=labels.includes(previous)?previous:labels.includes(fallback)?fallback:labels[0];
    }
    function refreshRegions(){fill(region,entry().sheets.map(s=>s.name),"東京都");}
    function refreshCategories(){
      const groups=entry().sheets[0].groups;
      fill(category,groups.filter(g=>g.role==="category"&&g.parent===group.value).map(g=>g.label),group.value==="社会人"?"ソフトウェア業":"大学");
    }
    const render=()=>{
      const y=entry(),k=metric.value;
      const rows=y.sheets.map(s=>{
        const g=s.groups.find(g=>g.role==="category"&&g.parent===group.value&&g.label===category.value);
        if(!g)throw new Error("Missing regional category: "+s.name);
        return {label:s.name,v:g.total,current:s.name===region.value};
      });
      const national=sum(rows.map(r=>r.v)), local=rows.find(r=>r.label===region.value);
      $("regional-period").textContent=y.fiscal_year+"年度 "+period(y.months)+" ／ "+group.value+" ／ "+category.value;
      bars($("regional"),[{label:"全国",v:national},local],k,"全国と"+local.label+"の勤務先別比較");
      if(k==="rate"&&rate(local.v)!=null&&rate(national)!=null){
        const diff=Number((rate(local.v)-rate(national)).toFixed(1));
        $("regional").append(el("p",local.label+"と全国の合格率の差："+(diff>0?"+":"")+diff.toFixed(1)+"ポイント","fs-note"));
      }
      if(sort.value!=="source")rows.sort((a,b)=>{
        const av=value(a.v,k),bv=value(b.v,k);
        if(av==null)return bv==null?0:1;
        if(bv==null)return -1;
        return sort.value==="desc"?bv-av:av-bv;
      });
      bars($("regional-breakdown"),rows,k,"都道府県別・"+category.value+"の"+names[k]);
    };
    refreshRegions();refreshCategories();
    year.addEventListener("change",()=>{refreshRegions();refreshCategories();render();});
    group.addEventListener("change",()=>{refreshCategories();render();});
    [region,category,metric,sort].forEach(control=>control.addEventListener("change",render));
    render();
    [year,region,group,category,metric,sort].forEach(control=>{control.disabled=false;});
  }
  function setupRegionalIndustries(){
    const details=$("regional-load"), status=$("regional-status"), retry=$("regional-retry");
    let loading=false,loaded=false;
    const load=async()=>{
      if(loading||loaded||!details.open)return;
      loading=true;retry.hidden=true;status.textContent="詳細データを読み込んでいます。";
      try{
        const data=await get("industry-prefecture");
        regionalIndustries(data);loaded=true;
        status.textContent="詳細データの読み込みが完了しました。";
      }catch(e){
        status.textContent="詳細データを読み込めませんでした。再読み込みしてください。";
        retry.hidden=false;console.error(e);
      }finally{loading=false;}
    };
    details.addEventListener("toggle",load);retry.addEventListener("click",load);load();
  }
  const failure=(target,error)=>{
    target.replaceChildren(el("p","統計データの読み込みに失敗しました。公式資料をご確認ください。","fs-note"));
    console.error(error);
  };
  const scoreExam=root.dataset.exam==="SG"?"SG":"FE";
  const scoreKeys=scoreExam==="SG"?["ab"]:["a","b"];
  const scoreSubjectLabel=k=>k==="ab"?"科目A・B試験":"科目"+k.toUpperCase()+"試験";
  const scoreSourceValid=d=>{
    const url=new URL(d.source);
    return url.origin==="https://www.ipa.go.jp"&&url.pathname.startsWith("/shiken/reports/")&&
      !url.search&&!url.hash&&url.pathname.endsWith("/"+d.as_of.replace("-","")+"_"+scoreExam.toLowerCase()+"_hyoukaten_bunpu.pdf");
  };
  async function scoreDistribution(monthly) {
    const block=$("score-distribution"), status=$("score-period"), target=$("score-chart");
    try {
      const revision=root.dataset.revision;
      const res=await fetch(block.dataset.source+(revision?"?v="+encodeURIComponent(revision):""));
      if(!res.ok)throw new Error("Missing score distribution");
      const d=await res.json();
      const expected=[[0,299],...Array.from({length:12},(_,i)=>[300+i*50,349+i*50]),[900,1000]];
      if(d.schema_version!==1||d.exam!==scoreExam||!Array.isArray(d.bins)||d.bins.length!==expected.length||
        !d.bins.every((r,i)=>r.min===expected[i][0]&&r.max===expected[i][1]&&scoreKeys.every(k=>Number.isSafeInteger(r[k])&&r[k]>=0))||
        !scoreKeys.every(k=>d.bins.reduce((n,r)=>n+r[k],0)===d.totals[k]))
        throw new Error("Invalid score distribution");
      if(d.as_of!==monthly.as_of){
        status.textContent="最新月の評価点分布は未取得です。公式資料をご確認ください。";
        return;
      }
      const source=new URL(d.source);
      if(!scoreSourceValid(d))throw new Error("Invalid source");
      $("score-source").href=source.href;
      const render=()=>{
        const subject=$("score-subject"), keys=!subject||subject.value==="both"?scoreKeys:[subject.value];
        status.textContent=dateLabel(d.as_of)+"分 ／ "+keys.map(k=>(k==="ab"?"科目A・B":"科目"+k.toUpperCase())+" "+fmt(d.totals[k])+"人").join("・");
        const share=$("score-metric").value==="share";
        const val=(r,k)=>share?(d.totals[k]>0?100*r[k]/d.totals[k]:null):r[k];
        const label=v=>v===null?"—":share?v.toFixed(1)+"%":fmt(v)+"人";
        const max=Math.max(1,...d.bins.flatMap(r=>scoreKeys.map(k=>val(r,k)??0)));
        const chart=el("div",null,"fs-score-bars");
        chart.setAttribute("role","list");chart.setAttribute("aria-label","評価点帯別の"+(share?"構成比":"人数"));
        d.bins.forEach(r=>{
          const item=el("div",null,"fs-score-bin");
          item.setAttribute("role","listitem");
          item.append(el("div",fmt(r.min)+"〜"+fmt(r.max)+"点","fs-bar-label"));
          for(const k of keys){
            const row=el("div",null,"fs-score-pair");
            row.append(el("span",k==="ab"?"総合":k.toUpperCase(),"fs-score-letter"));
            const track=el("div",null,"fs-bar-track"),fill=el("span",null,"fs-bar-fill"+(k==="b"?" fs-current":""));
            track.setAttribute("aria-hidden","true");fill.style.width=(100*(val(r,k)??0)/max)+"%";
            track.append(fill);row.append(track,el("span",label(val(r,k)),"fs-bar-number"));
            item.append(row);
          }
          chart.append(item);
        });
        const wasOpen=target.querySelector("details")?.open===true;
        const scoreTable=table(["評価点",...keys.map(scoreSubjectLabel)],[...d.bins.map(r=>[fmt(r.min)+"〜"+fmt(r.max),...keys.map(k=>share?label(val(r,k)):fmt(r[k]))]),["合計",...keys.map(k=>share?(d.totals[k]>0?"100.0%":"—"):fmt(d.totals[k]))]],(scoreExam==="SG"?"評価点分布（":"科目別評価点分布（")+(share?"構成比":"人数")+"）");
        scoreTable.open=wasOpen;
        target.replaceChildren(chart,scoreTable);
      };
      $("score-subject")?.addEventListener("change",render);
      $("score-metric").addEventListener("change",render);
      render();
      if($("score-subject"))$("score-subject").disabled=false;
      $("score-metric").disabled=false;
    }catch(e){
      status.textContent="評価点分布を表示できません。公式資料をご確認ください。";
    }
  }
  async function scoreHistory(monthly) {
    const block=$("score-history"),status=$("score-history-status"),controls=$("score-history-controls"),target=$("score-history-chart");
    try {
      const revision=root.dataset.revision;
      const res=await fetch(block.dataset.source+(revision?"?v="+encodeURIComponent(revision):""));
      if(!res.ok)throw new Error("Missing score history");
      const h=await res.json(), expected=[[0,299],...Array.from({length:12},(_,i)=>[300+i*50,349+i*50]),[900,1000]];
      const known=new Set(monthly.records.map(r=>r.month));
      if(h.schema_version!==1||h.exam!==scoreExam||!Array.isArray(h.months)||!h.months.length||
        !h.months.every((d,i)=>d.schema_version===1&&d.exam===scoreExam&&known.has(d.as_of)&&
          (!i||h.months[i-1].as_of<d.as_of)&&Array.isArray(d.bins)&&d.bins.length===expected.length&&
          d.bins.every((r,j)=>r.min===expected[j][0]&&r.max===expected[j][1]&&scoreKeys.every(k=>Number.isSafeInteger(r[k])&&r[k]>=0))&&
          scoreKeys.every(k=>Number.isSafeInteger(d.totals[k])&&d.bins.reduce((n,r)=>n+r[k],0)===d.totals[k])&&
          scoreSourceValid(d))||
        h.months.at(-1).as_of!==monthly.as_of)throw new Error("Invalid score history");
      status.textContent="保存済み："+h.months.length+"か月（"+dateLabel(h.months[0].as_of)+"〜"+dateLabel(h.months.at(-1).as_of)+"）。";
      if(h.months.length<2){
        status.textContent+=" 2か月以上のデータがそろうと比較できます。";
        return;
      }
      const first=$("score-history-first"),second=$("score-history-second"),subject=$("score-history-subject"),metric=$("score-history-metric");
      const byMonth=new Map(h.months.map(d=>[d.as_of,d]));
      for(const select of [first,second]){
        select.replaceChildren(...h.months.map(d=>{const o=el("option",dateLabel(d.as_of));o.value=d.as_of;return o;}));
      }
      first.value=h.months.at(-2).as_of;second.value=h.months.at(-1).as_of;
      const render=changed=>{
        if(first.value===second.value){
          const other=h.months.find(d=>d.as_of!==first.value).as_of;
          (changed===first?second:first).value=other;
        }
        for(const o of first.options)o.disabled=o.value===second.value;
        for(const o of second.options)o.disabled=o.value===first.value;
        const ds=[byMonth.get(first.value),byMonth.get(second.value)],k=subject?.value??"ab",share=metric.value==="share";
        const val=(d,r)=>share?(d.totals[k]?100*r[k]/d.totals[k]:null):r[k];
        const label=v=>v===null?"—":share?v.toFixed(1)+"%":fmt(v)+"人";
        const max=share?Math.max(1,...ds.flatMap(d=>d.bins.map(r=>val(d,r)??0))):Math.max(1,...ds.flatMap(d=>d.bins.map(r=>r[k])));
        const legend=el("div",null,"fs-legend");
        ds.forEach((d,i)=>{
          const item=el("span",null,"fs-legend-item"),swatch=el("span",null,"fs-year-swatch");
          swatch.style.color=i?"#087b73":"#245e99";swatch.setAttribute("aria-hidden","true");
          const a=el("a",dateLabel(d.as_of)+"（"+fmt(d.totals[k])+"人）");a.href=d.source;
          item.append(swatch,a);legend.append(item);
        });
        const chart=el("div",null,"fs-score-bars");
        chart.setAttribute("role","list");chart.setAttribute("aria-label",scoreSubjectLabel(k)+"の月別評価点分布");
        expected.forEach(([lo,hi],i)=>{
          const item=el("div",null,"fs-score-bin");item.setAttribute("role","listitem");
          item.append(el("div",fmt(lo)+"〜"+fmt(hi)+"点","fs-bar-label"));
          ds.forEach((d,j)=>{
            const row=el("div",null,"fs-score-history-pair"),track=el("div",null,"fs-bar-track"),fill=el("span",null,"fs-bar-fill"+(j?" fs-current":""));
            track.setAttribute("aria-hidden","true");fill.style.width=100*(val(d,d.bins[i])??0)/max+"%";track.append(fill);
            row.append(el("span",dateLabel(d.as_of)),track,el("span",label(val(d,d.bins[i])),"fs-bar-number"));item.append(row);
          });chart.append(item);
        });
        const threshold=el("p",ds.map(d=>dateLabel(d.as_of)+"：600点以上 "+(d.totals[k]?(100*d.bins.filter(r=>r.min>=600).reduce((n,r)=>n+r[k],0)/d.totals[k]).toFixed(1)+"%":"—")).join(" ／ "),"fs-note");
        const detail=table(["評価点",...ds.map(d=>dateLabel(d.as_of))],expected.map(([lo,hi],i)=>[fmt(lo)+"〜"+fmt(hi),...ds.map(d=>label(val(d,d.bins[i])))]),scoreSubjectLabel(k)+"の月別比較（"+(share?"構成比":"人数")+"）");
        detail.open=target.querySelector("details")?.open===true;
        target.replaceChildren(legend,threshold,chart,detail);
      };
      [first,second,subject,metric].filter(Boolean).forEach(s=>s.addEventListener("change",()=>render(s)));
      render();controls.hidden=false;
    }catch(e){
      controls.hidden=true;status.textContent="過去月の評価点分布を表示できません。";console.error(e);
    }
  }
  get("monthly").then(d=>{latest(d);trends(d);if($("score-distribution"))scoreDistribution(d);if($("score-history"))scoreHistory(d);}).catch(e=>failure($("status"),e));
  get("age").then(d=>attributes(d,"age",true)).catch(e=>failure($("age"),e));
  get("experience").then(d=>attributes(d,"exp",false)).catch(e=>failure($("exp"),e));
  if ($("pref")) get("prefecture").then(prefectures).catch(e=>failure($("pref"),e));
  if ($("industry")) get("industry").then(industries).catch(e=>{failure($("industry"),e);$("industry-breakdown").textContent="内訳データを表示できません。";});
  if ($("occ")) get("occupation").then(occupations).catch(e=>{failure($("occ"),e);$("occ-period").textContent="業務別データを読み込めませんでした。";$("occ-breakdown").textContent="内訳データを表示できません。";});
  if ($("student")) get("student").then(d=>schoolBackground(d,"student","学生")).catch(e=>{failure($("student"),e);$("student-period").textContent="学校別データを読み込めませんでした。";$("student-breakdown").textContent="内訳データを表示できません。";});
  if ($("education")) get("education").then(d=>schoolBackground(d,"education","社会人")).catch(e=>{failure($("education"),e);$("education-period").textContent="最終学歴別データを読み込めませんでした。";$("education-breakdown").textContent="内訳データを表示できません。";});
  if ($("company")) get("company-size").then(companySizes).catch(e=>{failure($("company"),e);$("company-period").textContent="従業員数別データを読み込めませんでした。";$("company-breakdown").textContent="内訳データを表示できません。";});
  if ($("regional-load")) setupRegionalIndustries();
})();
