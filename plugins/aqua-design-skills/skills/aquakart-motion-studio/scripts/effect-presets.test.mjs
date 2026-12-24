import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {effectIds,sampleEffect,staggerProgress} from './effect-presets.mjs';

test('50 distinct deterministic evaluators', () => {
  assert.equal(effectIds.length,50);
  assert.equal(new Set(effectIds).size,50);
  for (const id of effectIds) for (const t of [0,.01,.25,.5,.9,1]) {
    const a=sampleEffect(id,t), b=sampleEffect(id,t);
    assert.deepEqual(a,b,id);
    assert.ok(a.style && a.data,id);
    assert.doesNotMatch(JSON.stringify(a),/NaN|Infinity|undefined/,id);
    for (const v of Object.values(a.data)) assert.ok(Number.isFinite(v)&&v>=0&&v<=1,id);
    if ('opacity' in a.style) assert.ok(a.style.opacity>=0&&a.style.opacity<=1,id);
    assert.deepEqual(sampleEffect(id,-1),sampleEffect(id,0),id);
    assert.deepEqual(sampleEffect(id,2),sampleEffect(id,1),id);
  }
  assert.throws(()=>sampleEffect('unknown',.5),RangeError);
  assert.throws(()=>sampleEffect(effectIds[0],NaN),TypeError);
});
test('stagger boundaries and errors',()=>{
  assert.equal(staggerProgress(2,1,12,3),0);
  assert.equal(staggerProgress(9,1,12,3),.5);
  assert.equal(staggerProgress(99,1,12,3),1);
  assert.throws(()=>staggerProgress(1,0,0),RangeError);
});
test('all 20 scene recipes reference actual effects',()=>{
  const rows=JSON.parse(readFileSync(new URL('../references/scene-formats.json',import.meta.url),'utf8'));
  assert.equal(rows.length,20);
  assert.equal(new Set(rows.map(r=>r.id)).size,20);
  for(const r of rows){
    assert.ok(r.purpose && r.layout && r.effects.length===3);
    for(const id of r.effects) assert.ok(effectIds.includes(id), id);
  }
});
test('selected important endpoints',()=>{
  assert.equal(sampleEffect('word-rise',1).style.opacity,1);
  assert.equal(sampleEffect('count-up',0).data.countProgress,0);
  assert.equal(sampleEffect('count-up',1).data.countProgress,1);
  assert.equal(sampleEffect('water-drain',1).data.fillProgress,0);
  assert.equal(sampleEffect('ripple-expand',1).style.opacity,0);
});
