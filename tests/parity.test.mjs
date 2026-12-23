import {readFileSync} from 'node:fs';
import {test} from 'node:test';
import assert from 'node:assert/strict';
import {inspect,summary,subset} from '../web/decisions.mjs';
const load=name=>JSON.parse(readFileSync('web/'+name+'.json'));
const {cycles,targets}=load('replay'),models=load('linear'),metrics=load('metrics');
for(const [j,key] of Object.keys(targets).entries())test(key+' all held-out predictions',()=>{
  const rows=inspect(cycles,j,models[key]);
  assert.equal(rows.length,518);
  for(const [name,field] of [['cnn','cnn'],['linear','baseline']]){
    const cm=targets[key].map(()=>targets[key].map(()=>0));
    for(const r of rows)cm[r.row.truth[j]][r[field]]++;
    assert.deepEqual(cm,metrics.heads[key][name].confusion);
  }
  const stats=summary(rows,.8);
  assert.equal(stats.review,subset(rows,'review',.8).length);
  assert.equal(summary([],1).accuracy,null);
  assert.equal(summary(rows,0).review,0);
});
