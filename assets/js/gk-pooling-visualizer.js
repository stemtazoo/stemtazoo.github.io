(function(){
  "use strict";
  const root=document.getElementById("gk-pooling-demo");
  if(!root)return;
  const get=id=>root.querySelector("#gk-pool-"+id);
  const mode=get("mode"), region=get("region"), reset=get("reset");
  const inputs=Array.from(root.querySelectorAll("[data-pool-input]"));
  const outputs=Array.from(root.querySelectorAll("[data-pool-output]"));
  const names=["左上","右上","左下","右下"];
  const groups=names.map((_,i)=>inputs.filter(el=>Number(el.dataset.region)===i).map(el=>Number(el.dataset.value)));
  function render(){
    const selected=Number(region.value), isMax=mode.value==="max";
    const results=groups.map(g=>isMax?Math.max(...g):g.reduce((a,b)=>a+b,0)/g.length);
    const g=groups[selected];
    inputs.forEach(el=>el.querySelector("text").setAttribute("font-weight",isMax&&Number(el.dataset.region)===selected&&Number(el.dataset.value)===results[selected]?"700":"400"));
    outputs.forEach((el,i)=>{
      el.querySelector("text").textContent=results[i];
      el.querySelector("rect").setAttribute("stroke",i===selected?"#94601e":"#94a3b8");
      el.querySelector("rect").setAttribute("stroke-width",i===selected?"2.5":"1");
    });
    get("window").setAttribute("x",62+selected%2*76);
    get("window").setAttribute("y",26+Math.floor(selected/2)*68);
    get("selected").textContent=names[selected]+"の領域："+(isMax?"最大値":"平均値");
    get("calc").textContent=isMax?"max("+g.join(", ")+") = "+results[selected]:"("+g.join(" + ")+") ÷ 4 = "+results[selected];
    get("summary").textContent="出力（上段・下段）："+results.slice(0,2).join(", ")+" ／ "+results.slice(2).join(", ");
    get("desc").textContent=(isMax?"最大値":"平均値")+"による出力は"+results.join("、")+"。"+names[selected]+"の領域を選択中。";
  }
  mode.disabled=false;region.disabled=false;reset.disabled=false;
  mode.addEventListener("change",render);
  region.addEventListener("change",render);
  reset.addEventListener("click",()=>{mode.value="max";region.value="0";render();});
  render();
})();
