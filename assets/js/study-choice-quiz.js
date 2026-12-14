/* Standalone single-choice quiz: content belongs to the article. */
(function(){
  'use strict';
  function init(root){
    if(root.dataset.ready==='true')return;
    var interactive=root.querySelector('.study-choice-quiz__interactive');
    var fallback=root.querySelector('.study-choice-quiz__fallback');
    var scenario=root.querySelector('[data-scenario]');
    var counter=root.querySelector('[data-counter]');
    var feedback=root.querySelector('[data-feedback]');
    var prev=root.querySelector('[data-prev]');
    var next=root.querySelector('[data-next]');
    var reset=root.querySelector('[data-reset]');
    var buttons=Array.from(root.querySelectorAll('[data-answer]'));
    var source=document.getElementById(root.id+'-data');
    if(!interactive||!fallback||!scenario||!counter||!feedback||!prev||!next||!reset||buttons.length<2||!source)return;
    var cases;
    try{cases=JSON.parse(source.textContent);}catch(error){return;}
    var labels=new Map(buttons.map(function(b){return [b.dataset.answer,b.textContent.trim()];}));
    if(labels.size!==buttons.length||buttons.some(function(b){return !b.dataset.answer||!labels.get(b.dataset.answer);})||
       !Array.isArray(cases)||!cases.length||!cases.every(function(c){
         return c&&typeof c.text==='string'&&c.text.trim()&&labels.has(c.answer)&&typeof c.reason==='string'&&c.reason.trim();
       }))return;
    var index=0;
    function clear(){
      buttons.forEach(function(b){b.setAttribute('aria-pressed','false');});
      feedback.textContent='';
      feedback.removeAttribute('data-result');
      feedback.hidden=true;
    }
    function render(){
      scenario.textContent=cases[index].text;
      counter.textContent='問題 '+(index+1)+' / '+cases.length;
      prev.disabled=index===0;
      next.textContent=index===cases.length-1?'最初の問題に戻る':'次の問題';
      clear();
    }
    buttons.forEach(function(b){
      b.addEventListener('click',function(){
        var correct=b.dataset.answer===cases[index].answer;
        buttons.forEach(function(item){item.setAttribute('aria-pressed',String(item===b));});
        feedback.textContent='';
        var title=document.createElement('strong');
        title.textContent=correct?'正解です！':'不正解。正解は「'+labels.get(cases[index].answer)+'」です';
        var reason=document.createElement('span');
        reason.textContent=cases[index].reason;
        feedback.appendChild(title);
        feedback.appendChild(reason);
        feedback.dataset.result=correct?'correct':'incorrect';
        feedback.hidden=false;
      });
    });
    prev.addEventListener('click',function(){if(index>0){index--;render();}});
    next.addEventListener('click',function(){index=(index+1)%cases.length;render();});
    reset.addEventListener('click',clear);
    render();
    interactive.hidden=false;
    fallback.hidden=true;
    root.dataset.ready='true';
  }
  function start(){document.querySelectorAll('[data-study-choice-quiz]').forEach(init);}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);
  else start();
})();
