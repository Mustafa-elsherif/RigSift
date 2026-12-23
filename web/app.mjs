import {copy} from './copy.mjs';
import {inspect,subset,summary} from './decisions.mjs';
import {plot} from './plot.mjs';
import {report,download} from './export.mjs';
const $=id=>document.getElementById(id);
const pct=v=>v===null?'—':(100*v).toFixed(1)+'%';
function el(tag,text){
  const node=document.createElement(tag);node.textContent=text;return node;
}
function select(id,items,values=items.map((_,i)=>String(i))){
  const s=$(id),old=s.value;
  s.replaceChildren(...items.map((text,i)=>new Option(text,values[i])));
  if(values.includes(old))s.value=old;
}
function item(label,value){
  const d=el('div',label);d.append(el('b',value));return d;
}
function start(data,models,metrics){
  const keys=Object.keys(data.targets),modes=['all','review','errors','split','unstable'];
  let ar=true,rows,visible,j,key,t;
  const threshold=()=>Number($('threshold').value)/100;
  const units=['bar','W','L/min','°C','mm/s'];
  select('sensor',data.traces.map((v,i)=>v+' · '+units[i]));
  function detail(){
    const r=visible.find(x=>x.row.id===Number($('cycle').value));
    if(!r)return;
    const {row,cnn,baseline,score,factors}=r;
    const values=[row.truth[j],cnn,baseline].map(v=>j===2?t.pump[v]:data.targets[key][v]);
    $('answers').replaceChildren(...values.map((v,i)=>item(t.answers[i],v)));
    $('answers').children[1].append(el('small',pct(score)));
    $('factors').replaceChildren(...factors.map(f=>el('div',data.features[f.i]+'  '+f.value.toFixed(3))));
    const k=Number($('sensor').value),trace=row.traces[k];
    plot($('plot'),trace,units[k]);
    $('extent').textContent=Math.min(...trace)+' – '+Math.max(...trace)+' '+units[k];
    $('flag').textContent=t.flags[Number(row.stable)];
  }
  function filter(){
    const limit=threshold();
    $('percent').textContent=pct(limit);
    const s=summary(rows,limit);
    $('cards').replaceChildren(...[s.review,s.errors,pct(s.accuracy),s.disagreement].map((v,i)=>{
      const d=item(t.cards[i],v);d.className='tile';return d;
    }));
    visible=subset(rows,$('filter').value,limit);
    $('count').textContent=visible.length+' / '+rows.length;
    $('empty').hidden=!!visible.length;
    $('detail').hidden=$('export').disabled=!visible.length;
    select('cycle',visible.map(r=>'#'+r.row.id+' · '+pct(r.score)),visible.map(r=>String(r.row.id)));
    detail();
  }
  function head(){
    j=Number($('head').value);
    key=keys[j];
    rows=inspect(data.cycles,j,models[key]);
    $('metrics').replaceChildren(...['prior','linear','trees','cnn'].map((name,i)=>{
      const m=metrics.heads[key][name],tr=el('tr','');
      tr.append(...[t.models[i],pct(m.macro_f1),pct(m.accuracy),pct(m.ece)].map(x=>el('td',x)));
      return tr;
    }));
    filter();
  }
  function language(){
    document.documentElement.dir=ar?'rtl':'ltr';
    document.documentElement.lang=ar?'ar':'en';
    t=ar?copy.ar:copy.en;
    $('lang').textContent=ar?'English':'العربية';
    document.querySelectorAll('[data-t]').forEach(n=>n.textContent=t[n.dataset.t]);
    select('head',t.heads);
    select('filter',t.filters,modes);
    head();
  }
  $('lang').onclick=()=>{ar=!ar;language()};
  $('head').onchange=head;
  $('filter').onchange=filter;
  $('threshold').oninput=filter;
  $('cycle').onchange=$('sensor').onchange=detail;
  $('export').onclick=()=>download(report(visible,key,data.targets[key],threshold()));
  language();
  $('head').value='1';head();
  $('loading').hidden=true;$('lab').hidden=false;
}
Promise.all(['replay','linear','metrics'].map(async name=>{
  const r=await fetch(name+'.json');if(!r.ok)throw Error();return r.json();
})).then(args=>start(...args)).catch(()=>$('loading').textContent='تعذّر تحميل القياسات · Data unavailable');
