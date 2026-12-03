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
    const res = await fetch(root.dataset.source+name+".json");
    if (!res.ok) throw new Error(name+": "+res.status);
    const d = await res.json();
    if (d.schema_version !== 1 || d.exam !== "FE") throw new Error("Unsupported data");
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
    labels.forEach((label,i)=>svg.append(svgNode("text",{x:x(i),y:h-bottom+16,"text-anchor":"middle",class:"fs-axis"},label)));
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
        svg.append(svgNode("path",{d:path,class:"fs-line "+s.cls}));
        s.values.forEach((v,i)=>{
          if(v!=null)svg.append(svgNode("circle",{cx:x(i),cy:y(v),r:2.8,class:s.cls}));
        });
      }
    });
    target.replaceChildren(svg);
    if(!barMode){
      const legend=el("div",null,"fs-legend");
      series.forEach((s,i)=>legend.append(el("span",(i?"破線：":"実線：")+s.label)));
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
    options($("year"),years); $("metric").disabled=false;
    const render=()=>{
      const y=Number($("year").value), k=$("metric").value, rows=by.get(y), prev=by.get(y-1)||[];
      const n=rows.length;
      const series=[{label:y+"年度",cls:"fs-current",values:rows.map(r=>value(vector(r),k))}];
      if(prev.length)series.push({label:(y-1)+"年度",cls:"fs-previous",values:rows.map((r,i)=>prev[i]?value(vector(prev[i]),k):null)});
      graph($("monthly"),series,rows.map(r=>month(r.month)),k,names[k]+"の月別推移");
      const common=Math.min(n,prev.length), a=sum(rows.slice(0,common||n).map(vector));
      const b=sum(prev.slice(0,common).map(vector));
      $("period-comparison").textContent=y+"年度 "+period(rows.map(r=>r.month))+"："+format(value(a,k),k)+(common?" ／ 前年度同期間："+format(value(b,k),k):"（前年度データなし）");
      $("monthly").append(table(["月",y+"年度 "+names[k],(y-1)+"年度 "+names[k]],rows.map((r,i)=>[month(r.month),format(value(vector(r),k),k),prev[i]?format(value(vector(prev[i]),k),k):"—"]),"月別"+names[k]));
    };
    $("year").addEventListener("change",render); $("metric").addEventListener("change",render);render();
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
  const failure=(target,error)=>{
    target.replaceChildren(el("p","統計データの読み込みに失敗しました。公式資料をご確認ください。","fs-note"));
    console.error(error);
  };
  get("monthly").then(d=>{latest(d);trends(d);}).catch(e=>failure($("status"),e));
  get("age").then(d=>attributes(d,"age",true)).catch(e=>failure($("age"),e));
  get("experience").then(d=>attributes(d,"exp",false)).catch(e=>failure($("exp"),e));
})();
