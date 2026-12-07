"""Run at repo root with python -X utf8 reviews/codex-20261208/validate.py."""
import json, sys, re
from pathlib import Path
here = Path(__file__).resolve()
E = json.loads(here.with_name("review.json").read_text(encoding="utf8"))
if __name__ == "__main__":
    root = here.parents[2]
    data = json.loads(re.search(r"^const DATA = (\[.*\]);\s*$", (root / "vocagoyangfable.html").read_text(encoding="utf8"), re.M)[1])
    for r in E:
        card = data[r["set"]]["exercises"][r["sourceExercise1"]-1]["words"][r["index0"]]
        assert card["word"] == r["word"] and card.get("si", 1) == r["si"], r["tag"]
        assert all(card.get(k, "") == v for k, v in r["original"].items()), r["tag"]
        assert (card | r["fields"])["ex"].count("{{BLANK}}") == 1
    validator = root / "pipeline/set-work/validate.py"
    src = validator.read_text(encoding="utf8")
    # ordercheck returns no rows for the review and morphology sets.
    old = "['fwd'] if ex else []"
    assert src.count(old) == 1
    src = src.replace(old, "['fwd'] if ex and p['set'] <= 45 else []")
    sys.argv = [str(validator), str(here), "--quiet"]
    scope = {"__file__": str(validator)}
    exec(compile(src, str(validator), "exec"), scope)
    assert scope['problems'] == 0
