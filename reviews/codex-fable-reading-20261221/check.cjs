'use strict';
// Run from the repo root. No student data is read.
const fs=require('node:fs'), path=require('node:path'), os=require('node:os');
const assert=require('node:assert/strict'), {execFileSync}=require('node:child_process');
const {harness}=require('../../pipeline/tests/helpers/mother-tongue-harness.cjs');
function inspect(h){
  const rows=[];
  for(const L of h.state.lessons.filter(L=>L.kind!=='saved')){
    for(const [i,e] of h.ctx.visEx(L).entries()){
      for(const w of e.words)rows.push(JSON.stringify([L.lesson,i,e.title,e.progressTitle,e.progressId,w.term,w.si,w.savedCardId]));
    }
  }
  return rows;
}
for(const book of ['fable','motif']){
  const file='vocagoyang'+book+'.html';
  const dir=fs.mkdtempSync(path.join(os.tmpdir(),'fable-check-')), oldFile=path.join(dir,file);
  try{
    fs.writeFileSync(oldFile,execFileSync('git',['show','b61e774:'+file],{maxBuffer:64*1024*1024}));
    const before=inspect(harness(oldFile)), h=harness(file), after=inspect(h);
    const keys=new Set(before);
    assert.equal(keys.size,before.length);
    assert.deepEqual(after.filter(x=>keys.has(x)),before);
    const added=after.filter(x=>!keys.has(x)).map(x=>JSON.parse(x));
    assert.equal(added.length,book==='fable'?9:0);
    console.log(book,'preserved',before.length,'added',added.length);
    if(book!=='fable')continue;
    const li=h.state.lessons.findIndex(L=>L.lesson===45);
    assert(added.every(row=>row[0]===45&&row[1]===19&&row[2].startsWith('Exercise 21 ')));
    const targets=['agent','draw','interest','objective','overlap','sensory','spatial','subjective','temporal'];
    assert.deepEqual(added.map(row=>row[5]).sort(),targets);
    h.start(li,19);
    const s=h.state.session, seen=[];
    for(let i=0;i<9;i++){
      const w=s.words[s.currentId];
      assert(w.ipa&&w.ex.includes('{{BLANK}}'));
      seen.push(w.term);
      assert.equal(h.ctx.savedToggleCurrent(),true);
      h.type(w.term==='spatial'?'spacial':w.term);
      if(!s.answered)h.ctx.submit();
      assert(s.answered&&!s.copyMode&&s.errors===0,w.term);
      if(i<8)h.ctx.nextCard();
    }
    assert.deepEqual(seen.sort(),targets);
    const reload=harness(file,Object.fromEntries(h.storage));
    assert.deepEqual(Array.from(reload.ctx.savedItems(),v=>v.id).sort(),added.map(row=>row[7]).sort());
    console.log('PASS new answers, spacial, save/reload');
  }finally{
    if(fs.existsSync(oldFile))fs.unlinkSync(oldFile);
    fs.rmdirSync(dir);
  }
}
