import json
from pathlib import Path

C = Path(r"D:\ClaudeCode\ezpz-english\course\toeic-foundation")
p = C / "syllabus.json"
s = json.loads(p.read_text(encoding="utf-8"))
for les in s["lessons"]:
    if les["id"] == "L04":
        les.update(practice_items=10, drill_items=20, mini_test_items=6, mini_test_pass=5)
    if les["id"] == "L05":
        les.update(practice_items=14)
    if les["id"] == "L06":
        les.update(practice_items=14, drill_items=20)
        les["focus"][0] = "45 คำหลักหมวดประชุม เอกสาร และอุปกรณ์ออฟฟิศ"
p.write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

for lid, prompt in (("L02", "ได้ยินกริยาคำไหน"), ("L04", "ได้ยินแบบไหน")):
    f = C / "lessons" / lid / "drill.json"
    d = json.loads(f.read_text(encoding="utf-8"))
    d["sections"][0]["prompt_th"] = prompt
    f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("ok")
