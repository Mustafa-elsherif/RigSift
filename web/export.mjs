export function report(rows,head,levels,threshold){
  return {
    source:'Helwig et al. UCI https://doi.org/10.24432/C5CW21 CC BY 4.0',
    component:head,threshold,
    cycles:rows.map(({row,cnn,score,baseline})=>({
      id:row.id,stable:row.stable,prediction:levels[cnn],confidence:score,
      review:score<threshold,linear:levels[baseline]}))
  };
}
export function download(payload){
  const a=document.createElement('a');
  a.href=URL.createObjectURL(new Blob([JSON.stringify(payload,null,2)],{type:'application/json'}));
  a.download='rigsift-'+payload.component+'.json';
  a.click();
  setTimeout(()=>URL.revokeObjectURL(a.href),1500);
}
