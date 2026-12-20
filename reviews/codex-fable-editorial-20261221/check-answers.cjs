'use strict';
const assert = require('node:assert/strict');
const {harness,root} = require('../../pipeline/tests/helpers/mother-tongue-harness.cjs');
const path = require('node:path');
const pairs = {song:'tune',review:'revise',effective:'effectual',belief:'notion',absolute:'complete',mere:'bare',massacre:'butchery',assertion:'statement'};
for (const [term,alt] of Object.entries(pairs)) {
  const h=harness(path.join(root,'vocagoyangfable.html'));
  const match=w=>w.term===term&&h.ctx.noteAlternatives(w).includes(alt);
  const li=h.state.lessons.findIndex(L=>h.ctx.visEx(L).some(e=>e.words.some(match)));
  assert(li>=0,term);
  h.ctx.openLesson(li);
  h.ctx.openExercise(h.ctx.visEx(h.state.lessons[li]).findIndex(e=>e.words.some(match)));
  const s=h.state.session;
  let guard=0;
  while(!match(s.words[s.currentId])){
    assert(++guard<=s.words.length);
    h.type(s.words[s.currentId].term);
    if(!s.answered)h.ctx.submit();
    h.ctx.nextCard();
  }
  const errors=s.errors, first=s.firstCorrect;
  h.type(alt); if(!s.answered)h.ctx.submit();
  assert(!s.answered&&!s.copyMode,alt);
  assert.equal(s.errors,errors);
  assert(h.els.get('catSpeech').textContent.includes(term));
  assert.equal(h.els.get('ainput').value,'');
  h.type(term);if(!s.answered)h.ctx.submit();
  assert(s.answered);
  assert.equal(s.errors,errors);
  assert.equal(s.firstCorrect,first);
  console.log('PASS',term,alt);
}
