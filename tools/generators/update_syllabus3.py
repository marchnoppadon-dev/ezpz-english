import json
from pathlib import Path

p = Path(r"D:\ClaudeCode\ezpz-english\course\toeic-foundation\syllabus.json")
s = json.loads(p.read_text(encoding="utf-8"))
for les in s["lessons"]:
    if les["id"] == "L10":
        les.update(practice_items=12, drill_items=20, mini_test_items=10, mini_test_pass=7)
    if les["id"] == "L11":
        les.update(practice_items=14, mini_test_items=10)
    if les["id"] == "L12":
        les.update(practice_items=14, drill_items=20, mini_test_items=10)
        les["focus"][0] = "40 คำหลักหมวด HR การเงิน และจัดซื้อ"
p.write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("ok")
