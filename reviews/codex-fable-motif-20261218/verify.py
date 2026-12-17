import json,sys,subprocess,re,collections
from pathlib import Path
base='41e2439'
here=Path(__file__).resolve().parent
root=here.parent.parent
import runpy,contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
 checks=runpy.run_path(str(root/'pipeline/deepcheck.py'))
reading_load=checks['reading_load']
is_function=checks['is_function']
def cards(name,before):
 file='vocagoyang'+name+'.html'
 s=subprocess.check_output(['git','show',base+':'+file],cwd=root).decode('utf8') if before else (root/file).read_text(encoding='utf8')
 d=json.JSONDecoder().raw_decode(s.split('const DATA = ',1)[1])[0]
 return [(l['lesson'],i,w) for l in d for i,e in enumerate(l['exercises'],1) for w in e['words']]
def metrics(rows):
 hits={'long':[],'slow':[]}
 for n,i,w in rows:
  name=(n,w['word'],w['si'])
  if len(w.get('c',''))>72:hits['long'].append(name)
  if reading_load(w)>(13 if is_function(w) else 12):hits['slow'].append(name)
 return {k:len(v) for k,v in hits.items()}
labels={'ex':'예문','tr':'해석','c':'해설','motifLink':'연결','motif':'의미꼴','motifHi':'강조'}
def view(w,fields):
 return '<br>'.join(labels[k]+'　'+w.get(k,'').replace('{{BLANK}}','**'+w['en']+'**').replace('|','\\|') for k in fields)
lines=['# 카드별 교정 대조표','','기준은 '+base+'다. 세트와 표제어 뒤 숫자는 각각 수록 위치와 뜻 번호다. 바뀐 항목만 표시한다. 굵은 글자는 입력하는 철자다.','']
for name in ('fable','motif'):
 old=cards(name,True);new=cards(name,False)
 assert len(old)==len(new)=={'fable':8497,'motif':3690}[name]
 lines+=['## '+name.upper(),'','| 세트 · 단어 · 뜻 | 이전 | 교정 |','|---|---|---|']
 counts=collections.Counter();changes=[]
 for (n,i,a),(m,j,b) in zip(old,new):
  assert (n,i)==(m,j)
  if a==b:continue
  fields={k for k in set(a)|set(b) if a.get(k)!=b.get(k)}
  assert fields<=labels.keys(),(n,a['word'],fields)
  keys=[k for k in labels if k in fields]
  counts.update(keys);changes.append(b)
  lines.append(f"| {n} · {b['word']} {b['si']} | {view(a,keys)} | {view(b,keys)} |")
 lines.append('')
 print(name,len(new),metrics(old),metrics(new),len(changes),counts, sum(1 for w in changes if w.get('fableSrc')))
 assert not any(metrics(new).values())
 if name=='fable':F={(w['word'],w['si'],w['en']):w for n,i,w in new if n<46 or n==50}
 else:
  linked=0
  for n,i,w in new:
   if 'fableSrc' not in w:continue
   linked+=1
   v=F[w['word'],w['fableSrc']['si'],w['en']]
   assert all(v.get(k)==w.get(k) for k in ('pos','en','tr','ex','meow')),(n,w['word'])
  assert linked==3528
  print('links',linked)
(here/'CHANGES.md').write_bytes(('\n'.join(lines)).encode())
