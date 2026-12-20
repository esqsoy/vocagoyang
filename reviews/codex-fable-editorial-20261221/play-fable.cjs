const fs=require('fs'),path=require('path'),{chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const root=path.resolve(__dirname,'../..');
(async()=>{
const browser=await chromium.launch({executablePath:process.env.PW_CHROMIUM||'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
try{
const p=await browser.newPage({viewport:{width:390,height:844},reducedMotion:'reduce'});
const errors=[];p.on('pageerror',e=>errors.push(e.message));
await p.route('**/*',r=>{let file=path.basename(new URL(r.request().url()).pathname);return file==='vocagoyangfable.html'?r.fulfill({path:path.join(root,file),contentType:'text/html; charset=utf-8'}):r.abort()});
await p.goto('https://test.invalid/vocagoyangfable.html');
await p.evaluate(()=>{setMuted(true);if(state.levelB1)document.querySelector('#levelBtn').click();window.audit={n:0,stamps:0,lessons:[],problems:[],screens:[]};openLesson(0);openExercise(0)});
for(let li=0;li<51;li++){
let data=await p.evaluate(async li=>{
const wait=ms=>new Promise(r=>setTimeout(r,ms)),el=id=>document.getElementById(id);
const L=state.lessons[li],ex=visEx(L),start=audit.n;
for(let ei=0;ei<ex.length;ei++){
const s=state.session;if(state.li!==li||state.ei!==ei||!el('gameScreen').classList.contains('active'))throw Error(JSON.stringify([li,ei,state.li,state.ei,s?.exercise?.title]));
let count=0;
while(el('gameScreen').classList.contains('active')){
if(++count>s.words.length+1)throw Error('loop '+li+' '+ei);
const w=s.words[s.currentId],a=el('ainput'),typ=w.term;
a.value=typ;a.dispatchEvent(new Event('input',{bubbles:true}));if(!s.answered)submit();
if(!s.answered||s.errors||s.copyMode)throw Error(JSON.stringify([li,ei,w.term,s.errors,s.copyMode]));
const ans=document.querySelector('#hoeCtx .answer-spoken')?.textContent;
if(!ans||document.documentElement.scrollWidth>innerWidth+2)audit.problems.push([li,ei,w.term,ans,document.documentElement.scrollWidth]);
audit.n++;doNext();
}
if(count!==ex[ei].words.length||!el('sumScreen').classList.contains('active'))throw Error('incomplete '+li+' '+ei);
el('roar')?.click();if(el('msFx'))msClose();
if(ei<ex.length-1)el('nextEx').click();
if(ei%5===0)await wait(5);
}
for(let i=0;i<160&&!el('stFx');i++){if(el('msFx'))msClose();await wait(50)}
if(!el('stFx'))throw Error('no stamp '+li);
await wait(950);el('stFx').click();if(!stHas(L))throw Error('no stamp saved');
audit.stamps++;audit.lessons.push([li,ex.length,audit.n-start,clearedExercises()]);
if(li<50)el('nextEx').click();
return audit.lessons.at(-1)
},li);console.log(data.join(' '));}
await p.waitForSelector('#fEnd');await p.waitForFunction(()=>!feState.building);
const result=await p.evaluate(()=>{for(let i=0;i<20&&!document.querySelector('#feDone');i++)feNext();audit.badge=document.querySelector('.fe-badge').textContent;audit.progress=[clearedExercises(),totalExercises()];document.querySelector('#feDone').click();return audit});
await p.reload();result.reload=await p.evaluate(()=>[clearedExercises(),totalExercises(),state.lessons.filter(L=>L.kind!=='saved'&&stHas(L)).length]);result.errors=errors;
fs.writeFileSync(path.join(__dirname,'fable.json'),JSON.stringify(result,null,2));console.log(result.n,result.progress,result.reload,errors.length);if(result.n!==8497||result.stamps!==51||result.problems.length||errors.length||result.progress[0]!==result.progress[1]||result.reload[0]!==result.progress[0]||result.reload[2]!==51)process.exitCode=1
}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
