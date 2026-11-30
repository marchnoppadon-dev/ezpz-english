import json
import re
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(r"D:\ClaudeCode\ezpz-english")
NEW = {"P1-004", "P2-003", "P5-003"}


def texts(node, out):
    if isinstance(node, dict):
        iid = node.get("item_id")
        if iid:
            t = node.get("stem") or node.get("prompt_text") or " ".join((node.get("statements") or {}).values())
            if t:
                out.append((iid, re.sub(r"[^a-z ]", "", t.lower())))
        for v in node.values():
            texts(v, out)
    elif isinstance(node, list):
        for v in node:
            texts(v, out)


new, old = [], []
for f in list((ROOT / "items").rglob("*.json")) + list((ROOT / "course").rglob("*.json")):
    d = json.loads(f.read_text(encoding="utf-8"))
    sid = d.get("set_id", "") if isinstance(d, dict) else ""
    texts(d, new if sid in NEW else old)
hits = []
for a, ta in new:
    for b, tb in old:
        r = SequenceMatcher(None, ta, tb).ratio()
        if r > 0.72:
            hits.append((round(r, 2), a, b, ta[:70], tb[:70]))
for h in sorted(hits, reverse=True)[:15]:
    print(h)
print("checked", len(new), "new vs", len(old), "old; hits", len(hits))
