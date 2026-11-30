import json
from pathlib import Path

p = Path(r"D:\ClaudeCode\ezpz-english\course\toeic-foundation\syllabus.json")
s = json.loads(p.read_text(encoding="utf-8"))
for les in s["lessons"]:
    if les["id"] in ("L07", "L09"):
        les.update(practice_items=12, drill_items=20, mini_test_items=10, mini_test_pass=7)
    if les["id"] == "L08":
        les.update(practice_items=14, mini_test_items=10)
p.write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("ok")
