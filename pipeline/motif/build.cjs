#!/usr/bin/env node
'use strict';
/* MOTIF: pipeline/motif/motif.json에서 승인된 것(status approved)만 FABLE HTML의 MOTIF 블록에 넣는다.
   블록: /* MOTIF_START *\/ const MOTIF={단어:[{cards:[...],m:"문장"}]}; /* MOTIF_END *\/
   --check: 고치지 않고 같은지만 본다. */
const fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'../..'),check=process.argv.includes('--check');
const read=f=>fs.readFileSync(f,'utf8').replace(/\r\n/g,'\n');
const src=JSON.parse(read(path.join(__dirname,'motif.json')));
const map={};
for(const w of src.words){
  if(w.status!=='approved')continue;
  if(!w.word||!Array.isArray(w.groups)||!w.groups.length)throw new Error('motif.json: '+w.word+'에 groups가 없다');
  map[w.word]=w.groups.map(g=>{if(!Array.isArray(g.cards)||!(g.motif||g.motif===null))throw new Error('motif.json: '+w.word+' 그룹 꼴');return {cards:g.cards.map(String),m:g.motif};}); // motif:null은 예외 뜻(MOTIF를 띄우지 않음)
}
const file=path.join(root,'vocagoyangfable.html'),before=read(file);
const re=/\/\* MOTIF_START \*\/[\s\S]*?\/\* MOTIF_END \*\//;
if(!re.test(before))throw new Error('vocagoyangfable.html에 MOTIF 블록 표시가 없다');
const after=before.replace(re,()=>'/* MOTIF_START */\nconst MOTIF='+JSON.stringify(map)+';\n/* MOTIF_END */');
if(check){if(after!==before){console.error('motif: vocagoyangfable.html의 MOTIF가 motif.json과 다르다. node pipeline/motif/build.cjs');process.exit(1);}console.log('motif: 같음 ('+Object.keys(map).length+'단어)');}
else{if(after!==before)fs.writeFileSync(file,after);console.log('motif: '+Object.keys(map).length+'단어 넣음');}
