'use strict';
// 실제 게임 스크립트와 가상 시계. 일시정지는 자동 진행만 막고 다음 카드에서 풀린다.
const assert=require('node:assert/strict'),path=require('node:path');
const {harness,root}=require('./helpers/mother-tongue-harness.cjs');
for(const course of ['fable','motif','ksat2027','ebs2027','toeic','toefl','gre']){
  const h=harness(path.join(root,'vocagoyang'+course+'.html'));
  const button=h.els.get('readPause');
  const pressP=(extra={})=>{
    for(const f of h.events['doc:keydown'])f({key:'p',target:h.els.get('ainput'),preventDefault(){},stopPropagation(){},...extra});
  };
  h.start();
  const s=h.state.session,current=()=>s.words[s.currentId];
  function answer(){
    h.type(current().term);
    if(!s.answered || s.copyMode)h.ctx.submit();
    h.advance(0);
    assert(s.answered&&!s.copyMode);
    assert.equal(button.hidden,false);
  }
  assert.equal(button.hidden,true);
  pressP();assert(!s.readPaused);
  answer();
  const first=s.currentId, attempts=s.attempts;
  pressP({ctrlKey:true});pressP({repeat:true});pressP({isComposing:true});
  assert(!s.readPaused);
  button.click();
  assert.equal(button.getAttribute('aria-pressed'),'true');
  h.advance(60000);assert.equal(s.currentId,first);
  // 담기와 고칠 점 창 닫기는 평소에 타이머를 다시 거는 경로다.
  h.els.get('catSubmit').click();
  h.advance(60000);assert.equal(s.currentId,first);
  h.els.get('fixBtn').click();
  assert(h.ctx.fixReport.isOpen());
  pressP();assert(s.readPaused);
  const sheet=h.doc.body.children.at(-1);
  h.fire(sheet,'keydown',{key:'Escape'});
  assert(!h.ctx.fixReport.isOpen());
  h.advance(60000);assert.equal(s.currentId,first);
  assert.equal(s.attempts,attempts);
  if(h.ctx.doNext)h.ctx.doNext();else h.ctx.advanceRevealed();
  assert.notEqual(s.currentId,first);assert(!s.readPaused);
  assert(button.hidden);assert.equal(button.getAttribute('aria-pressed'),'false');

  // 따라쓰기를 끝내기 전에는 자동으로 넘어가지 않으므로 버튼도 숨긴다.
  h.type('z'.repeat(Math.max(2,current().term.replace(/[^a-z]/gi,'').length)));
  h.ctx.submit();h.advance(0);assert(s.copyMode);assert(button.hidden);
  pressP();assert(!s.readPaused);
  answer();
  const second=s.currentId;
  pressP();assert(s.readPaused);
  h.advance(60000);assert.equal(s.currentId,second);
  button.click();assert(!s.readPaused);
  h.advance(200);assert.equal(s.currentId,second);
  h.advance(60000);assert.notEqual(s.currentId,second);
  assert(button.hidden);
  answer();button.click();h.els.get('exitBtn').click();
  h.start();assert(button.hidden);assert(!h.state.session.readPaused);
  // 읽기 시간이 끝나도 재생 중인 발음을 기다린다. 그 사이에 멈춰도 넘어가지 않는다.
  const a=harness(path.join(root,'vocagoyang'+course+'.html'),{},{manualSpeech:true});
  a.start();
  const game=a.state.session,id=game.currentId,w=game.words[id];
  a.type(w.term);
  const delay=a.ctx.revealDelay?.(w)??a.ctx.mtRevealDelay?.(w)??1500;
  a.advance(delay-200);
  a.fire('hoeCtx','click',{type:'click',target:a.blank});
  const replay=a.spoken.at(-1);replay.onstart();
  a.advance(300);assert(a.run('ipaEffectGate'));
  a.els.get('readPause').click();
  assert(!a.run('ipaEffectGate'));
  replay.onend();a.advance(60000);assert.equal(game.currentId,id);
  console.log('PASS',course);
}
