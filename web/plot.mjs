export function plot(svg,values,unit) {
  svg.replaceChildren();
  const low=Math.min(...values),high=Math.max(...values),span=high-low||1;
  function add(name,attrs,text=''){
    const element=document.createElementNS('http://www.w3.org/2000/svg',name);
    Object.entries(attrs).forEach(([key,val])=>element.setAttribute(key,val));
    element.textContent=text; svg.append(element); return element;
  }
  for(let j=0;j<=4;j++){
    const y=20+40*j;
    add('path',{d:'M74 '+y+'H755',stroke:'#315059','stroke-dasharray':'3 5'});
    add('text',{x:2,y:y+5},(high-span*j/4).toFixed(2));
  }
  const points=values.map((v,i)=>[74+i*681/59,20+160*(high-v)/span]);
  add('polyline',{points:points.map(p=>p.join(',')).join(' '),stroke:'#78efd1',fill:'none','stroke-width':3});
  points.forEach(([cx,cy],i)=>{
    const mark=add('circle',{cx,cy,r:4,fill:'#78efd1'});
    const title=document.createElementNS(svg.namespaceURI,'title');
    title.textContent=i+'s · '+values[i]+' '+unit;mark.append(title);
  });
  for(const i of [0,10,20,30,40,50,59])add('text',{x:points[i][0],y:208,'text-anchor':'middle'},i+'s');
  svg.setAttribute('aria-label',low+' – '+high+' '+unit);
}
