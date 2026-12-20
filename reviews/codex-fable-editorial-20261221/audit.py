"""Run at the repository root to reproduce the comparison and the two reading maps."""
from pathlib import Path
import json,re,collections,sys
here=Path(__file__).resolve().parent
def data(name):
 return json.JSONDecoder().raw_decode(Path('vocagoyang'+name+'.html').read_text(encoding='utf8').split("const DATA = ",1)[1])[0]
def cards(name='fable'):
 for l in data(name):
  for e in l['exercises']:
   for w in e['words']:yield l['lesson'],e['ex'],w
f=list(cards())
def ex(w):return w.get('ex','').replace('{{BLANK}}',w['en'])
def out(i,full=True):
 n,j,w=f[i];print(i,n,j,w['word'],w['ko'],ex(w),w.get('tr','') if full else '',w.get('c','') if full else '',w.get('meow','') if full else '')
import subprocess
d=json.JSONDecoder().raw_decode(subprocess.check_output(['git','show','1d32c98:vocagoyangfable.html']).decode().split('const DATA = ',1)[1])[0]
old=[w for l in d for e in l['exercises'] for w in e['words']]
diff=[i for i,(n,j,w) in enumerate(f) if old[i]!=w]
W=collections.defaultdict(list)
for n,j,w in f:W[w['word'].lower()].append(w['ko'])
K,E=[collections.Counter(w['en'].lower().strip() for n,j,w in cards(name)) for name in ('ksat2027','ebs2027')]

assert len(f)==8497 and len(W)==6198
def save(filename,lines):
 (here/filename).write_bytes(('\n'.join(lines)+'\n').encode('utf8'))
def key(w):
 return w['word'].lower()
def cell(x):
 return x.replace('|','\\|').replace('\n',' ')
lines=['# 책 사이의 어휘 빈자리','','마더텅과 EBS의 HTML DATA 안에서 en을 소문자로 바꾸고 앞뒤 공백만 제거했다. FABLE의 word와 대조했다. 표제어가 같은 경우에도 뜻은 따로 확인해야 한다. 중복 출제와 구 표현도 포함하므로 지문 빈도나 독해율로 읽으면 안 된다.','','| 비교 | 서로 다른 표기 | 카드 | FABLE에 같은 표기가 없음 | 해당 카드 |','|---|---:|---:|---:|---:|']
for name,m in [('마더텅',K),('EBS',E)]:
 lines.append(f"| {name} | {len(m):,} | {sum(m.values()):,} | {len(m.keys()-W.keys()):,} | {sum(v for k,v in m.items() if k not in W):,} |")
lines+=['','## 뜻을 먼저 검토할 표제어','','| 단어 | 마더텅 | EBS | FABLE 뜻 줄 | 다른 두 책의 뜻 줄 |','|---|---:|---:|---|---|']
gloss=collections.defaultdict(list)
for name in ('ksat2027','ebs2027'):
 for n,j,w in cards(name):gloss[w['en'].lower().strip()].append(w['ko'])
for term in 'agent objective interest draw'.split():
 lines.append(f"| {term} | {K[term]} | {E[term]} | {cell(' · '.join(dict.fromkeys(W[term])))} | {cell(' · '.join(dict.fromkeys(gloss[term])))} |")
lines+=['','## 단일 철자 후보','','알파벳 한 단어이고 두 책 합계 세 장 이상만 나열했다. 파생어·활용형이 섞여 있으며 표에 든 것만으로 채택하지 않는다.','','|표기|마더텅|EBS|겹치는 뜻 포함 원문|','|---|---:|---:|---|']
missing=sorted((x for x in K.keys()|E.keys() if x not in W and re.fullmatch('[a-z]+',x) and K[x]+E[x]>=3),key=lambda x:(-K[x]-E[x],x))
for x in missing:lines.append(f"| {x} | {K[x]} | {E[x]} | {cell(' · '.join(dict.fromkeys(gloss[x])))} |")
save('POOL.md',lines)
def repeats(records):
 g=collections.defaultdict(list)
 for i,w in enumerate(records):
  if f[i][0]!=46:g[ex(w).lower()].append(i)
 return [idx for idx in g.values() if len(idx)>1]
after=[w for n,j,w in f]
def location(i):return str(f[i][0])+' · '+after[i]['word']
def render(w):
 x=ex(w)
 return x[0].upper()+x[1:]
lines=['# 반복과 문형 지도','','46세트의 95장은 앞의 같은 표제어·같은 문장을 모두 확인했다. 중복과 문형 대조에서 제외하고 마지막 세트별 집계에는 포함했다. 대소문자를 무시하고 칸을 채운 문장 전체를 대조했다.','','|두 위치|기존 문장|두 번째 위치의 현재 문장|','|---|---|---|']
for i,j in repeats(old):
 lines.append(f"| {location(i)} / {location(j)} | {render(old[i])} | {render(after[j]) if old[j]!=after[j] else '유지'} |")
assert len(repeats(old))==14 and len(repeats(after))==8
assert all(any(a<46 and ex(t)==ex(w) and key(t)==key(w) for a,b,t in f) for n,j,w in f if n==46)
lines+=['','## 다른 표제어에서 같은 꼴이 보이는가','','46세트를 빼고 각 패턴을 포함한 카드 수를 셌다. 밑줄 자리에 해당 표현이 들어가는 카드도 포함한다. 문자열 일치라서 품사와 뜻을 확정하는 빈도는 아니다. 예를 들어 lead to에는 길이 로마로 이어지는 예도 들어간다. 같은 표제어의 여러 뜻은 표제어 수에서 한 번만 센다.','','|검색한 꼴|이전 카드|현재 카드|서로 다른 표제어|실제 예문 두 곳|','|---|---:|---:|---:|---|']
patterns={'enough to':r'enough to','too … to':r'too (?:[a-z]+ ){1,3}to','so that':r'so that','so … that':r'so (?:[a-z]+ ){1,4}that','if … had':r'if [a-z ]{1,32}had', 'not only':r'not only','whose':r'whose','in which':r'in which','between … and':r'between [a-z ]{1,35} and','by + 숫자':r'by (?:[$]?[0-9]+|one|two|three|four|five|ten)','from … to':r'from [a-z0-9$ ]{1,27} to','take … into account':r'take [a-z ]{0,28}into account','draw … conclusion(s)':r'draw [a-z ]{0,26}conclusions?','lead to / result in 계열':r'(?:lead(?:s)? to|led to|result(?:s|ed)? in)','result from / stem from 계열':r'(?:result(?:s|ed)? from|stem(?:s|med)? from)'}
for label,p in patterns.items():
 def select(ws):return [i for i,w in enumerate(ws) if f[i][0]!=46 and re.search(r'\b'+p+r'\b',ex(w),re.I)]
 hits=select(after)
 samples=list(dict.fromkeys(hits[:1]+hits[-1:]))
 lines.append(f"| {label} | {len(select(old))} | {len(hits)} | {len(set(key(after[i]) for i in hits))} | "+'<br>'.join(location(i)+' · '+render(after[i]) for i in samples)+' |')
lines+=['','## 전권 위치별 확인','','|세트|카드|수정|영어 예문 변경|수정 표제어|','|---|---:|---:|---:|---|']
for n in range(51):
 idx=[i for i in diff if f[i][0]==n]
 lines.append(f"| {n} | {sum(a==n for a,b,t in f)} | {len(idx)} | {sum(old[i]['ex']!=after[i]['ex'] for i in idx)} | "+', '.join(after[i]['word'] for i in idx)+' |')
save('MAP.md',lines)
print(len(missing),len(diff),len({key(after[i]) for i in diff}))
