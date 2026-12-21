'use strict';
// Run from repo root. Exercise real saved records in two isolated fake browsers.
const {harness}=require('../../pipeline/tests/helpers/mother-tongue-harness.cjs');
const fs=require('node:fs'),os=require('node:os'),path=require('node:path');
const {execFileSync}=require('node:child_process'),assert=require('node:assert/strict');
function catalog(h){
  const map=new Map();
  for(const [li,L] of h.state.lessons.entries())
    for(const [ei,e] of h.ctx.visEx(L).entries())
      for(const [wi,w] of e.words.entries()){
        assert(w.savedCardId&&!map.has(w.savedCardId));
        map.set(w.savedCardId,{li,ei,wi,L,e,w});
      }
  return map;
}
function locate(map,term,set,si=1){
  const matches=[...map.values()].filter(({L,w})=>L.lesson===set&&w.term===term&&w.si===si);
  assert.equal(matches.length,1,term);return matches[0];
}
function answer(h,place,typed,ok=true){
  const {li,ei,wi,w}=place;
  h.start(li,ei);const s=h.state.session;s.queue=[wi];h.ctx.nextCard();
  assert.equal(s.words[s.currentId].savedCardId,w.savedCardId);
  h.type(typed);if(!s.answered)h.ctx.submit();
  assert.equal(s.errors,ok?0:1,typed+' '+w.meaning);
  assert.equal(!!s.copyMode,!ok,typed);
  if(!ok){h.type(w.term);assert(!s.copyMode);}
}
for(const name of ['fable','motif']){
  const file='vocagoyang'+name+'.html',f=name==='fable';
  const dir=fs.mkdtempSync(path.join(os.tmpdir(),'goyang-merge-')),prev=path.join(dir,file);
  try{
    fs.writeFileSync(prev,execFileSync('git',['show','2e57b60:'+file],{maxBuffer:64*1024*1024}));
    const a=harness(prev),old=catalog(a),now=catalog(harness(file));
    const n=f?26:41;
    const noun=locate(old,'pant',n),verb=locate(old,'pant',n,2);
    const removed=[noun.w.savedCardId];
    if(f)removed.push(locate(old,'backwards',20).w.savedCardId);
    assert.deepEqual([...old.keys()].filter(k=>!removed.includes(k)),[...now.keys()]);
    for(const [key,v] of now){
      const before=old.get(key);
      assert.deepEqual([v.li,v.ei,v.e.title,v.w.pos,v.w.term],[before.li,before.ei,before.e.title,before.w.pos,before.w.term]);
    }
    // Check the resume pointer on its own, before testing completed exercises.
    for(const {L,e} of [verb,...removed.map(k=>old.get(k))]){
      a.ctx.saveLast(L.id,e.title);
      const resumed=harness(file,Object.fromEntries(a.storage)).ctx.resumeTarget();
      assert.equal(resumed.L.id,L.id);
      assert.equal(resumed.e.title,e.title);
    }
    const ids=f?[...removed,verb.w.savedCardId,locate(old,'pants',15).w.savedCardId]:[...removed,verb.w.savedCardId];
    for(const id of ids)assert(a.ctx.savedSet(id,true));
    for(const {L,e} of [verb,...removed.map(k=>old.get(k))])a.ctx.setRec(L.id,e.title,{completed:true});
    const h=harness(file,Object.fromEntries(a.storage)),live=catalog(h);
    const actual=()=>Array.from(h.ctx.savedItems(),item=>item.id);
    const expected=f?[locate(live,'pants',15).w.savedCardId,locate(live,'backward',21).w.savedCardId,verb.w.savedCardId]:[verb.w.savedCardId];
    assert.deepEqual(actual(),expected);
    for(const {L,e} of [verb,...removed.map(k=>old.get(k))])assert(h.ctx.getRec(L.id,e.title)?.completed);
    if(f)assert(!h.ctx.getRec('21세트',locate(live,'backward',21).e.title)?.completed);
    for(const id of expected)assert(h.ctx.savedSet(id,false));
    assert.equal(actual().length,0);
    assert.equal(harness(file,Object.fromEntries(h.storage)).ctx.savedItems().length,0);
    assert.equal(locate(live,'pant',n).w.savedCardId,verb.w.savedCardId);
    answer(h,locate(live,'pant',n),'pant');
    for(const term of ['backward','backwards']){
      answer(h,locate(live,'backward',f?21:36),term);
      if(f)answer(h,locate(live,'backward',47),term);
    }
    answer(h,locate(live,'backward',f?21:36,2),'backwards',false);
    if(f){
      for(const term of ['towards','toward'])answer(h,locate(live,'towards',11),term);
      for(const term of ['upwards','upward'])answer(h,locate(live,'upwards',40),term);
      answer(h,locate(live,'ad',24),'ad');
    }
    console.log('PASS',name,now.size,'stable surviving IDs, order, saved merge, completed exercises, answers');
  }finally{if(fs.existsSync(prev))fs.unlinkSync(prev);fs.rmdirSync(dir);}
}
