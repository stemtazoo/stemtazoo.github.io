document.querySelectorAll('#ds-linkage-demo').forEach(root => {
  const A = [[1,1],[2,3],[3,2]], B = [[6,2],[7,3],[8,1]];
  const get = s => root.querySelector(s);
  const set = (key,value) => { get('[data-linkage-'+key+']').textContent=value; };
  const show = (key,visible) => get('[data-linkage-'+key+']').setAttribute('visibility',visible?'visible':'hidden');
  const dist = (a,b) => Math.hypot(a[0]-b[0],a[1]-b[1]);
  const mean = points => [0,1].map(k=>points.reduce((sum,p)=>sum+p[k],0)/points.length);
  const sse = points => { const c=mean(points); return points.reduce((sum,p)=>sum+(p[0]-c[0])**2+(p[1]-c[1])**2,0); };
  const pairs = A.flatMap((a,i)=>B.map((b,j)=>({a,b,i,j,d:dist(a,b)}))).sort((a,b)=>a.d-b.d);
  const ca=mean(A),cb=mean(B),select=get('select');
  function update(){
    const mode=select.value,ward=mode==='ward',centroid=mode==='centroid';
    const pair=mode==='complete'?pairs[pairs.length-1]:pairs[0];
    const p=centroid?ca:pair.a,q=centroid?cb:pair.b;
    const line=get('[data-linkage-line]');
    ['x1','y1','x2','y2'].forEach((key,i)=>line.setAttribute(key,[16+p[0]*32,198-p[1]*32,16+q[0]*32,198-q[1]*32][i]));
    show('line',!ward);show('centers',centroid);show('separate',!ward);
    show('merged',ward);show('ward-lines',ward);show('merged-center',ward);
    if(ward){
      const before=sse(A)+sse(B),after=sse(A.concat(B));
      set('label','偏差平方和の増加量');set('number',(after-before).toFixed(2));
      set('reason','結合前と結合後のSSEを比べます。');
      set('caption','結合後の重心への偏差');
      set('detail','結合前のSSE：'+before.toFixed(2)+'、結合後のSSE：'+after.toFixed(2));
      set('formula',after.toFixed(2)+' − '+before.toFixed(2)+' = '+(after-before).toFixed(2));
    }else{
      const dx=Math.abs(p[0]-q[0]),dy=Math.abs(p[1]-q[1]);
      const name=centroid?'AとBの重心':'A'+(pair.i+1)+'とB'+(pair.j+1);
      set('label',centroid?'重心間の距離':mode==='single'?'最も近い2点の距離':'最も遠い2点の距離');
      set('number',dist(p,q).toFixed(2));set('reason',name+'の距離を使います。');
      set('caption',centroid?'重心同士を結ぶ':mode==='single'?'最も近い2点を結ぶ':'最も遠い2点を結ぶ');
      set('detail',name+'：横の差'+dx+'、縦の差'+dy+'。');
      set('formula','√('+dx+'² + '+dy+'²) = '+dist(p,q).toFixed(2));
    }
  }
  select.addEventListener('change',update);
  get('[data-linkage-reset]').addEventListener('click',()=>{select.value='single';update();});
  update();
});
