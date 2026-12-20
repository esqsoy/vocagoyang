"""Run from anywhere in a full clone. The input is the pre-review git snapshot."""
from pathlib import Path
import collections
import hashlib
import json
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = '3c018a0'
P = 'at in on to from into onto of for with by through across over under around between among along before after until since within'.split()
T = P + ['during', 'till']


def cards(course):
    path = 'vocagoyang' + course + '.html'
    html = subprocess.check_output(['git', 'show', BASE + ':' + path], cwd=ROOT).decode()
    data = json.JSONDecoder().raw_decode(html.split('const DATA = ', 1)[1])[0]
    for l in data:
        for e in l['exercises']:
            for k, w in enumerate(e['words'], 1):
                yield f"{course}/{l['lesson']}/{e['ex']}/{k}", w


def sentence(w):
    return w['ex'].replace('{{BLANK}}', w['en'])


def key(txt):
    return re.sub('[^a-z0-9]', '', txt.lower())


def inventory():
    for course in ('fable', 'motif'):
        for ref, w in cards(course):
            word = w['word']
            if word in T:
                kind = 'main' if word in P else 'time'
            elif (' ' in word and set(word.split()).intersection(P)
                  and (course == 'motif' or ref.startswith('fable/50/'))):
                kind = 'group'
            else:
                continue
            yield kind, ref, word, w['ko'], sentence(w), w.get('motif', ''), w.get('motifHi', ''), w.get('motifLink', ''), w.get('c', '')


def sample():
    used = {key(sentence(w)) for course in ('fable', 'motif') for _, w in cards(course)}
    pools = {p: [] for p in T if p != 'by'}
    for course in ('toeic', 'toefl', 'gre'):
        for ref, w in cards(course):
            s = sentence(w)
            words = set(re.findall(r'\b[a-z]+\b', s.lower()))
            if 'by' in words or key(s) in used:
                continue
            for p in words.intersection(pools):
                score = hashlib.sha256((p + '/' + ref).encode()).hexdigest()
                pools[p].append((score, course, ref, s))
    # Give scarce forms first choice. Prefer one per course, then fill vacancies.
    for p in sorted(pools, key=lambda p: (len(pools[p]), p)):
        seen = set()
        count = 0
        for repeat in (False, True):
            for _, course, ref, s in sorted(pools[p]):
                if count == 3:
                    break
                if key(s) in used or (not repeat and course in seen):
                    continue
                seen.add(course)
                used.add(key(s))
                count += 1
                yield p, ref, s


if __name__ == '__main__':
    for row in (inventory() if '--inventory' in sys.argv else sample()):
        print(*row, sep='\t')
