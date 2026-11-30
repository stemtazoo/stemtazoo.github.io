(function () {
  "use strict";
  const root = document.getElementById("fe-evm-demo");
  if (!root) return;
  const el = name => document.getElementById("fe-evm-" + name);
  const signed = n => n > 0 ? "+" + n : String(n).replace("-", "−");
  const status = n => n < 0 ? "bad" : n > 0 ? "good" : "equal";
  const judge = (n, progress) => progress
    ? (n < 0 ? "進捗遅れ" : n > 0 ? "進捗前倒し" : "進捗は計画どおり")
    : (n < 0 ? "コスト超過" : n > 0 ? "コスト効率が良い" : "成果と実費が一致");
  function render() {
    const pv = Number(el("pv").value), ev = Number(el("ev").value), ac = Number(el("ac").value);
    [["pv",pv],["ev",ev],["ac",ac]].forEach(([key,value]) => {
      el(key+"-value").textContent = value+"万円";
      el(key+"-bar").style.width = (value/200*100)+"%";
    });
    const sv = ev-pv, cv = ev-ac;
    [["sv",sv,signed(sv)+"万円","EV − PV = "+ev+" − "+pv,true],
     ["cv",cv,signed(cv)+"万円","EV − AC = "+ev+" − "+ac,false],
     ["spi",sv,(ev/pv).toFixed(2),"EV ÷ PV = "+ev+" ÷ "+pv,true],
     ["cpi",cv,(ev/ac).toFixed(2),"EV ÷ AC = "+ev+" ÷ "+ac,false]].forEach(([key,delta,value,calc,progress]) => {
      el(key).textContent = value;
      el(key).dataset.status = status(delta);
      el(key+"-calc").textContent = calc;
      el(key+"-judge").textContent = judge(delta,progress);
      el("summary-"+key).textContent = key.toUpperCase()+" "+value;
      el("summary-"+key).dataset.status = status(delta);
    });
    el("summary-progress").textContent = judge(sv,true);
    el("summary-cost").textContent = judge(cv,false);
  }
  ["pv","ev","ac"].forEach(key => el(key).addEventListener("input",render));
  el("reset").addEventListener("click",() => {
    el("pv").value = 100; el("ev").value = 80; el("ac").value = 100; render();
  });
  render();
  root.hidden = false;
}());
