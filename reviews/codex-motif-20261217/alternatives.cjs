const {harness}=require('../../pipeline/tests/helpers/mother-tongue-harness.cjs');
const h=harness(process.argv[2]||'vocagoyangmotif.html');
const {ctx}=h, rows=[],fail=[];
for(const [li,L] of h.state.lessons.entries()){
 if(L.kind==='saved')continue;
 for(const [ei,e] of ctx.visEx(L).entries()){
  for(const [wi,w] of e.words.entries()){
   const norm=t=>t.replace(/\s/g,'').toLowerCase();
   for(const t of ctx.noteAlternatives(w)){
    if(norm(t).length!==norm(w.term).length||ctx.isAliasHit(t,w)||ctx.isCorrect(t,w.term)||ctx.isSpellingVariant(t,w.term))continue;
    for(const typed of new Set([t,norm(t)])){
     h.start(li,ei);
     const s=h.state.session;
     s.queue=[wi];ctx.nextCard();
     if(s.words[s.currentId].term!==w.term)throw Error('unexpected card '+w.term);
     h.type(typed);
     if(!s.answered&&!s.hintLevel)ctx.submit();
     const id=[L.lesson,w.term,w.si,typed];
     if(s.answered||s.copyMode||s.errors||!s.hintLevel){fail.push([...id,'prompt']);continue;}
     h.type(w.term);
     if(!s.answered)ctx.submit();
     if(!s.answered||s.copyMode||s.errors)fail.push([...id,'target']);
     rows.push(id);
    }
   }
  }
 }
}
console.log(JSON.stringify({tests:rows.length,cards:new Set(rows.map(t=>t.slice(0,3).join('/'))).size,holdOn:rows.filter(t=>t[1]==='hold on'),fail:fail.slice(0,12),failed:fail.length}));
if(fail.length||!rows.length||(!process.argv[2]&&!rows.some(t=>t[1]==='hold on'&&t[3]==='hang on')))process.exitCode=1;
