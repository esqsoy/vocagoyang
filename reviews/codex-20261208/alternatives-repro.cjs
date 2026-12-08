'use strict';
const {harness,root}=require('../../pipeline/tests/helpers/mother-tongue-harness.cjs');
const path=require('node:path'),assert=require('node:assert/strict');
const results=[];
for(const course of ['fable','toeic']){
 const rows=course==='fable'?require('./review.json').filter(r=>r.alternative):[
 [3,'designate','authorize'],[4,'affiliate','associate'],[8,'projection','prediction'],[16,'concession','compromise'],[17,'safeguard','guarantee'],[17,'exclusion','exception']
 ].map(([set,word,alternative])=>({set,word,alternative}));
 for(const row of rows){
  const run=proposed=>{
    const h=harness(path.join(root,'vocagoyang'+course+'.html'));
    h.state.fableOff=false;
    const li=row.set-(course==='fable'?0:1);
    h.ctx.openLesson(li);
    const lesson=h.state.lessons[li],matches=w=>w.term===row.word&&(row.original?w.c===row.original.c:w.c.includes(row.alternative));
    const ei=h.ctx.visEx(lesson).findIndex(e=>e.words.some(matches));
    assert(ei>=0,row.word);
    h.ctx.openExercise(ei);
    const s=h.state.session;
    for(let i=0;!matches(s.words[s.currentId]);i++){
      assert(i<80);h.type(s.words[s.currentId].term);if(!s.answered)h.ctx.submit();h.ctx.nextCard();
    }
    const z=s.words[s.currentId];
    if(proposed)z.c=row.fields?.c||('이 문장에는 '+row.alternative+'도 들어간다.');
    h.type(row.alternative);
    if(!s.answered&&h.els.get('ainput').value)h.ctx.submit();
    const result={parsed:h.ctx.noteAlternatives(z),answered:s.answered,errors:s.errors,copy:s.copyMode};
    assert.equal(s.answered,!proposed,row.word);
    assert.equal(s.errors,proposed?0:1,row.word);
    assert.equal(s.copyMode,!proposed,row.word);
    if(proposed){
      assert(result.parsed.includes(row.alternative));
      assert(h.els.get('catSpeech').textContent.includes('이 카드에서는'));
      h.type(row.word);if(!s.answered)h.ctx.submit();assert(s.answered&&!s.errors);
    }
    return result;
  };
  const r={course,word:row.word,alternative:row.alternative,before:run(false),proposed:run(true)};
  results.push(r);console.log(JSON.stringify(r));
 }
}
require('node:fs').writeFileSync(path.join(__dirname,'repro.json'),JSON.stringify(results,null,2)+'\n');
