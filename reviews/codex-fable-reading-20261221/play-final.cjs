const fs=require('fs'),path=require('path'),{chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const root=path.resolve(__dirname,'../..'),results=[];
(async()=>{
const browser=await chromium.launch({executablePath:process.env.PW_CHROMIUM||'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
try{
for(const name of ['fable']){
const file='vocagoyang'+name+'.html',p=await browser.newPage({viewport:{width:390,height:844},reducedMotion:'reduce'});
const errors=[];p.on('pageerror',e=>errors.push(e.message));
try{
await p.route('**/*',r=>path.basename(new URL(r.request().url()).pathname)===file?r.fulfill({path:path.join(root,file),contentType:'text/html; charset=utf-8'}):r.abort());
await p.goto('https://test.invalid/'+file);
let result=await p.evaluate(async()=>{
setMuted(true);if(state.levelB1)document.querySelector('#levelBtn').click();if(state.fableOff)document.querySelector('#fableBtn')?.click();if(!state.prevOn)document.querySelector('#prevBtn')?.click();
let calendarSets=0,n=0,exercises=0,bad=[],missing=0;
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
if(!document.querySelector('#hoeCtx .answer-spoken')?.textContent.trim())missing++;
if([0,3,5].includes(L.lesson))calendarSets++;
n++;if(typeof doNext==='function')doNext();else{cancelPendingAdvance();nextCard()}
}
if(count!==e.words.length)bad.push([li,ei,count,e.words.length]);
exercises++;document.querySelector('#roar.show')?.click();if(document.querySelector('#msFx'))msClose();
if(ei%7===0)await new Promise(r=>setTimeout(r,1));
}
}
return {calendarSets,n,exercises,bad,missing,progress:[clearedExercises(),totalExercises()]}
});
await p.reload();result.reload=await p.evaluate(()=>[clearedExercises(),totalExercises()]);console.log(name,JSON.stringify(result),errors.length);results.push({name,...result,errors:errors.slice(0,4)})
}catch(e){console.log(name,e.message);results.push({name,error:e.message})}
finally{await p.close();fs.writeFileSync(path.join(__dirname,'final-cards.json'),JSON.stringify(results,null,2))}
}
}finally{await browser.close()}
if(results.some(r=>r.error||r.errors.length||r.bad.length||r.missing||r.progress[0]!==r.progress[1]||r.calendarSets!==551||r.n!==8506||r.exercises!==781||r.exercises!==r.progress[1]||r.reload[0]!==r.progress[1]||r.reload[1]!==r.progress[1]))process.exitCode=1;
})();
