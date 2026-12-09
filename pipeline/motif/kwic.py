#!/usr/bin/env python3
"""MOTIF 고전 말뭉치에서 단어의 쓰임 문장 뽑기(26.12.09, 영신 "저작권만료된 영미문학에서만 예문을 빼와도 거의 모든 용례를 다 만들수 있을것같은데").

말뭉치: 구텐베르크 원문(미국: 1930년 이전 출간, 한국: 작가가 1962년 이전 사망 — 2013년 70년 연장 전에 끝난 저작권). 원문은 저장소에 넣지 않는다.
쓰임: (1) 증거 — 실제 쓰임이 MOTIF로 풀리는지 표본 점검(보고서 8-6 A7), (2) 책 밖 뜻 카드의 예문 후보(PRINCIPLES 2-11 명문장 규칙: 글자 그대로, 폰 세 줄, 표제어 밖 낱말 하나까지, 빈칸 중의성).
사용: python3 pipeline/motif/kwic.py 말뭉치폴더(*.txt.gz) 단어... [--max 400] [--short 24] > 결과.json
  문장마다 {word, form, text, words, outside(FABLE 표제어 밖 낱말), book, author}.
"""
import gzip, glob, json, os, re, sys, random, csv

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IRREG = {
    'get': ['got', 'gotten', 'getting', 'gets'], 'take': ['took', 'taken', 'taking', 'takes'], 'make': ['made', 'making', 'makes'],
    'go': ['went', 'gone', 'going', 'goes'], 'run': ['ran', 'running', 'runs'], 'set': ['sets', 'setting'], 'put': ['puts', 'putting'],
    'keep': ['kept', 'keeping', 'keeps'], 'hold': ['held', 'holding', 'holds'], 'break': ['broke', 'broken', 'breaking', 'breaks'],
    'draw': ['drew', 'drawn', 'drawing', 'draws'], 'cast': ['casts', 'casting'], 'turn': ['turned', 'turning', 'turns'],
    'charge': ['charged', 'charging', 'charges'], 'figure': ['figured', 'figuring', 'figures'], 'account': ['accounted', 'accounting', 'accounts'],
    'term': ['termed', 'terms'], 'subject': ['subjected', 'subjects'], 'through': [], 'over': [],
}


def headwords():
    """FABLE 0~45세트 표제어와 흔한 굴절형(대략)."""
    hw = set()
    for f in glob.glob(f'{P}/out/*.json'):
        d = json.load(open(f, encoding='utf-8'))
        for ex in (d['exercises'] if isinstance(d, dict) else d):
            for w in ex.get('words', []):
                t = (w.get('word') or w.get('en') or '').lower()
                if ' ' not in t:
                    hw.add(t)
    for t in list(hw):
        for suf in ('s', 'es', 'ed', 'd', 'ing', 'er', 'est', 'ly'):
            hw.add(t + suf)
        if t.endswith('e'):
            hw.update({t[:-1] + 'ing', t + 'd'})
        if t.endswith('y'):
            hw.update({t[:-1] + 'ies', t[:-1] + 'ied'})
    for v in IRREG.values():
        hw.update(v)
    hw.update("i me my you your he him his she her it its we us our they them their a an the and or but of to in on at by for with from as is are was were be been am do does did not no yes this that these those there here what who which when where why how all some any one two three".split())
    return hw


def body(t):
    a = t.find('*** START OF'); b = t.find('*** END OF')
    a = t.find('\n', a) + 1 if a >= 0 else 0
    return t[a:b if b > 0 else None]


def main():
    argv = sys.argv[1:]
    args = [a for i, a in enumerate(argv) if not a.startswith('--') and not (i and argv[i - 1] in ('--max', '--short'))]
    opt = lambda k, d: int(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
    folder, words = args[0], args[1:]
    mx, short = opt('--max', 400), opt('--short', 24)
    meta = json.load(open(os.path.join(folder, '..', 'picked.json'), encoding='utf-8')) if os.path.exists(os.path.join(folder, '..', 'picked.json')) else {}
    HW = headwords()
    forms = {w: [w] + IRREG.get(w, [w + 's', w + 'ed', w + 'ing']) for w in words}
    pat = {w: re.compile(r'\b(' + '|'.join(map(re.escape, f)) + r')\b', re.I) for w, f in forms.items()}
    out = {w: [] for w in words}
    for f in sorted(glob.glob(os.path.join(folder, '*.txt.gz'))):
        bid = os.path.basename(f).split('.')[0]
        t = re.sub(r'\s+', ' ', body(gzip.open(f, 'rt', encoding='utf-8', errors='ignore').read()))
        for s in re.split(r'(?<=[.!?])\s+(?=[A-Z"“])', t):
            n = len(s.split())
            if n < 4 or n > short or '_' in s or '[' in s:
                continue
            for w in words:
                m = pat[w].search(s)
                if m:
                    toks = re.findall(r"[A-Za-z]+(?:'[a-z]+)?", s)
                    outside = sorted({x for x in toks if x.lower() not in HW and not x[0].isupper()})
                    out[w].append({'word': w, 'form': m.group(1), 'text': s.strip(), 'words': n, 'outside': outside,
                                   'book': meta.get(bid, {}).get('title', bid)[:60], 'author': meta.get(bid, {}).get('author', '')[:40], 'id': bid})
    random.seed(1)
    res = {}
    for w, rows in out.items():
        rows.sort(key=lambda r: (len(r['outside']), r['words']))
        easy = [r for r in rows if len(r['outside']) <= 1]
        res[w] = {'total': len(rows), 'easy': len(easy), 'sample': easy[:mx]}
    json.dump(res, sys.stdout, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
