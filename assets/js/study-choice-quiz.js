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
    var dynamic=root.dataset.choiceMode==='per-question';
    var scored=root.dataset.scored==='true';
    var options=root.querySelector('[data-choice-options]');
    var sceneButtons=Array.from(root.querySelectorAll('[data-scene]'));
    var source=document.getElementById(root.id+'-data');
    if(!interactive||!fallback||!scenario||!counter||!feedback||!prev||!next||!reset||(!dynamic&&buttons.length<2)||(dynamic&&!options)||!source)return;
    var cases;
    try{cases=JSON.parse(source.textContent);}catch(error){return;}
    var labels=new Map(buttons.map(function(b){return [b.dataset.answer,b.textContent.trim()];}));
    if(!Array.isArray(cases)||!cases.length||!cases.every(function(c){
      if(!c||typeof c.text!=='string'||!c.text.trim()||typeof c.reason!=='string'||!c.reason.trim())return false;
      if(!dynamic)return labels.has(c.answer);
      return Array.isArray(c.choices)&&c.choices.length>=2&&
        c.choices.every(function(choice){return choice&&typeof choice.id==='string'&&choice.id.trim()&&typeof choice.label==='string'&&choice.label.trim()&&typeof choice.reason==='string'&&choice.reason.trim();})&&
        new Set(c.choices.map(function(choice){return choice.id;})).size===c.choices.length&&
        c.choices.some(function(choice){return choice.id===c.answer;});
    }))return;
    if(!dynamic&&(labels.size!==buttons.length||buttons.some(function(b){return !b.dataset.answer||!labels.get(b.dataset.answer); })))return;
    if(sceneButtons.length&&(sceneButtons.length!==cases.length||new Set(sceneButtons.map(function(b){return b.dataset.scene;})).size!==cases.length||
       sceneButtons.some(function(b){return !/^(0|[1-9][0-9]*)$/.test(b.dataset.scene)||Number(b.dataset.scene)>=cases.length;})))return;
    // Scored sessions are forward-only; never let scene jumps bypass scoring.
    if(scored&&sceneButtons.length)return;
    var index=0, score=0, answered=false;
    function updateCounter(){
      counter.textContent='問題 '+(index+1)+' / '+cases.length+(scored?'　正解数：'+score:'');
    }
    function clear(){
      answered=false;
      buttons.forEach(function(b){
        b.setAttribute('aria-pressed','false');
        if(scored){b.removeAttribute('aria-disabled');b.removeAttribute('data-result');b.textContent=labels.get(b.dataset.answer);}
      });
      if(scored)next.hidden=true;
      feedback.textContent='';
      feedback.removeAttribute('data-result');
      feedback.hidden=true;
    }
    function render(){
      if(dynamic){
        options.textContent='';
        buttons=cases[index].choices.map(function(choice){
          var button=document.createElement('button');
          button.type='button';
          button.dataset.answer=choice.id;
          button.textContent=choice.label;
          button.addEventListener('click',function(){choose(button,choice.reason);});
          options.appendChild(button);
          return button;
        });
        labels=new Map(buttons.map(function(b){return [b.dataset.answer,b.textContent.trim()];}));
      }
      sceneButtons.forEach(function(b){b.setAttribute('aria-pressed',String(Number(b.dataset.scene)===index));});
      scenario.textContent=cases[index].text;
      updateCounter();
      prev.disabled=scored||index===0;
      if(scored)prev.hidden=true;
      next.textContent=index===cases.length-1?'最初の問題に戻る':'次の問題';
      clear();
    }
    function choose(b,reasonText){
        if(scored&&answered)return;
        var correct=b.dataset.answer===cases[index].answer;
        if(scored){
          answered=true;
          if(correct)score++;
          buttons.forEach(function(item){
            item.setAttribute('aria-disabled','true');
            if(item.dataset.answer===cases[index].answer){item.dataset.result='correct';item.textContent=labels.get(item.dataset.answer)+'（正解）';}
            else if(item===b){item.dataset.result='incorrect';item.textContent=labels.get(item.dataset.answer)+'（選択・不正解）';}
          });
          updateCounter();
          next.hidden=index===cases.length-1;
        }
        buttons.forEach(function(item){item.setAttribute('aria-pressed',String(item===b));});
        feedback.textContent='';
        var title=document.createElement('strong');
        title.textContent=correct?'正解です！':'不正解。正解は「'+labels.get(cases[index].answer)+'」です';
        var reason=document.createElement('span');
        reason.textContent=(reasonText||cases[index].reason)+(scored&&index===cases.length-1?' 結果：'+score+' / '+cases.length+'問正解。':'');
        feedback.appendChild(title);
        feedback.appendChild(reason);
        feedback.dataset.result=correct?'correct':'incorrect';
        feedback.hidden=false;
    }
    if(!dynamic)buttons.forEach(function(b){
      b.addEventListener('click',function(){choose(b);});
    });
    sceneButtons.forEach(function(b){
      b.addEventListener('click',function(){index=Number(b.dataset.scene);render();});
    });
    prev.addEventListener('click',function(){if(!scored&&index>0){index--;render();}});
    next.addEventListener('click',function(){
      if(scored){
        if(!answered||index===cases.length-1)return;
        index++;render();scenario.focus();
      }else{index=(index+1)%cases.length;render();}
    });
    reset.addEventListener('click',function(){
      if(scored){index=0;score=0;render();scenario.focus();}
      else clear();
    });
    render();
    interactive.hidden=false;
    fallback.hidden=true;
    root.dataset.ready='true';
  }
  function start(){document.querySelectorAll('[data-study-choice-quiz]').forEach(init);}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);
  else start();
})();
