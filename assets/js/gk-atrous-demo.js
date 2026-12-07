/* Visualize geometry, not convolution values. */
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("[data-gk-atrous-demo]").forEach(root => {
    const find = name => root.querySelector("[data-atrous-" + name + "]");
    const d = find("d"), p = find("p"), s = find("s"), reset = find("reset");
    const ns = "http://www.w3.org/2000/svg";
    function rect(svg, x, y, w, h, fill, stroke, dashed = false) {
      const node = document.createElementNS(ns, "rect");
      Object.entries({x,y,width:w,height:h,fill,stroke,"stroke-width":1}).forEach(([k,v]) => node.setAttribute(k,v));
      if (dashed) node.setAttribute("stroke-dasharray","4 3");
      svg.appendChild(node);
      return node;
    }
    function render() {
      const D = Number(d.value), P = Number(p.value), S = Number(s.value);
      const n = 7 + 2*P, k = 2*D+1, out = Math.floor((n-k)/S)+1;
      const input = find("input"), output = find("output");
      input.replaceChildren(); output.replaceChildren();
      const cell = 240/n;
      // First output position: top-left of the padded input.
      for(let y=0;y<n;y++) for(let x=0;x<n;x++){
        const pad=x<P||y<P||x>=P+7||y>=P+7;
        const hit=x<k&&y<k&&x%D===0&&y%D===0;
        const node=rect(input,x*cell+1,y*cell+1,cell-2,cell-2,hit?(pad?"#f9d99a":"#78b9b0"):(pad?"#e2e8f0":"#f8fafc"),hit?"#245b56":"#94a3b8");
        if(hit) node.setAttribute("data-reference",pad?"padding":"input");
        if(pad) {
          const t=document.createElementNS(ns,"text");
          t.setAttribute("x",(x+.5)*cell);t.setAttribute("y",(y+.5)*cell);
          t.setAttribute("text-anchor","middle");t.setAttribute("dominant-baseline","central");
          t.setAttribute("font-size",Math.min(12,cell*.55));t.setAttribute("fill","#334155");
          t.textContent="0";input.appendChild(t);
        }
      }
      rect(input,P*cell,P*cell,7*cell,7*cell,"none","#334155").setAttribute("stroke-width","2");
      rect(input,0,0,k*cell,k*cell,"none","#94601e",true).setAttribute("stroke-width","2.5");
      const oc=240/out;
      for(let y=0;y<out;y++) for(let x=0;x<out;x++){
        rect(output,x*oc+1,y*oc+1,oc-2,oc-2,x===0&&y===0?"#78b9b0":"#dbeafe","#527ba5");
      }
      const actual= input.querySelectorAll('[data-reference="input"]').length;
      find("result").textContent="参照範囲 "+k+"×"+k+" ／ 出力 "+out+"×"+out+" ／ 重み9個";
      find("calc").textContent="出力の一辺：("+n+" − "+k+") ÷ "+S+" の小数点以下を切り捨てて、1を足す → "+out;
      find("note").textContent="左上の出力1点は入力"+actual+"点とゼロ補完"+(9-actual)+"点を参照します。"+(out===7?"入力と出力のサイズは同じです。":out<7?"出力は入力より小さくなります。":"出力は入力より大きくなります。");
      input.setAttribute("aria-label",n+"×"+n+"の補完後の格子、参照範囲"+k+"×"+k+"、参照9点");
      output.setAttribute("aria-label",out+"×"+out+"の出力位置、左上の1点を選択");
    }
    [d,p,s].forEach(el=>el.addEventListener("change",render));
    reset.addEventListener("click",()=>{d.value="2";p.value="2";s.value="1";render();});
    render();
    [d,p,s,reset].forEach(el=>el.disabled=false);
  });
});
