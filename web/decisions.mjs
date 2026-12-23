import {linear} from './linear.mjs';
export function inspect(rows,j,model) {
  return rows.map(row=>{
    const {probabilities,factors}=linear(model,row.features);
    const score=Math.max(...row.cnn[j]), cnn=row.cnn[j].indexOf(score);
    const baseline=probabilities.indexOf(Math.max(...probabilities));
    return {row,score,cnn,baseline,factors,correct:cnn===row.truth[j]};
  }).sort((a,b)=>a.score-b.score||a.row.id-b.row.id);
}
export function summary(rows,threshold) {
  const accepted=rows.filter(r=>r.score>=threshold);
  const errors=accepted.filter(r=>!r.correct).length;
  return {review:rows.length-accepted.length,errors,
    accuracy:accepted.length?1-errors/accepted.length:null,
    disagreement:rows.filter(r=>r.baseline!==r.cnn).length};
}
export function subset(rows,mode,threshold) {
  const match={all:()=>true,review:r=>r.score<threshold,
    errors:r=>!r.correct,split:r=>r.cnn!==r.baseline,unstable:r=>!r.row.stable};
  return rows.filter(match[mode]);
}
