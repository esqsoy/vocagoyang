#!/usr/bin/env python3
"""완성도 전수 검사 — 4절(중의성)·exaudit(어휘) 밖의 기준들 (26.9.17)
   A1 si/sn 무결성 · A2 IPA 일관성 · A3 pos↔빈칸 자리 · A5 예문 교차 중복 · A6 형식 규칙 · A7 빈칸 어미 · A8 읽기량
   (A4 tr↔뜻 대응은 설계에 실패해 폐기 — 아래 주석)
사용: python3 pipeline/deepcheck.py [--list A3 A4 ...] [--course 시험id | --src 폴더]
  --course toeic: 시험 단어장 원본(pipeline/exam/toeic/setNN.json)을 본다. --src로 다른 원본 폴더(개발용 fixture)를 줄 수 있다.
  시험 단어장은 세트 번호와 상관없이 모든 카드를 본다(FABLE의 46세트~ 복습·어원 과정 제외 규칙이 없다)."""
import json,glob,re,os,sys,collections
P=os.path.join(os.path.dirname(os.path.abspath(__file__)))
def opt(k):
    return sys.argv[sys.argv.index(k)+1] if k in sys.argv[:-1] else None
COURSE=opt('--course'); SRC=opt('--src') or (os.path.join(P,'exam',COURSE) if COURSE else None)
# 영어 대사 책(pipeline/exam/<id>/lines.json의 lang이 en): 카드 대사(meow)가 영어이고 해석은 meowKo에 있다.
EN_CAT=bool(SRC and os.path.exists(os.path.join(SRC,'lines.json')) and json.load(open(os.path.join(SRC,'lines.json'))).get('lang')=='en')
CAT_WORD=re.compile(r'\b(meow\w*|purr\w*|hiss\w*|paws?|claws?|whiskers?|hairballs?|nap\w*|tuna|litter|catnip|kitty|feline)\b',re.I)
# FABLE: 0~45세트가 어휘 카드(46세트~는 복습·어원·연결 과정). 시험 단어장: 모든 세트.
LIM=float('inf') if SRC else 45
def load_exam(src):
    cfg=json.load(open(os.path.join(src,'config.json'),encoding='utf-8'))
    for st in cfg['sets']:
        for ex in json.load(open(os.path.join(src,f"set{st['lesson']:02d}.json"),encoding='utf-8')):
            for w in ex.get('words',[]): yield st['lesson'],ex.get('name','?'),w
def load():
    fs=sorted(glob.glob(f'{P}/out/lesson0[0-4].json'))+sorted(
        glob.glob(f'{P}/out/set*.json'),key=lambda f:int(re.search(r'set(\d+)',f).group(1)))
    for f in fs:
        d=json.load(open(f)); exs=d['exercises'] if isinstance(d,dict) else d
        ln=int(re.search(r'(\d+)',os.path.basename(f)).group(1))
        for ex in exs:
            for w in ex.get('words',[]): yield ln,ex.get('name','?'),w
cards=list(load_exam(SRC) if SRC else load())
CIRC=re.compile(r'^[①-⑳\s]+')
def sg(ko):
    ko=re.sub(r'\(.*?\)','',ko or ''); out=[]
    for g in re.split(r'[,;/·]|또는',ko):
        g=CIRC.sub('',g); g=re.sub(r'\s+',' ',g).strip()
        if len(g)>=2: out.append(g)
    return out
F=collections.defaultdict(list)          # 기준 -> [(세트, 단어, 설명)]

# ── A1 si/sn 무결성
by=collections.defaultdict(list)
for ln,_,w in cards:
    if ln<=LIM: by[w.get('word')].append((ln,w))
for word,lst in by.items():
    if any(l>LIM for l,_ in lst): continue
    sis=sorted(w.get('si') or 0 for _,w in lst)
    sns={w.get('sn') for _,w in lst}
    n=len(lst)
    if sis!=list(range(1,n+1)):
        F['A1'].append((lst[0][0],word,f"si가 {sis} (카드 {n}장)"))
    if sns!={n}:
        F['A1'].append((lst[0][0],word,f"sn이 {sorted(sns)}인데 카드는 {n}장"))

# ── A2 IPA 일관성 (품사가 같은데 발음이 다른 경우만)
# 동철이음어는 뜻마다 발음이 갈리는 것이 맞다 — 실측으로 확인한 것만 면제한다.
#   address 주소 ˈædrɛs / 연설 əˈdrɛs · aged 나이가 ~인 eɪdʒd / 나이 든 ˈeɪdʒɪd
#   bass 저음 beɪs / 농어 bæs · primer 밑칠 ˈpraɪmɚ / 입문서 ˈprɪmɚ
HETERO={'address','aged','bass','primer'}
for word,lst in by.items():
    if word in HETERO: continue
    if any(l>LIM for l,_ in lst): continue
    bypos=collections.defaultdict(set)
    # 같은 표제어라도 답이 other/others처럼 실제로 다르면 발음도 달라진다.
    # 실제 정답 형태와 품사가 같은 카드끼리만 비교한다.
    for _,w in lst: bypos[(w.get('pos'),(w.get('en') or word).lower())].add((w.get('ipa') or '').strip())
    for (pos,answer),ip in bypos.items():
        # used: 중고의 /juzd/와 be used to의 익숙한 /just/는 둘 다 형용사다.
        # https://dictionary.cambridge.org/us/dictionary/english/used
        # 실제 확인한 두 값만 허용하며 오타나 다른 값은 계속 검출한다.
        if word=='used' and pos=='adj.' and ip.issubset({'juzd','just'}): continue
        # 무시하다 /dɪsˈkaʊnt/, 할인하다 /ˈdɪskaʊnt/는 미국 발음으로 모두 허용.
        # https://www.oxfordlearnersdictionaries.com/definition/american_english/discount_2
        if word=='discount' and pos=='v.' and ip.issubset({'dɪsˈkaʊnt','ˈdɪskaʊnt'}): continue
        # 스포츠 offense는 미국 영어에서 앞에 강세를 둘 수 있다.
        # https://www.collinsdictionary.com/us/dictionary/english/offense (sense 9)
        if word=='offense' and pos=='n.' and ip.issubset({'əˈfɛns','ˈɑfɛns'}): continue
        if len(ip)>1: F['A2'].append((lst[0][0],word,f"{pos} 안에서 ipa가 {sorted(ip)}"))

# ── A3 pos ↔ 빈칸 자리
# 'that'·'one'은 여기서 한정사가 아니라 주어다(That sounds…, No one objected…) — 뺀다.
DET=r"(a|an|the|my|your|his|her|its|our|their|these|those|some|any|every|each|another)"
for ln,exn,w in cards:
    if ln>LIM: continue
    ex=w.get('ex') or ''; pos=(w.get('pos') or '').rstrip('.')
    m=re.search(r'(\S+)?\s*\{\{BLANK\}\}(\w*)',ex)
    if not m: continue
    before=(m.group(1) or '').lower().strip('.,!?;:"\'')
    after=m.group(2)
    # 'to + 명사'는 부정사가 아니라 전치사다(go to school, listen to music) — to는 보지 않는다.
    if pos in ('n','pron') and before in ('will','can','should','must','might','would','may',"don't","doesn't","didn't","let's"):
        F['A3'].append((ln,f"{w['word']}({w.get('si')})",f"{pos}인데 앞이 '{before}' → 동사 자리 | {ex}"))
    # 한정사 + 동사-ing는 동명사다: "By my reckoning" — 자리가 틀린 게 아니다.
    if pos=='v' and re.fullmatch(DET,before or '') and after!='ing':
        F['A3'].append((ln,f"{w['word']}({w.get('si')})",f"v인데 앞이 한정사 '{before}' → 명사 자리 | {ex}"))
    if pos=='adj' and before in ('will','can',"don't"):
        F['A3'].append((ln,f"{w['word']}({w.get('si')})",f"adj인데 앞이 '{before}' | {ex}"))

# ── A4 (폐기) tr ↔ 뜻 대응
# 번역에 카드 뜻의 흔적이 있는지 문자열로 재려 했으나 실패했다. '일곱'을 "7시 30분"으로,
# '모두'를 "다들"로, '지루해하는'을 "심심해"로 옮긴 멀쩡한 번역이 1,269건 걸렸다.
# 한국어의 형태 변화와 자연스러운 의역은 부분 문자열로 못 잡는다. 이 기준은 사람이 읽어야 한다.

# ── A5 예문 교차 중복
seen=collections.defaultdict(list)
for ln,exn,w in cards:
    if ln>LIM: continue
    k=re.sub(r'\s+',' ',(w.get('ex') or '')).strip().lower()
    if k: seen[k].append((ln,w.get('word'),w.get('si')))
for k,v in seen.items():
    if len(v)>1 and len({x[1] for x in v})>1:
        F['A5'].append((v[0][0],'/'.join(f"{a}{b}({c})" for a,b,c in v),k[:60]))

# ── A6 형식
for ln,exn,w in cards:
    c=w.get('c') or ''; m=w.get('meow') or ''
    tag=f"{w.get('word')}({w.get('si')})"
    if len(c)>72: F['A6'].append((ln,tag,f"해설 {len(c)}자"))
    if m and EN_CAT:
        # 영어 대사 책(토플·GRE, 26.11.15 영신): 고양이 표시 낱말 하나, 해석 meowKo는 고양체 48자
        mk=w.get('meowKo') or ''
        if len(m)>90: F['A6'].append((ln,tag,f"meow {len(m)}자(영어 90자)"))
        if not CAT_WORD.search(m): F['A6'].append((ln,tag,f"meow 고양이 표시 없음: {m[:24]}"))
        if not mk: F['A6'].append((ln,tag,"meowKo(해석) 없음"))
        elif len(mk)>48 or '고양' not in mk: F['A6'].append((ln,tag,f"meowKo 고양체 48자: {mk[:24]}"))
    elif m:
        if len(m)>48: F['A6'].append((ln,tag,f"meow {len(m)}자"))
        if '고양' not in m: F['A6'].append((ln,tag,f"meow 고양체 아님: {m[:24]}"))
    # 예문 길이는 단어 수가 아니라 폰 화면 줄 수로 잰다(26.10.08 영신 확정: 390px 문제 화면 3줄 이내).
    # 단어 수는 줄 수를 잘 예측하지 못해(긴 정답은 7단어도 빈칸이 한 줄을 먹는다) 여기서 빼고 linecheck.cjs로 넘겼다.
    #   node pipeline/linecheck.cjs

# ── A7 빈칸 어미: 화면은 정답 뒤에 {{BLANK}} 다음 어미를 그대로 붙인다(fillBlank).
#    그래서 colony+s는 'colonys'로 보인다(26.10.09 재검토에서 발견). 불규칙하게 바뀌는 자리에는 빈칸을 두지 않는다.
VES=set('life knife wife leaf loaf half shelf wolf thief calf self sheaf elf'.split())
IRR_PLURAL=set('man woman child foot tooth mouse goose person ox sheep deer fish series species'.split())
for ln,exn,w in cards:
    t=(w.get('en') or '').lower(); mm=re.search(r'\{\{BLANK\}\}([a-z]+)',w.get('ex') or '')
    if not mm or len(t)<2: continue
    sf=mm.group(1); tag=f"{w.get('word')}({w.get('si')})"
    if t[-1]=='y' and t[-2] not in 'aeiou' and sf[0] in 'se': F['A7'].append((ln,tag,f"y+{sf} → ies/ied로 바뀌어야 함"))
    elif t[-1]=='e' and sf[0] in 'ei': F['A7'].append((ln,tag,f"e+{sf} → e가 겹치거나 빠져야 함"))
    elif re.search(r'(s|x|z|ch|sh)$',t) and sf=='s': F['A7'].append((ln,tag,"-es가 필요함"))
    # 26.10.13 아스트라 리뷰: life+s가 'lifes'로 보였다. f·fe → ves, 불규칙 복수, ie → ying, e로 안 끝나는 말 + d.
    elif sf=='s' and t in VES: F['A7'].append((ln,tag,"f/fe → ves로 바뀌어야 함"))
    elif sf in ('s','es') and t in IRR_PLURAL: F['A7'].append((ln,tag,"불규칙 복수"))
    elif t.endswith('ie') and sf=='ing': F['A7'].append((ln,tag,"ie+ing → ying으로 바뀌어야 함"))
    elif sf in ('d','r','st') and t[-1]!='e': F['A7'].append((ln,tag,f"e로 끝나지 않는 말 + {sf}"))

# ── A8 읽기량: 예문+해석+해설+고양 대사를 합한 양(PRINCIPLES 2-2). 게임의 해설 읽을 시간(revealDelay)과 같은 셈에
#    대사는 가볍게 읽히니 절반 무게(26.10.12 영신: "고양이드립은 가볍게 읽히니까 다른쪽에 가중치를 주고 합한 양을 통제").
#    단어를 빠르고 정확하게 익히게 하려는 것이다. 내용어 카드는 12초, 문법을 싣는 기능어 카드는 13초까지(목표는 10초 안).
FUNC_POS={'pron.','det.','conj.','aux.','prep.','prep.phr.','inf. marker'}
FUNC_WORDS={'be','do','have','not','yes','no','there','here','what','who','where','when','why','how','which'}
def is_function(w): return w.get('pos') in FUNC_POS or (w.get('word') or '') in FUNC_WORDS
# MOTIF(26.12.09 영신, pipeline/motif): 승인된 의미꼴 한 줄도 정답 공개 때 읽는다. FABLE에만 있다. 게임의 motifFor와 같은 규칙.
MOTIF={}
if not SRC and os.path.exists(os.path.join(P,'motif','motif.json')):
    for _w in json.load(open(os.path.join(P,'motif','motif.json'),encoding='utf-8'))['words']:
        if _w.get('status')=='approved':MOTIF[_w['word']]=_w['groups']
def motif_text(w):
    g=MOTIF.get(w.get('word') or w.get('en'))
    if not g:return ''
    if len(g)==1:return g[0]['motif']
    k=('x:' if (w.get('constructionId') or w.get('unitId')) else '')+str(w.get('si') or 1)
    return next((x['motif'] for x in g if k in x['cards']),'')
def reading_load(w):
    ex=w.get('ex') or ''
    m=w.get('meow') or ''
    mw=0.125*len(m.split()) if EN_CAT else 0.055*len(m)   # 영어 대사는 낱말당 예문의 절반 무게
    return 0.25*len(ex.split())+0.11*(len(w.get('tr') or '')+len(w.get('c') or '')+len(motif_text(w)))+mw
for ln,exn,w in cards:
    if not w.get('ex') or ln>LIM: continue
    t=reading_load(w); cap=13 if is_function(w) else 12
    if t>cap: F['A8'].append((ln,f"{w.get('word')}({w.get('si')})",f"{t:.1f}초 > {cap}초"))

NAME={'A1':'si/sn 무결성','A2':'IPA 일관성','A3':'pos↔빈칸 자리',
      'A5':'예문 교차 중복','A6':'형식 규칙','A7':'빈칸 어미','A8':'읽기량'}
print((f"{COURSE or os.path.basename(SRC)} 원본 " if SRC else '')+f"어휘 카드 {sum(1 for l,_,_ in cards if l<=LIM)}장 검사\n")
for k in ('A1','A2','A3','A5','A6','A7','A8'):
    print(f"  {k} {NAME[k]:<12} {len(F[k])}건")
want=[a for a in sys.argv[1:] if a in NAME]
for k in want:
    print(f"\n── {k} {NAME[k]} ({len(F[k])}건)")
    for ln,tag,msg in F[k]: print(f"  {ln:>2}세트 {tag} — {msg}")
