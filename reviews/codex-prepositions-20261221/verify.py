import csv
import audit
from pathlib import Path
from collections import Counter

root = Path(__file__).resolve().parent


def table(name, cols, rows):
    with (root / name).open(encoding="utf-8", newline="") as f:
        content = list(csv.reader(f, delimiter="\t"))
    assert len(content) == len(rows)+1
    assert all(r[:cols] == [v or "—" for v in values] for r,values in zip(content[1:],rows)), name
    assert all(len(r) == len(content[0]) and all(r[cols:]) for r in content[1:]), name
    return content[1:]


inv = table("cards.tsv", 9, [r for r in audit.inventory() if r[0]!='group'])
groups = table("groups.tsv", 5, [r[:5] for r in audit.inventory() if r[0]=='group'])
sample = table("sample.tsv", 3, list(audit.sample()))
assert len(set(r[1] for r in inv + groups)) == len(inv + groups)
assert {r[2] for r in inv} == set(audit.T)
assert {r[0] for r in sample} == set(audit.T) - {"by"}
assert len({audit.key(r[2]) for r in sample}) == len(sample)
print("Cards", Counter((r[1].split('/')[0],r[0]) for r in inv))
print("Groups", Counter(r[1].split('/')[0] for r in groups), Counter(r[5] for r in groups),len({r[2] for r in groups}))
print("Sample", Counter(r[3] for r in sample), Counter(r[1].split('/')[0] for r in sample))

# No changes outside the nine MOTIF displays in the game data.
audit.BASE = "3c018a0"
before = dict(audit.cards('motif'))
audit.BASE = "bd68d85"
after = dict(audit.cards('motif'))
assert list(before) == list(after)
changed = Counter()
for key, a in before.items():
    b = after[key]
    if a == b:
        continue
    diff = {k for k in a.keys() | b.keys() if a.get(k) != b.get(k)}
    assert key.startswith('motif/20/') and diff <= {'motif', 'motifHi', 'motifLink', 'motifOther'}
    changed[a['word']] += 1
assert changed == {'by':4, 'for':3, 'with':2}
print("MOTIF", changed)
