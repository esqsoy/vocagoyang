"""Check the frozen by annotations against the exact five books at b0a0db7.
Run with python reviews/codex-motif-by-20261221/check.py from a full clone.
"""
import csv, collections, json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILE = Path(__file__).with_name('evidence.tsv')

def data(name):
 s=subprocess.check_output(['git','show','b0a0db7:vocagoyang'+name+'.html'],cwd=ROOT).decode('utf-8')
 return json.JSONDecoder().raw_decode(s.split("const DATA = ",1)[1])[0]
def cards(name):
 for l in data(name):
  for e in l['exercises']:
   for w in e['words']:
    yield l['lesson'],e['ex'],w
def gather(names):
 out={}
 for name in names:
  for n,j,w in cards(name):
   x=w['ex'].replace('{{BLANK}}',w['en'])
   if not re.search(r'\bby\b',x,re.I):continue
   out.setdefault(x,[]).append((name,n,j,w["en"],w["si"]))
 return out
T=gather(['fable','motif'])
H={x:ls for x,ls in gather(['toeic','toefl','gre']).items() if x not in T}

def items():
 for prefix, group in [('F',T),('H',H)]:
  for i,(sentence,refs) in enumerate(group.items(),1):
   for k,_ in enumerate(re.finditer(r'\bby\b', sentence, re.I),1):
    yield (prefix+str(i).zfill(3)+'-'+str(k),sentence, ' / '.join(f'{src} {s}-{e} {term}({si})' for src,s,e,term,si in refs))
rows = list(items())
with FILE.open(encoding='utf-8', newline='') as f:
 records = list(csv.DictReader(f,delimiter='\t'))
assert len(records)==len(rows)==404
counts = {'F': collections.Counter(),'H': collections.Counter()}
for (key,sentence,refs),row in zip(rows,records):
 assert (key,sentence,refs)==(row['id'],row['sentence'],row['cards']),key
 tag=row['group']
 assert re.fullmatch(r'[PTMARD][?]?|X',tag),key
 assert (row['note'] not in ('','-'))==(tag.endswith('?') or tag=='X'),key
 counts[key[0]][tag]+=1
for key,c in counts.items():
 print(key,dict(c), 'n',sum(c.values()),'PMA',sum(c[x] for x in 'PMA'),'TRD',sum(c[x] for x in 'TRD'),'unclear',sum(v for k,v in c.items() if k.endswith('?')))
