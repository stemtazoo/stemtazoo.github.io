(()=> {
  const root=document.getElementById('fe-cash-flow-demo');
  if(!root)return;
  const get=s=>root.querySelector(s);
  const receive=get('[data-receive]'),pay=get('[data-pay]');
  const fmt=n=>n<0?'−'+Math.abs(n):String(n);
  function render(){
    const r=Number(receive.value),p=Number(pay.value);
    const days=[...new Set([r,p])].sort((a,b)=>a-b);
    let balance=50,min=50,path='M42 100',events=[];
    for(const d of days){
      const x=42+d*4.5;
      const parts=[];
      if(d===r){balance+=100;parts.push('入金100万円');}
      if(d===p){balance-=80;parts.push('支払い80万円');}
      min=Math.min(min,balance);
      path+=' H'+x+' V'+(140-balance*.8);
      events.push(d+'日後：'+parts.join('・')+' → 残高'+fmt(balance)+'万円');
    }
    get('[data-line]').setAttribute('d',path+' H312');
    get('[data-min]').textContent=fmt(min);
    get('[data-status]').textContent=min<0?'支払いが先なので、'+Math.abs(min)+'万円の資金不足が発生します。':'日末残高で資金不足は発生しません。';
    get('[data-events]').textContent=events.join('。')+'。';
    get('#cf-chart-desc').textContent='0日後：50万円。'+events.join('。')+'。60日後：70万円。';
  }
  receive.addEventListener('change',render);
  pay.addEventListener('change',render);
  get('[data-reset]').addEventListener('click',()=>{receive.value='30';pay.value='15';render();});
  render();
  get('.cf-controls').hidden=false;
})();
