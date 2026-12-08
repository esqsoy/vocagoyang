'use strict';
// 2026-12-08 직검수. 실제 화면의 고정 어미를 뺀 대체어를 넣고 목표어를 다시 친다.
const path = require('node:path');
const assert = require('node:assert/strict');
const {harness, root} = require('./helpers/mother-tongue-harness.cjs');
const courses = {
  fable: [
    [7,'degree','extent'],[9,'heat','warm'],[17,'hunt','look'],
    [28,'expense','cost'],[34,'adjust','adapt'],[38,'bore','drag'],
    [40,'compensate','make up'],[42,'reliability','consistency'],[44,'monitor','display'],
    [25,'participate','take part'],[4,'realize','fulfill',2],[10,'stress','emphasize',2],
  ],
  toeic: [
    [3,'designate','authorize'],[4,'affiliate','associate',2],[8,'projection','prediction'],
    [14,'forge','form'],[17,'safeguard','precaution',2],
  ],
  toefl: [[4,'hinder','impede'],[14,'execute','process']],
  gre: [[1,'eclipse','surpass'],[8,'fashion','produce'],[9,'plumb','probe']],
};
for (const [course, rows] of Object.entries(courses)) {
  const h = harness(path.join(root,'vocagoyang'+course+'.html'));
  h.state.fableOff = false;
  for (const [set, term, alt, si] of rows) {
    const li = set - (course === 'fable' ? 0 : 1);
    h.ctx.openLesson(li);
    const matches = w => w.term === term && (!si || w.si === si) && h.ctx.noteAlternatives(w).includes(alt);
    const ei = h.ctx.visEx(h.state.lessons[li]).findIndex(e=>e.words.some(matches));
    assert(ei >= 0, term+' ← '+alt);
    h.ctx.openExercise(ei);
    const s = h.state.session;
    for (let i=0; !matches(s.words[s.currentId]); i++) {
      assert(i<80,term);
      h.type(s.words[s.currentId].term);
      if (!s.answered) h.ctx.submit();
      h.ctx.nextCard();
    }
    const first=s.firstCorrect;
    h.type(alt);
    if (!s.answered && h.els.get('ainput').value) h.ctx.submit();
    assert(!s.answered && !s.copyMode && s.errors===0,term+' ← '+alt);
    const line=h.els.get('catSpeech').textContent;
    assert(/이 카드에서는|On this card/.test(line) && line.includes(term),term);
    h.type(term);
    if (!s.answered) h.ctx.submit();
    assert(s.answered && !s.errors && first===s.firstCorrect,term);
  }
  console.log(course,rows.length,'passed');
}
