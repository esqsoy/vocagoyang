#!/usr/bin/env node
/* 고칠 점 남기기: 같이 쓰는 파일(runtime.js·style.css)과 이 게임 config.json을 대상 파일의 표시 사이에 넣는다.
   대상은 config.json의 targets(여러 파일) 또는 target(한 파일, 탄고고양 옛 꼴).
   --check: 대상 파일이 지금 파일들과 같은지만 본다(고치지 않음). */
const fs=require('fs'),path=require('path');
const here=__dirname,root=path.resolve(here,'../..');
const cfg=JSON.parse(fs.readFileSync(path.join(here,'config.json'),'utf8'));
const targets=Array.isArray(cfg.targets)?cfg.targets:[cfg.target];
// Git이 CRLF로 꺼내도 결과는 LF로 맞춘다.
const read=f=>fs.readFileSync(f,'utf8').replace(/\r\n/g,'\n');
const css=read(path.join(here,'style.css')).trim();
const js=read(path.join(here,'runtime.js')).trim();
const conf={game:cfg.game,kinds:cfg.kinds,storageSuffix:cfg.storageSuffix};
const blocks=[
  ['/*FIX_REPORT_STYLE_START*/','/*FIX_REPORT_STYLE_END*/','\n'+css+'\n'],
  ['/*FIX_REPORT_JS_START*/','/*FIX_REPORT_JS_END*/','\nvar FIX_REPORT_CONFIG='+JSON.stringify(conf)+';\n'+js+'\n'],
];
const check=process.argv.includes('--check');let bad=0;
for(const rel of targets){
  if(!rel)throw new Error('config.json에 targets(또는 target)가 없다');
  const target=path.join(root,rel);
  let html=read(target),out=html;
  for(const [a,b,body] of blocks){
    const i=out.indexOf(a),j=out.indexOf(b);
    if(i<0||j<0||j<i||out.indexOf(a,i+1)>=0)throw new Error('표시가 없거나 둘 이상: '+a+' '+b+' in '+rel);
    out=out.slice(0,i+a.length)+body+out.slice(j);
  }
  if(check){
    if(out!==html){console.error('fix-report: '+rel+'가 공용 파일과 다르다. node pipeline/fix-report/build.cjs 로 다시 넣어라');bad++;}
    else console.log('fix-report: '+rel+' 공용 파일과 같음');
  }else{if(out!==html)fs.writeFileSync(target,out);console.log('fix-report: '+rel+'에 넣음');}
}
if(bad)process.exit(1);
