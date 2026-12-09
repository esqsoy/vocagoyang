#!/usr/bin/env python3
"""MOTIF 단어장 세트 원본 만들기(26.12.09 영신 "아예 fable과 별도의 MOTIF단어장으로 작업하고(FABLE 밑에 놓는걸로) 배포까지").

원본: pipeline/motif/motif.json(단어마다 MOTIF 문장과 카드 계획) + FABLE 원본(pipeline/out, 0~45세트) + FABLE HTML의 ALT(대체 정답).
결과: pipeline/exam/motif/setNN.json(손으로 고치지 않는다). 다음에 python3 pipeline/exam/assemble.py motif.

카드 계획(motif.json words[].cards):
  {"fable": 뜻 번호(FABLE si), "motif": 0, "hi": "문장 속 성분", "link": "이어 주는 한 줄", "c"?: "MOTIF용 해설"}   FABLE 카드를 그대로 끌어온다
  {"fable": 뜻 번호, "out": true, "link": "왜 따로인지"}                                   MOTIF 밖 뜻(영신 "예외적 뜻은 아예 따로")
  {"new": {"ko","pos","ex","tr","c"?,"src"?,"form"?}, "motif": 0, "hi", "link"}           FABLE에 없는 뜻(책 밖 뜻)
  책 밖 뜻 예문(26.12.10 영신): 빈칸 정답은 표제어 꼴 그대로(규칙 어미는 칸 밖 {{BLANK}}ed). 고전 원문을 지향하되 인지 부하를 올리면
  (변형 꼴 답, 시제를 따져야 하는 문장, 어려운 낱말·옛 문법) 쓰지 않는다. 그 뜻이 변형 꼴로만 쓰여 부득이하면 form("과거분사" 등).
  고전 원문은 '쓸만한' 명문만 출처(source, c 첫머리 작가 『책』)를 단다. 명문이 아니면 출처 없이 쉬운 문장(영신 12-10).
  motif는 words[].motifs의 번호(0부터). 문장이 둘 이상(갈래)이면 화면에 Ⅰ Ⅱ 번호가 붙는다(뜻 번호 ①②와 구별).
뜻 번호(si)는 FABLE 카드는 FABLE 번호 그대로, 새 뜻은 그 뒤로 이어 붙인다. 카드 순서는 계획 순서.
status가 checked(톨킨 검산 통과)·approved(영신 플레이 검수)인 단어만 책에 넣는다(--all이면 draft도: 미리보기).
사용: python3 pipeline/motif/book.py [--all] [--check]
"""
import json, glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = os.path.join(ROOT, 'pipeline')
OUT = os.path.join(P, 'exam', 'motif')
NUM = '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳'
# 책 밖 뜻 카드의 답이 불규칙 꼴이면 그 꼴의 IPA(FABLE 관례: 미국식, 빗금 없음). 원형 IPA를 쓰면 정답 밑 발음이 틀린다.
FORM_IPA = {'gone': 'ɡɔn', 'went': 'wɛnt', 'ran': 'ræn', 'broke': 'broʊk', 'broken': 'ˈbroʊkən', 'drawn': 'drɔn', 'drew': 'dru',
            'got': 'ɡɑt', 'gotten': 'ˈɡɑtən', 'took': 'tʊk', 'taken': 'ˈteɪkən', 'made': 'meɪd', 'kept': 'kɛpt', 'held': 'hɛld'}


def fable_cards():
    """0~45세트 FABLE 카드: (표제어, si) → 카드(처음 나온 것). 46세트부터는 복습·접사·연결 과정이라 뺀다."""
    out = {}
    files = sorted(glob.glob(f'{P}/out/lesson0[0-4].json')) + sorted(glob.glob(f'{P}/out/set*.json'), key=lambda f: int(re.search(r'set(\d+)', f).group(1)))
    for f in files:
        n = int(re.search(r'(\d+)', os.path.basename(f)).group(1))
        if n > 45:
            continue
        d = json.load(open(f, encoding='utf-8'))
        for ex in (d['exercises'] if isinstance(d, dict) else d):
            for w in ex.get('words', []):
                k = (w.get('word') or w['en'], w.get('si', 1))
                if k not in out:
                    out[k] = dict(w, _set=n)
    return out


def fable_alt():
    s = open(os.path.join(ROOT, 'vocagoyangfable.html'), encoding='utf-8').read()
    i = s.find('const ALT=')
    return json.loads(s[i + len('const ALT='):s.index('};', i) + 1]) if i >= 0 else {}


def build(include_draft=False):
    src = json.load(open(os.path.join(P, 'motif', 'motif.json'), encoding='utf-8'))
    F, ALT = fable_cards(), fable_alt()
    sets = {}
    problems = []
    for w in src['words']:
        if w.get('status') not in ('checked', 'approved') and not include_draft:
            continue
        word, motifs, plan = w['word'], w.get('motifs') or [], w.get('cards') or []
        if not motifs or not plan:
            problems.append(f'{word}: motifs·cards가 비었다')
            continue
        numbered = len(motifs) > 1
        sn = len(plan)
        new_si = max([c['fable'] for c in plan if 'fable' in c] or [0])
        cards = []
        for c in plan:
            if 'fable' in c:
                fw = F.get((word, c['fable']))
                if not fw:
                    problems.append(f'{word}: FABLE에 뜻 {c["fable"]}이 없다')
                    continue
                si = c['fable']
                card = {k: fw[k] for k in ('en', 'ko', 'ex', 'tr', 'c', 'ipa', 'pos', 'word') if fw.get(k) not in (None, '')}
                card['word'] = word
                if fw.get('meow'):
                    card['meow'] = fw['meow']
                acc = list(fw.get('acceptedAnswers') or []) + list(ALT.get(f"{fw['en']}/{si}", []))
                if acc:
                    card['acceptedAnswers'] = sorted(set(acc), key=acc.index)
                card['fableSrc'] = {'set': fw['_set'], 'si': si}
                if 'c' in c:   # MOTIF 단어장용 해설(이어 주는 줄 때문에 읽을 시간이 넘으면 FABLE 해설을 덜어 냄). FABLE 원본은 그대로
                    card['c'] = c['c']
                    if not card['c']:
                        del card['c']
            else:
                n = c['new']
                new_si += 1
                si = new_si
                ipa = next((v['ipa'] for (k, _), v in F.items() if k == word), '')
                en = n.get('en', word)
                if en.lower() != word.lower() and 'ipa' not in n:
                    if en.lower() not in FORM_IPA:
                        problems.append(f'{word}: 답 꼴 {en}의 IPA가 없다(FORM_IPA에 더하거나 카드에 ipa)')
                    ipa = FORM_IPA.get(en.lower(), ipa)
                card = {'en': en, 'ko': f"{NUM[si - 1]} {n['ko']}", 'ex': n['ex'], 'tr': n['tr'], 'ipa': n.get('ipa', ipa), 'pos': n['pos'], 'word': word}
                if n.get('c'):
                    card['c'] = n['c']
                if n.get('form'):   # 부득이하게 변형 꼴이 답일 때 빈칸 옆 꼴 표시(26.12.10 영신 "부득이하게 써야한다면 B로")
                    card['form'] = n['form']
                if en.lower() != word.lower() and not n.get('form'):
                    problems.append(f'{word}: 답 {en}이 표제어 꼴이 아니다. 표제어 꼴 문장으로(영신 12-10 "인지부하를 올리는건 다 쳐냅시다"), 부득이하면 form')
            card['si'], card['sn'] = si, sn
            if not re.match(f'^[{NUM}]', card['ko']):
                card['ko'] = f'{NUM[si - 1]} {card["ko"]}'
            if c.get('out'):
                card['motifOut'] = True
                link = ' · '.join(x for x in (c.get('type'), c.get('link')) if x)   # 예외 유형(가벼운 동사 등) · 왜 따로인지
                if link:
                    card['motifLink'] = link
            else:
                m = motifs[c.get('motif', 0)]
                card['motif'] = ('ⅠⅡⅢⅣ'[c.get('motif', 0)] + ' ' if numbered else '') + m   # 갈래 번호는 Ⅰ Ⅱ(뜻 번호 ①②와 겹치지 않게)
                if c.get('hi'):
                    card['motifHi'] = c['hi']
                if c.get('link'):
                    card['motifLink'] = c['link']
            cards.append(card)
        # 뜻 번호는 FABLE 번호 그대로라 새 뜻 번호가 sn을 넘지 않게 sn을 맞춘다.
        top = max(x['si'] for x in cards) if cards else 0
        for x in cards:
            x['sn'] = top
        sets.setdefault(w.get('set', 1), []).append({'name': word, 'words': cards})
    if problems:
        sys.exit('\n'.join(problems))
    return sets


def main():
    include = '--all' in sys.argv
    check = '--check' in sys.argv
    sets = build(include)
    cfg = json.load(open(os.path.join(OUT, 'config.json'), encoding='utf-8'))
    want = {}
    for s in cfg['sets']:
        exs = sets.get(s['lesson'], [])
        want[f"set{s['lesson']:02d}.json"] = [dict(ex=i + 1, **e) for i, e in enumerate(exs)]
    bad = 0
    for name, data in want.items():
        path = os.path.join(OUT, name)
        text = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
        old = open(path, encoding='utf-8').read() if os.path.exists(path) else None
        if check:
            if old != text:
                print(f'motif book: {name}가 motif.json과 다르다. python3 pipeline/motif/book.py', file=sys.stderr)
                bad += 1
        elif old != text:
            open(path, 'w', encoding='utf-8').write(text)
    n = sum(len(e['words']) for v in want.values() for e in v)
    print(json.dumps({'sets': len(want), 'words': sum(len(v) for v in want.values()), 'cards': n, 'draft': include}, ensure_ascii=False))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
