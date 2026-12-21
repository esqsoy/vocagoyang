'use strict';
// Run built games with controllable interruptions. No real iOS voice is simulated.
const assert=require('node:assert/strict'),path=require('node:path');
const {harness,root}=require('../../tests/helpers/mother-tongue-harness.cjs');
const {ALL}=require('../../tests/helpers/courses.cjs');
for(const file of ALL){
  const h=harness(path.join(root,file));
  let opens=0,resumes=0,voiceResumes=0;
  h.ctx.window.webkitAudioContext=class {
    constructor(){this.state='suspended';opens++;}
    resume(){resumes++;this.state='running';return Promise.resolve();}
  };
  const synth=h.ctx.window.speechSynthesis;
  synth.paused=true;
  synth.resume=()=>{voiceResumes++;synth.paused=false;};
  const click=()=>{for(const fn of h.events['doc:click']||[])fn({type:'click',target:h.els.get('ainput')});};
  click();assert.equal(opens,0,'idle');
  h.start();h.ctx.setMuted(true);click();assert.equal(opens,0,'muted');
  h.ctx.setMuted(false);click();
  assert.equal(opens,1,file+' opens during exercise gesture');
  const ac=h.run('actx');
  assert.equal(resumes,1);click();assert.equal(resumes,1,'running');
  ac.state='interrupted';h.doc.hidden=true;click();assert.equal(resumes,1,'hidden');
  h.doc.hidden=false;click();assert.equal(resumes,2,'foreground gesture resumes interrupted audio');
  ac.state='interrupted';
  for(const fn of h.events['doc:input']||[])fn({type:'input',target:h.els.get('ainput')});
  assert.equal(resumes,3,'soft keyboard without keydown');
  ac.state='closed';click();assert.equal(opens,2,'restore closed context');
  const ac2=h.run('actx');ac2.state='suspended';
  ac2.resume=()=>{throw Error('blocked')};click();
  ac2.resume=()=>Promise.reject(Error('blocked'));click();
  assert.equal(voiceResumes,0,'no old speech on a tap');
  const s=h.state.session,w=s.words[s.currentId];
  h.type(w.term);if(!s.answered)h.ctx.submit();
  assert(s.answered&&!s.copyMode);
  assert.equal(voiceResumes,1,file+' resumes a paused speech queue before speaking');
  assert.equal(h.spoken.filter(u=>u.text.trim()).length,1);
  console.log('PASS',file);
}
