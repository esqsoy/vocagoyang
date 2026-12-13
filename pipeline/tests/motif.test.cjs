'use strict';
// MOTIF 단어장(26.12.09 영신): FABLE 안의 단어장을 따로 만든 책(vocagoyangmotif.html, 시험 단어장 엔진).
// 세트 원본은 pipeline/motif/book.py가 motif.json + FABLE 원본에서 만든다(손으로 고치지 않음).
// 정답 공개 때 해설 칸 맨 위에 MOTIF 문장(이 뜻의 성분 굵게)과 이어 주는 줄, MOTIF 밖 뜻은 'MOTIF 밖' 표시만.
const assert=require('node:assert/strict'),path=require('node:path'),fs=require('node:fs'),{execFileSync}=require('node:child_process');
const {harness,root}=require('./helpers/mother-tongue-harness.cjs');
execFileSync('python3',[path.join(root,'pipeline/motif/book.py'),'--check'],{stdio:'pipe'});
const src=JSON.parse(fs.readFileSync(path.join(root,'pipeline/motif/motif.json'),'utf8'));
for(const w of src.words){
  assert(['draft','checked','approved'].includes(w.status),w.word+': status');
  assert(w.motifs.length&&w.cards.length,w.word+': motifs·cards');
  for(const c of w.cards){
    assert(('fable' in c)!==('new' in c),w.word+': 카드는 fable(뜻 번호) 또는 new 하나');
    if(c.out)assert(!c.hi,w.word+': MOTIF 밖 뜻에는 hi를 두지 않는다');
    else{assert(Number.isInteger(c.motif??0)&&w.motifs[c.motif??0],w.word+': motif 번호');
      if(c.hi)assert(w.motifs[c.motif??0].includes(c.hi),w.word+': hi('+c.hi+')가 문장 안에 있다');}
  }
}
const h=harness(path.join(root,'vocagoyangmotif.html'));
const cards=h.state.lessons.flatMap(L=>L.exercises.flatMap(e=>e.words));
assert(cards.length,'MOTIF 단어장에 카드가 있다');
// 빈칸 정답은 표제어 꼴 그대로(26.12.10 영신 "인지부하를 올리는건 다 쳐냅시다"). 부득이하면 form으로 빈칸 옆 꼴 표시("부득이하게 써야한다면 B로").
for(const w of cards)assert(w.term.toLowerCase()===w.word.toLowerCase()||w.form,w.word+' '+w.si+': 답 '+w.term+'이 표제어 꼴이 아닌데 꼴 표시가 없다');
{const html=h.ctx.hoeCtxHtml({ex:"I haven't {{BLANK}} a brother.",term:'got',form:'과거분사'});
  assert(/<span class="blank-form"><span class="blanks">[\s\S]*<\/span><span class="form-tag">\(과거분사\)<\/span><\/span> a brother\./.test(html),'꼴 표시는 빈칸 바로 옆, 빈칸과 한 덩어리');
  assert(!h.ctx.hoeCtxHtml({ex:'Please {{BLANK}} my hand.',term:'hold'}).includes('form-tag'),'꼴 표시는 form이 있을 때만');}
console.log('PASS 빈칸 정답은 표제어 꼴, 부득이하면 빈칸 옆 꼴 표시');
// 구동사(26.12.10, 화면 A): 구동사 MOTIF 밑에 불변화사 MOTIF 꼬리줄, 이어 주는 줄은 그 밑.
{const html=h.ctx.rvMotif({word:'take off',term:'take off',motif:'떼어 내고 떠나다',motifSubWord:'off',motifSub:'붙어 있던 데서 떨어져 나가다',motifLink:'땅에서 떨어져 나가 날아오른다'});
  assert(/<b>take off<\/b>떼어 내고 떠나다<span class="mt-sub"><b>off<\/b>붙어 있던 데서 떨어져 나가다<\/span><span class="mt-link">/.test(html),'구동사 꼬리줄');
  assert(!h.ctx.rvMotif({word:'hold',term:'hold',motif:'손에 쥐고 놓지 않다'}).includes('mt-sub'),'꼬리줄은 구동사에만');
  for(const w of cards)if(w.motifSub)assert(w.motifSubWord&&w.motif,w.word+': 꼬리줄은 MOTIF 문장과 함께');}
// 꼬리줄은 같은 불변화사 MOTIF를 되풀이하고, 카드에서 켜지는 성분만 꼬리줄 안에서 굵게(26.12.11 Codex 검수 뒤 머레이).
{const tails={};for(const w of cards)if(w.motifSub){tails[w.motifSubWord]=tails[w.motifSubWord]||w.motifSub;assert.equal(w.motifSub,tails[w.motifSubWord],w.word+' '+w.si+': 꼬리줄은 불변화사 MOTIF 그대로');
  if(w.motifSubHi)assert(w.motifSub.includes(w.motifSubHi),w.word+': 꼬리줄 굵게는 꼬리줄 안 글자');}
 for(const [term,si,hi] of [['clean up',1,'끝까지'],['give up',1,'끝까지'],['look up',2,'아래에서 위로']]){
  const card=cards.find(w=>w.word===term&&w.si===si);assert(card&&card.motifSubHi===hi,term+' '+si+': 꼬리줄 속 굵게');}
 const lu=cards.find(w=>w.word==='look up'&&w.si===1);assert(lu&&lu.motifOut&&!lu.motifSub,'look up ① 찾아보다는 MOTIF 밖');
 const html=h.ctx.rvMotif({word:'give up',term:'give up',motif:'다 내주고 손을 떼다',motifSubWord:'up',motifSub:'아래에서 위로 끝까지',motifSubHi:'끝까지'});
 assert(html.includes('<span class="mt-sub"><b>up</b>아래에서 위로 <strong>끝까지</strong></span>'),'꼬리줄 굵게 그리기');}
// 새 세트에서 앞서 배운 불변화사 문장을 그대로 되살리고, 도입 전에는 쓰지 않는다.
{
  const seen=new Map();
  for(const w of cards){
    if(!w.word.includes(' ') && w.motif)seen.set(w.word,w.motif);
    if(w.motifSub)assert.equal(w.motifSub,seen.get(w.motifSubWord),w.word+' 앞에 불변화사의 원문이 없다');
  }
  for(const [name,part] of [['look into','into'],['come in','in'],['go over','over'],['break through','through']]){
    assert(cards.some(w=>w.word===name&&w.motifSubWord===part),name+' 꼬리줄');
  }
  for(const part of ['over','through'])assert.equal(cards.filter(w=>w.word===part&&w.si===1).length,1,part+' 중복');
}
console.log('PASS 구동사 불변화사 꼬리줄');
// 26.12.11 영신 "전부 추천대로"(팀 직검수 개선점): 갈래 카드는 다른 갈래 문장을 옅게, 같은 단어 앞 카드와 똑같은 MOTIF 줄은 옅게.
{for(const w of cards){const g=/^([ⅠⅡⅢⅣ]) /.exec(w.motif||'');
   if(g){assert(w.motifOther&&!w.motifOther.includes(w.motif),w.word+' '+w.si+': 갈래 카드에 다른 갈래 문장');}
   else assert(!w.motifOther,w.word+' '+w.si+': 갈래가 아니면 다른 갈래 줄 없음');}
 const m=cards.find(w=>w.word==='match'&&/^Ⅱ /.test(w.motif||''));assert(m&&/^Ⅰ /.test(m.motifOther),'match Ⅱ 카드에 Ⅰ 문장');
 const p=cards.filter(w=>w.word==='prime');assert(p.length===2&&p[1].motifOut&&p[1].motifOutType==='과학 용어'&&!/^Ⅰ/.test(p[0].motif),'prime ② 소수는 MOTIF 밖 과학 용어, 갈래 없음');
 const d=cards.find(w=>w.word==='draw'&&w.si===3);assert(d&&d.motifOutType==='유래 모름','draw ③ 무승부는 유래 모름');
 const a={word:'pairtest',term:'pairtest',si:1,motif:'같은 그림'},b={...a,si:2};
 assert(!h.ctx.rvMotif(a).includes(' rep"'),'처음 본 MOTIF 줄은 진하게');
 assert(h.ctx.rvMotif(b).includes('class="ov-motif rep"'),'같은 단어 앞 카드와 똑같은 줄은 옅게');
 assert(!h.ctx.rvMotif(a).includes(' rep"'),'처음 본 카드는 다시 그려도 진하게');
 assert(!h.ctx.rvMotif({...a,si:3,motifHi:'그림'}).includes(' rep"'),'굵게가 다르면 진하게');}
console.log('PASS 다른 갈래 문장, 되풀이 MOTIF 옅게');
assert(cards.every(w=>w.motif||w.motifOut),'모든 카드에 MOTIF 문장이나 MOTIF 밖 표시');
function reveal(li,ei,wi,typed){
  h.start(li,ei);const s=h.state.session;s.queue=[wi];h.ctx.nextCard();const w=s.words[s.currentId];
  if(typed){h.type(typed);h.ctx.submit();}else{h.type(w.term);if(!s.answered)h.ctx.submit();}
  return {w,html:h.els.get('reveal').innerHTML};
}
let seenOut=false,n=0;
h.state.lessons.forEach((L,li)=>h.ctx.visEx(L).forEach((e,ei)=>e.words.forEach((card,wi)=>{
  const {w,html}=reveal(li,ei,wi);n++;
  assert(/<div class="ov-c rv-note"><div class="ov-motif( out)?( with-c)?( rep)?">/.test(html),w.term+' '+w.si+': 해설 칸 맨 위');
  if(w.motifOther)assert(html.includes(`<span class="mt-other">${w.motifOther}</span>`),w.term+' '+w.si+': 다른 갈래 문장');
  if(w.motifOut){seenOut=true;assert(html.includes('MOTIF 밖')&&!html.includes('class="mt-k">MOTIF</span>'),w.term+': MOTIF 밖');}
  else{
    assert(html.includes(`<span class="mt-k">MOTIF</span><b>${w.word}</b>`),w.term+' '+w.si+': MOTIF 줄');
    if(w.motifHi)assert(html.includes(`<strong>${w.motifHi}</strong>`),w.term+': 이 뜻의 성분 굵게');
    if(w.motifLink)assert(html.includes(`<span class="mt-link">${w.motifLink}</span>`),w.term+': 이어 주는 줄');
  }
  if(wi===0){const bad=reveal(li,ei,wi,'q'.repeat(Math.max(2,w.term.replace(/[^A-Za-z]/g,'').length)));
    assert(h.state.session.copyMode&&bad.html.includes('ov-motif'),w.term+': 틀려도 MOTIF 줄');}
})));
console.log(`PASS MOTIF 단어장 ${n}장${seenOut?'(MOTIF 밖 포함)':''}`);
// 다른 시험 단어장에는 MOTIF 줄이 없다(같은 엔진).
const t=harness(path.join(root,'vocagoyangtoeic.html'));t.start();const ts=t.state.session,tw=ts.words[ts.currentId];t.type(tw.term);if(!ts.answered)t.ctx.submit();
assert(!t.els.get('reveal').innerHTML.includes('ov-motif'),'토익에는 MOTIF 줄이 없다');
console.log('PASS 토익에는 MOTIF 줄 없음');
