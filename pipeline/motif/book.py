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
    """0~45세트 FABLE 카드: (표제어, si) → 카드(처음 나온 것). 46세트부터는 복습·접사·연결 과정이라 뺀다.
    26.10.10 정리(prune-20261010.json)로 FABLE 화면에서 뺀 표제어는 읽지 않는다(26.12.11 Codex 검수가 짚음: alright·buck 등 7개)."""
    pruned = {w.lower() for w in json.load(open(os.path.join(P, 'prune-20261010.json'), encoding='utf-8'))['words']}
    out = {}
    files = sorted(glob.glob(f'{P}/out/lesson0[0-4].json')) + sorted(glob.glob(f'{P}/out/set*.json'), key=lambda f: int(re.search(r'set(\d+)', f).group(1)))
    for f in files:
        n = int(re.search(r'(\d+)', os.path.basename(f)).group(1))
        d = json.load(open(f, encoding='utf-8'))
        for ex in (d['exercises'] if isinstance(d, dict) else d):
            for w in ex.get('words', []):
                k = (w.get('word') or w['en'], w.get('si', 1))
                if n > 45 and ' ' not in k[0]:   # 46세트부터는 구동사(50세트 set up 등)만 끌어온다
                    continue
                if k[0].lower() in pruned:
                    continue
                if k not in out:
                    out[k] = dict(w, _set=n)
    return out


def fable_alt():
    s = open(os.path.join(ROOT, 'vocagoyangfable.html'), encoding='utf-8').read()
    i = s.find('const ALT=')
    return json.loads(s[i + len('const ALT='):s.index('};', i) + 1]) if i >= 0 else {}


PARTICLES = ['off', 'up', 'down', 'out', 'in', 'on', 'away', 'back', 'over', 'through']   # 불변화사 세트 번호: 5부터 이 순서(번호가 기록 열쇠라 바꾸지 않는다)
FABLE_BASE = 15   # FABLE 세트 순서 묶음: MOTIF 세트 번호 = 15 + FABLE 세트


def entries():
    """(세트 번호, 세트 이름, 묶는 법, 단어 항목) 목록. 원본 셋:
    motif.json(시범 1~4세트, 한 단어 = 한 연습), particles.json(구동사: 불변화사별 세트),
    all/fableNN.json(FABLE 다의어 전체, 26.12.10 영신 "전체 작업을 해버리자!": 처음 나온 FABLE 세트 순서)."""
    out = []
    names = {s['lesson']: s['name'] for s in json.load(open(os.path.join(P, 'motif', 'motif.json'), encoding='utf-8')).get('setNames', [])}
    for w in json.load(open(os.path.join(P, 'motif', 'motif.json'), encoding='utf-8'))['words']:
        out.append((w.get('set', 1), names.get(w.get('set', 1)), 'word', w))
    pf = os.path.join(P, 'motif', 'particles.json')
    if os.path.exists(pf):
        pd = json.load(open(pf, encoding='utf-8'))
        pm = {p['word']: p for p in pd['particles']}
        # over·through는 4세트에서 배운 문장을 참조하고 낱말 카드는 한 번만 싣는다.
        pilot = {w['word']: w for _, _, _, w in out}
        for st in pd.get('sets', []):
            part = st['particle']
            lesson = 5 + PARTICLES.index('in' if part == 'into' else part)
            title = '구동사 in·into' if part in ('in', 'into') else f'구동사 {part}'
            p = pm.get(part) or pilot.get(part)
            if not p or not p.get('motifs'):
                sys.exit(f'{part}: 꼬리줄에 쓸 불변화사 MOTIF가 없다')
            if part in pm:
                out.append((lesson, title, 'group', dict(p, _particle=True)))
            for v in st['verbs']:
                out.append((lesson, title, 'group', dict(v, _sub=(part, p['motifs'][0], p['status']))))
    for f in sorted(glob.glob(os.path.join(P, 'motif', 'all', 'fable*.json'))):
        n = int(re.search(r'fable(\d+)', f).group(1))
        for w in json.load(open(f, encoding='utf-8')):
            out.append((FABLE_BASE + n, f"FABLE {n}세트 낱말", 'group', w))
    return out


def build(include_draft=False):
    F, ALT = fable_cards(), fable_alt()
    sets = {}
    setnames = {}
    problems = []
    for lesson, setname, how, w in entries():
        if setname:
            setnames[lesson] = setname
        if w.get('status') not in ('checked', 'approved') and not include_draft:
            continue
        sub = w.get('_sub')
        if sub and sub[2] not in ('checked', 'approved') and not include_draft:
            continue   # 불변화사 MOTIF가 검산 전이면 그 세트의 구동사도 넣지 않는다(꼬리줄이 비므로)
        word, motifs, plan = w['word'], w.get('motifs') or [], w.get('cards') or []
        if len(set(motifs)) != len(motifs):   # 같은 문장이 Ⅰ Ⅱ로 두 번 뜬다(26.12.11 직검수에서 mineral 등)
            problems.append(f'{word}: 같은 MOTIF 문장이 두 번 있다')
        for c in plan:   # 쓰는 기준: link는 건너가는 그림(→·듯·처럼 다리 금지). 알림만 낸다
            lk = c.get('link') or ''
            if any(x in lk for x in ('→', '듯', '처럼')):
                print(f'알림: {word} link에 금지 꼴(→·듯·처럼): {lk}', file=sys.stderr)
        if not plan or (not motifs and not all(c.get('out') for c in plan)):   # 모든 카드가 MOTIF 밖인 굳은 구동사(show off 등)는 문장 없이 둔다
            problems.append(f'{word}: motifs·cards가 비었다')
            continue
        numbered = len(motifs) > 1
        for gi in range(len(motifs) if numbered else 0):   # 갈래 문장마다 MOTIF 안 카드가 있어야 한다(prime Ⅱ를 MOTIF 밖으로 뺄 때처럼, 12-11)
            if not any(not c.get('out') and c.get('motif', 0) == gi for c in plan):
                problems.append(f'{word}: 갈래 {"ⅠⅡⅢⅣ"[gi]} 문장에 카드가 없다(문장을 빼거나 갈래를 합친다)')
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
                if 'savedSi' in c:
                    card['savedId'] = json.dumps([word, c['savedSi']], ensure_ascii=False, separators=(',', ':'))
                meow = c.get('meow', fw.get('meow'))
                if meow:
                    card['meow'] = meow
                acc = list(fw.get('acceptedAnswers') or []) + list(ALT.get(f"{fw['en']}/{si}", []))
                if acc:
                    card['acceptedAnswers'] = sorted(set(acc), key=acc.index)
                card['fableSrc'] = {'set': fw['_set'], 'si': si}
                if card['en'].lower() != word.lower() and '(복수형)' in card.get('ko', ''):   # FABLE other ③④ 'others': 뜻 줄의 (복수형)을 빈칸 밑 꼴 표시로(2-14)
                    card['ko'] = re.sub(r'\s*\(복수형\)', '', card['ko']); card['form'] = '복수형'
                if c.get('ipa'):   # 같은 구동사 안 IPA 표기를 맞출 때만(FABLE 원본은 그대로)
                    card['ipa'] = c['ipa']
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
                if c.get('type'):   # 예외 유형(가벼운 동사 등)은 표지로 따로 그린다(읽을 시간 셈에서 뺀다, 26.12.10)
                    card['motifOutType'] = c['type']
                if c.get('link'):
                    card['motifLink'] = c['link']
            else:
                m = motifs[c.get('motif', 0)]
                card['motif'] = ('ⅠⅡⅢⅣ'[c.get('motif', 0)] + ' ' if numbered else '') + m   # 갈래 번호는 Ⅰ Ⅱ(뜻 번호 ①②와 겹치지 않게)
                if numbered:   # 다른 갈래 문장을 옅게 한 줄(26.12.11 영신 "전부 추천대로", 팀 직검수: Ⅰ만 덩그러니 보이면 뿌리가 둘인 줄 모른다)
                    card['motifOther'] = ' / '.join(f'{"ⅠⅡⅢⅣ"[i]} {s}' for i, s in enumerate(motifs) if i != c.get('motif', 0))
                if c.get('hi'):
                    card['motifHi'] = c['hi']
                if c.get('link'):
                    card['motifLink'] = c['link']
                if sub and sub[1]:   # 화면 A: 구동사 MOTIF 밑에 불변화사 MOTIF 꼬리줄(26.12.10 영신 "모두 네 추천대로")
                    card['motifSubWord'], card['motifSub'] = sub[0], sub[1]
                    if c.get('tailHi'):   # 꼬리줄은 불변화사 MOTIF 그대로, 이 카드에서 켜지는 성분만 굵게(26.12.11)
                        if c['tailHi'] not in sub[1]:
                            problems.append(f"{word} {si}: 꼬리줄에 없는 강조 {c['tailHi']}")
                        card['motifSubHi'] = c['tailHi']
            cards.append(card)
        # 뜻 번호는 FABLE 번호 그대로라 새 뜻 번호가 sn을 넘지 않게 sn을 맞춘다.
        top = max(x['si'] for x in cards) if cards else 0
        for x in cards:
            x['sn'] = top
        sets.setdefault(lesson, []).append({'name': word, 'words': cards, '_how': how,
                                            '_start': w.get('startExercise', False)})
    if problems:
        sys.exit('\n'.join(problems))
    # 묶는 법: 시범은 한 단어 = 한 연습. 나머지는 단어를 차례로 모아 한 연습 4~12장(뜻 셋 이상인 단어는 혼자 한 연습).
    out = {}
    for lesson, items in sets.items():
        exs, cur = [], None
        for it in items:
            how = it.pop('_how')
            if it.pop('_start'):  # 뜻 묶음 앞에서 끊는다. 이전 묶음으로 돌아가 붙이지 않는다.
                cur = None
            if how == 'word' or len(it['words']) >= 3:   # 뜻 셋 이상은 혼자 한 연습(작은 단어 묶음은 끊지 않고 이어 모은다)
                exs.append({'name': it['name'], 'words': it['words']})
                continue
            if cur and len(cur['words']) + len(it['words']) > 12:
                cur = None
            if not cur:
                cur = {'name': it['name'], 'words': [], '_names': []}
                exs.append(cur)
            cur['words'] += it['words']; cur['_names'].append(it['name'])
        small = [e for e in exs if '_names' in e]
        if len(small) >= 2 and len(small[-1]['words']) < 4:   # 끝에 남은 작은 묶음은 앞 묶음에 붙인다
            small[-2]['words'] += small[-1]['words']; small[-2]['_names'] += small[-1]['_names']; exs.remove(small[-1])
        for e in exs:
            ns = e.pop('_names', None)
            if ns:
                e['name'] = ' · '.join(ns[:3]) + (f' 외 {len(ns) - 3}' if len(ns) > 3 else '')
        out[lesson] = exs
    return out, setnames


def main():
    include = '--all' in sys.argv
    check = '--check' in sys.argv
    sets, setnames = build(include)
    cpath = os.path.join(OUT, 'config.json')
    cfg = json.load(open(cpath, encoding='utf-8'))
    known = {s['lesson']: s['name'] for s in cfg['sets']}
    cfg_sets = [{'lesson': n, 'name': known.get(n) or setnames.get(n) or f'{n}세트'} for n in sorted(sets) if sets[n]]
    want = {}
    for s in cfg_sets:
        exs = sets.get(s['lesson'], [])
        want[f"set{s['lesson']:02d}.json"] = [dict(ex=i + 1, **e) for i, e in enumerate(exs)]
    bad = 0
    if cfg_sets != cfg['sets']:   # 세트 목록은 원본에서 정해진다(기록 열쇠인 번호는 고정: 시범 1~4, 구동사 5~14, FABLE 순서 15+세트)
        if check:
            print('motif book: config.json 세트 목록이 원본과 다르다. python3 pipeline/motif/book.py', file=sys.stderr); bad += 1
        else:
            cfg['sets'] = cfg_sets
            open(cpath, 'w', encoding='utf-8').write(json.dumps(cfg, ensure_ascii=False, indent=2) + '\n')
    for name in sorted(os.path.basename(f) for f in glob.glob(os.path.join(OUT, 'set*.json'))):
        if name not in want:
            if check:
                print(f'motif book: {name}는 이제 원본에 없다', file=sys.stderr); bad += 1
            else:
                os.remove(os.path.join(OUT, name))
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
    words = {w['word'] for es in want.values() for e in es for w in e['words']}
    print(json.dumps({'sets': len(want), 'exercises': sum(len(v) for v in want.values()), 'words': len(words), 'cards': n, 'draft': include}, ensure_ascii=False))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
