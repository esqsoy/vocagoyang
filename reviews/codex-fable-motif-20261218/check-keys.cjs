'use strict';
// Run from the repository root. Use local copies of the pre-review games only.
const fs=require('node:fs'),path=require('node:path'),os=require('node:os');
const {execFileSync}=require('node:child_process'),assert=require('node:assert/strict');
const {harness}=require('../../pipeline/tests/helpers/mother-tongue-harness.cjs');
function inspect(file) {
  const h=harness(file), cards=[], rivals=new Set();
  for(const L of h.state.lessons){
    if(L.kind==='saved') continue;
    for(const [ei,e] of h.ctx.visEx(L).entries()){
      for(const w of e.words){
        assert(w.savedCardId);
        cards.push([L.lesson,L.progressId,ei,w.term,w.si,w.savedCardId]);
        for(const alt of h.ctx.noteAlternatives(w)){
          if(alt.replace(/\s/g,'').length!==w.term.replace(/\s/g,'').length)continue;
          if(h.ctx.isAliasHit(alt,w)||h.ctx.isCorrect(alt,w.term)||h.ctx.isSpellingVariant(alt,w.term))continue;
          rivals.add([L.lesson,w.term,w.si,alt].join('/'));
        }
      }
    }
  }
  return {keys:JSON.stringify(cards),rivals,count:cards.length};
}
for(const book of ['fable','motif']){
  const file='vocagoyang'+book+'.html',dir=fs.mkdtempSync(path.join(os.tmpdir(),'goyang-review-'));
  const copy=path.join(dir,file);
  try{
    fs.writeFileSync(copy,execFileSync('git',['show','41e2439:'+file],{maxBuffer:64*1024*1024}));
    const old=inspect(copy),now=inspect(file);
    assert(old.keys===now.keys,book+' card identity or lesson order changed');
    const added=[...now.rivals].filter(x=>!old.rivals.has(x));
    const removed=[...old.rivals].filter(x=>!now.rivals.has(x));
    console.log(JSON.stringify({book,cards:now.count,added,removed}));
    assert.deepEqual(removed,[]);
  }finally{
    if(fs.existsSync(copy))fs.unlinkSync(copy);
    fs.rmdirSync(dir);
  }
}
