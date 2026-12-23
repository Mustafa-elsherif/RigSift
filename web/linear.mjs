// Equivalent to StandardScaler + multinomial logistic regression.
export function linear(model, features) {
  if(features.length!==model.center.length||!features.every(Number.isFinite)) throw RangeError();
  const z=features.map((v,i)=>(v-model.center[i])/model.scale[i]);
  const logits=model.weights.map((w,j)=>w.reduce((s,v,i)=>s+v*z[i],model.bias[j]));
  const max=Math.max(...logits);
  const exp=logits.map(s=>Math.exp(s-max)),total=exp.reduce((a,b)=>a+b);
  const probabilities=exp.map(x=>x/total);
  const order=logits.map((_,i)=>i).sort((a,b)=>logits[b]-logits[a]);
  const [first,second]=order;
  const factors=z.map((v,i)=>({i,value:v*(model.weights[first][i]-model.weights[second][i])}));
  return {probabilities,factors:factors.sort((a,b)=>Math.abs(b.value)-Math.abs(a.value)).slice(0,3)};
}
