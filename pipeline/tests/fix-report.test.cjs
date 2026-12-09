'use strict';
// 고칠 점 남기기(pipeline/fix-report)를 여섯 교재의 실제 게임 흐름으로 본다(26.12.08 영신 "탄고고양참조해서 오류리포트 기능넣읍시다").
// 답 전에는 단추가 꺼져 있고, 정답이 보이면 켜지고, 누르면 저절로 넘어가지 않고, 남기면 카드 id·친 답이 남고,
// 창을 닫으면 다시 넘어가고, 처음 화면 줄에서 복사하면 보낸 것으로 바뀐다.
const assert=require('node:assert/strict'),path=require('node:path');
const {harness,root}=require('./helpers/mother-tongue-harness.cjs');
const KEY='goyang-fix-reports-v1';
const files=['vocagoyangfable.html','vocagoyangksat2027.html','vocagoyangebs2027.html','vocagoyangtoeic.html','vocagoyangtoefl.html','vocagoyanggre.html'];
const current=h=>{const s=h.state.session;return s.words[s.currentId];};
const rows=h=>JSON.parse(h.storage.get(KEY)||'[]');
const sheet=h=>{const kids=h.doc.body.children;return kids[kids.length-1];};
function pick(h,kind){
  const box=sheet(h),chips=box.children.find(c=>c.className==='fx-chips');
  const chip=chips.children.find(c=>c.textContent===kind);assert(chip,'종류 '+kind);chip.click();
  return box;
}
function leave(h,kind,memo){
  const box=pick(h,kind),ta=box.children.find(c=>c.className==='fx-memo');ta.value=memo||'';
  const row=box.children.find(c=>c.className==='fx-row');row.children.find(c=>c.textContent==='남기기').click();
}
(async()=>{
for(const file of files){
  const h=harness(path.join(root,file)),btn=h.els.get('fixBtn');
  assert(btn,file+': ⚑ 고칠 점 단추가 있다');
  // 내보내기 창은 본 적 없는 카드로 시작한다(맨 앞 단어가 늘 같지 않게 첫 연습).
  h.start();const s=h.state.session;
  assert.equal(btn.disabled,true,file+': 답하기 전에는 꺼져 있다(창에 정답이 보이므로)');

  // 1) 맞힌 카드: 켜짐 → 누르면 멈춤 → 남기기 → 다시 넘어감
  let w=current(h);h.type(w.term);if(!s.answered)h.ctx.submit();h.advance(0);
  assert.equal(btn.disabled,false,file+': 정답이 보이면 켜진다');
  const id=s.currentId;btn.click();
  assert.equal(h.ctx.fixReport.isOpen(),true,file+': 창이 열린다');
  h.advance(60000);
  assert.equal(s.currentId,id,file+': 창이 열려 있는 동안 저절로 넘어가지 않는다');
  h.ctx.nextCard();assert.equal(s.currentId,id,file+': 창이 열려 있으면 다음 카드로 가지 않는다');
  leave(h,'뜻','뜻 줄이 어색함');
  assert.equal(h.ctx.fixReport.isOpen(),false,file+': 남기면 창이 닫힌다');
  let r=rows(h);assert.equal(r.length,1,file+': 한 줄 남았다');
  assert.equal(r[0].id,w.savedCardId,file+': 카드 id는 모아둔 카드 id');
  assert.equal(r[0].kind,'뜻');assert.equal(r[0].memo,'뜻 줄이 어색함');assert.equal(r[0].answer,w.term);
  assert.equal(r[0].course,h.run('SAVED_COURSE'),file+': 교재 이름');assert(!('typed' in r[0]),file+': 맞힌 답은 친 답으로 남기지 않는다');
  assert(btn.classList.contains('on'),file+': 남긴 카드는 단추가 노랗다');
  h.advance(60000);
  assert.notEqual(s.currentId,id,file+': 창을 닫으면 다시 저절로 넘어간다');
  assert.equal(btn.disabled,true,file+': 다음 카드에서는 다시 꺼진다');

  // 2) 틀린 카드: 따라쓰기 중에도 켜지고, 친 답이 함께 남는다. 따라쓰기는 그대로다.
  // 틀린 답은 칸 수에 맞춘 z…(입력칸이 칸 수보다 길게 받지 않는 교재가 있다).
  w=current(h);h.type('z'.repeat(Math.max(2,w.term.replace(/[^A-Za-z]/g,'').length)));h.ctx.submit();h.advance(0);
  const typed=String(s.lastTyped||'').trim();assert(/^z+$/.test(typed),file+': 친 답을 기억한다');
  assert(s.copyMode,file+': 틀리면 따라쓰기');
  assert.equal(btn.disabled,false,file+': 틀린 답 뒤 정답이 보이면 켜진다');
  btn.click();
  const card=sheet(h).children.find(c=>c.className==='fx-card');
  assert(card.children.some(c=>c.className==='fx-typed'&&c.textContent==='내가 친 답: '+typed),file+': 창에 내가 친 답');
  leave(h,'내 답도 맞음','');
  r=rows(h);assert.equal(r.length,2);assert.equal(r[1].typed,typed,file+': 친 답이 남는다');assert.equal(r[1].kind,'내 답도 맞음');
  assert(s.copyMode,file+': 창을 닫아도 따라쓰기는 그대로');
  assert.equal(h.doc.activeElement,h.els.get('ainput'),file+': 창을 닫으면 따라쓰기 입력칸으로 돌아간다');

  // 3) 처음 화면: 모아둔 카드 앞 한 줄, 복사하면 보낸 것으로
  // 가짜 DOM은 innerHTML=""로 자식을 비우지 않아 그리기 전에 비운다.
  const grid=h.els.get('lessonGrid');grid.children=[];h.ctx.renderHome();
  const home=grid.children.find(c=>c.className==='fx-home');
  assert(home,file+': 처음 화면에 고칠 점 줄');
  const at=grid.children.indexOf(home);
  assert.match(grid.children[at+1].className,/saved-home/,file+': 모아둔 카드 바로 앞');
  assert(grid.children.slice(0,at).every(c=>/saved-search/.test(c.className)),file+': 앞에는 검색칸뿐');
  assert.match(home.children[0].children[0].textContent,/고칠 점 2개/);
  home.children.find(c=>c.className==='fx-c').click();await new Promise(res=>setImmediate(res));
  assert(rows(h).every(x=>x.sent),file+': 복사하면 보낸 것으로 표시');
  const txt=h.ctx.fixReportCore.text('보카고양',rows(h).map(x=>({...x,sent:0})),Date.now());
  assert.match(txt,/^✏️ 보카고양 고칠 점 2개/);assert(txt.includes('[친 답: '+typed+'] — 내 답도 맞음'),file+': 글에 친 답');
  grid.children=[];h.ctx.renderHome();assert(!grid.children.some(c=>c.className==='fx-home'),file+': 보낸 뒤에는 줄이 없다');
  console.log(`PASS ${file}: ${r[0].answer} · ${r[1].answer}`);
}
})().catch(e=>{console.error(e);process.exit(1);});
