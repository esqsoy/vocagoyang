'use strict';
// MOTIF(26.12.09 영신): 뜻이 여럿인 단어의 의미꼴 한 줄이 그 단어의 모든 FABLE 뜻 카드에서 정답이 보일 때 뜬다.
// 맞힌 카드·틀린 카드(따라쓰기) 모두, 해설 칸 맨 위(26.12.09 영신). MOTIF가 없는 단어에는 뜨지 않는다.
const assert=require('node:assert/strict'),path=require('node:path'),fs=require('node:fs'),{execFileSync}=require('node:child_process');
const {harness,root}=require('./helpers/mother-tongue-harness.cjs');
execFileSync(process.execPath,[path.join(root,'pipeline/motif/build.cjs'),'--check'],{stdio:'pipe'});
const src=JSON.parse(fs.readFileSync(path.join(root,'pipeline/motif/motif.json'),'utf8'));
const approved=src.words.filter(w=>w.status==='approved');
assert(approved.some(w=>w.word==='cast'),'cast는 영신이 정한 첫 MOTIF');
for(const w of src.words){
  assert(['approved','draft'].includes(w.status),w.word+': status');
  assert(w.groups.length&&w.groups.every(g=>(g.motif||g.motif===null)&&g.cards.length)&&w.groups.some(g=>g.motif),w.word+': 그룹마다 문장(예외는 null)과 카드, 문장 하나 이상');
  const cards=w.groups.flatMap(g=>g.cards);assert.equal(new Set(cards).size,cards.length,w.word+': 한 카드는 한 그룹에만');
}
const h=harness(path.join(root,'vocagoyangfable.html'));
// 뜻 번호로 고르기(뿌리가 다른 뜻은 그룹이 둘): 연결·접사 과정 카드는 x:뜻 번호.
h.run('MOTIF.__t=[{cards:["1","x:1"],m:"가"},{cards:["2"],m:"나"}]');
assert.equal(h.run('motifFor({word:"__t",si:1})'),'가');assert.equal(h.run('motifFor({word:"__t",si:2})'),'나');
assert.equal(h.run('motifFor({word:"__t",si:2,constructionId:"c"})'),null,'연결 카드의 2번은 따로 적어야 뜬다');
assert.equal(h.run('motifFor({word:"__t",si:1,constructionId:"c"})'),'가');
// 예외 뜻(m:null)은 문장이 하나뿐이어도 띄우지 않고, 적지 않은 카드는 그 하나의 문장(26.12.09 영신 "예외적 뜻은 아예 따로").
h.run('MOTIF.__u=[{cards:["1","2"],m:"다"},{cards:["3"],m:null}]');
assert.equal(h.run('motifFor({word:"__u",si:3})'),null,'예외 뜻은 MOTIF 없음');
assert.equal(h.run('motifFor({word:"__u",si:2})'),'다');assert.equal(h.run('motifFor({word:"__u",si:1,constructionId:"c"})'),'다','적지 않은 연결 카드는 하나뿐인 문장');
h.run('delete MOTIF.__u');h.run('delete MOTIF.__t');
function find(pred){
  for(let li=0;li<h.state.lessons.length;li++){const vis=h.ctx.visEx(h.state.lessons[li]);
    for(let ei=0;ei<vis.length;ei++){const wi=vis[ei].words.findIndex(pred);if(wi>=0)return {li,ei,wi,w:vis[ei].words[wi]};}}
  throw Error('카드 없음');
}
function reveal(place,typed){
  h.start(place.li,place.ei);const s=h.state.session;s.queue=[place.wi];h.ctx.nextCard();
  const w=s.words[s.currentId];assert.equal(w.si,place.w.si);
  if(typed){h.type(typed);h.ctx.submit();}else{h.type(w.term);if(!s.answered)h.ctx.submit();}
  return h.els.get('reveal').innerHTML;
}
for(const word of approved){
  const m=word.groups.find(g=>g.motif).motif;
  for(const si of word.groups.filter(g=>g.motif).flatMap(g=>g.cards).filter(k=>!k.startsWith('x:')).map(Number)){
    const place=find(w=>(w.word||w.term)===word.word&&(w.si||1)===si);
    const good=reveal(place);
    const motif=word.groups.find(g=>g.cards.includes(String(si))).motif;
    assert(good.includes(`<span class="mt-k">MOTIF</span><b>${word.word}</b>${motif}</div>`),word.word+' '+si+': 맞히면 MOTIF 줄');
    assert(/<div class="ov-c rv-note"><div class="ov-motif( with-c)?">/.test(good),word.word+' '+si+': 해설 칸 맨 위');
    const bad=reveal(place,'q'.repeat(Math.max(2,word.word.length)));
    assert(h.state.session.copyMode&&bad.includes('ov-motif'),word.word+' '+si+': 틀려도 MOTIF 줄');
  }
  console.log('PASS MOTIF '+word.word+' · '+m);
}
const plain=find(w=>!h.run('MOTIF')[w.word||w.term]&&w.tr);
assert(!reveal(plain).includes('ov-motif'),'MOTIF가 없는 단어에는 줄이 없다');
console.log('PASS MOTIF 없는 카드: '+plain.w.term);
