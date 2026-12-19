const fs=require('fs'),path=require('path'),{chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const root=path.resolve(__dirname,'../..'),results=[];
(async()=>{
const browser=await chromium.launch({executablePath:process.env.PW_CHROMIUM||'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
try{
for(const name of ['motif']){
const file='vocagoyang'+name+'.html',p=await browser.newPage({viewport:{width:390,height:844},reducedMotion:'reduce'});
const errors=[];p.on('pageerror',e=>errors.push(e.message));
try{
await p.route('**/*',r=>path.basename(new URL(r.request().url()).pathname)===file?r.fulfill({path:path.join(root,file),contentType:'text/html; charset=utf-8'}):r.abort());
await p.goto('https://test.invalid/'+file);
let result=await p.evaluate(async()=>{
setMuted(true);if(state.fableOff)document.querySelector('#fableBtn')?.click();if(!state.prevOn)document.querySelector('#prevBtn')?.click();
const expected=new Map(DATA.flatMap(l=>l.exercises.flatMap(e=>e.words.map(w=>[w.word+'|'+w.si,w])))),seen=new Set();let added=0,n=0,exercises=0,bad=[],missing=0;
for(const [li,L] of state.lessons.entries()){
if(L.kind==='saved')continue;
openLesson(li);
for(const [ei,e] of visEx(L).entries()){
startExercise(ei);const s=state.session;
let count=0;
while(document.querySelector('#gameScreen.active')){
if(++count>s.words.length+1)throw Error('loop '+li+' '+ei);
let w=s.words[s.currentId],a=document.querySelector('#ainput');
a.value=w.term;a.dispatchEvent(new Event('input',{bubbles:true}));if(!s.answered)submit();
if(!s.answered||s.errors||s.copyMode)throw Error(JSON.stringify([li,ei,w.term,s.errors,s.copyMode]));
const id=w.word+'|'+w.si,v=expected.get(id),box=document.querySelector('#reveal .ov-motif');
if(!v||seen.has(id))throw Error('Card key '+id);
seen.add(id);
if(!box?.textContent.trim())missing++;
else{
 const same=(a,b)=>String(a||'').replace(/\s/g,'')===String(b||'').replace(/\s/g,'');
 const check=(a,b,k)=>{if(!same(a,b))throw Error(JSON.stringify([id,k,a,b]))};
 const txt=s=>box.querySelector(s)?.textContent;
 if(v.motifOut) {
   check(txt('.mt-type'),v.motifOutType,'exception');
   check(box.textContent,'MOTIF 밖'+(v.motifOutType||'')+v.motifLink,'reason');
 } else {
   check(txt(':scope > strong'),v.motifHi,'hi');
   check(txt('.mt-other'),v.motifOther,'other');
   check(txt('.mt-link'),v.motifLink,'link');
   check(txt('.mt-sub strong'),v.motifSubHi,'tailHi');
   check(txt('.mt-sub'),(v.motifSubWord||'')+(v.motifSub||''),'tail');
   const main=Array.from(box.childNodes).filter(n=>n.nodeType===3||n.matches('strong,.mt-br')).map(n=>n.textContent).join('');
   check(main,v.motif,'motif');
 }
}
if(L.lesson>=7&&L.lesson<=14)added++;
n++;if(typeof doNext==='function')doNext();else{cancelPendingAdvance();nextCard()}
}
if(count!==e.words.length)bad.push([li,ei,count,e.words.length]);
exercises++;document.querySelector('#roar.show')?.click();if(document.querySelector('#msFx'))msClose();
if(ei%7===0)await new Promise(r=>setTimeout(r,1));
}
}
if(seen.size!==expected.size)throw Error("coverage");return {checked:seen.size,added,n,exercises,bad,missing,progress:[clearedExercises(),totalExercises()]}
});
await p.reload();result.reload=await p.evaluate(()=>[clearedExercises(),totalExercises()]);console.log(name,JSON.stringify(result),errors.length);results.push({name,...result,errors:errors.slice(0,4)})
}catch(e){console.log(name,e.message);results.push({name,error:e.message})}
finally{await p.close();fs.writeFileSync(path.join(__dirname,'motif.json'),JSON.stringify(results,null,2))}
}
}finally{await browser.close()}
if(results.some(r=>r.error||r.errors.length||r.bad.length||r.missing||r.progress[0]!==r.progress[1]||r.added!==122||r.n!==3690||r.exercises!==522||r.reload[0]!==522||r.reload[1]!==522))process.exitCode=1;
})();
