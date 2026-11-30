import json
import re
from pathlib import Path

ROOT = Path(r"D:\ClaudeCode\ezpz-english")
out = ['# ภาพ Part 1 · Batch 03 (16 ภาพ) สำหรับบทเรียน L04 "ภาพสิ่งของและสถานที่"', "",
       "Claude สร้างผ่าน Google Flow ใน Chrome (Nano Banana 2.1, 4:3, x4) แล้วตรวจกับประโยคคำตอบและตัวลวงของแต่ละข้อ",
       "จุดเสี่ยงของชุดนี้: AI ชอบเติมคน ภาพทุกภาพต้องว่างเปล่า และต้องไม่มีใครแตะสิ่งที่ตัวลวง being พูดถึง", "",
       "| # | รหัส | ประโยคคำตอบ | ครั้งที่สร้าง | ผล |", "|---|---|---|---|---|"]
prompts, flat = [], []
n = 0
for f in ("practice", "minitest"):
    d = json.loads((ROOT / f"course/toeic-foundation/lessons/L04/{f}.json").read_text(encoding="utf-8"))
    for it in d["items"]:
        n += 1
        b = re.sub(r"\s*Nobody is (present|in the room|in the store)\.", " The space is completely empty and unoccupied.", it["photo_brief"])
        b = b.replace(" with nobody in the driver's seat", " with an empty driver's seat")
        p = f"Photorealistic stock photograph, eye-level, 4:3 landscape. {b} Natural light, realistic detail, plain unbranded objects, any signs or labels are blank."
        out.append(f"| {n} | {it['item_id']} | {it['statements'][it['key']]} | | |")
        prompts.append(f"### {n} · {it['item_id']}\n```\n{p}\n```\n")
        flat.append({"id": it["item_id"], "prompt": p})
(ROOT / "photos/batch-03-prompts.md").write_text("\n".join(out) + "\n\n## Prompts\n\n" + "\n".join(prompts), encoding="utf-8")
(Path(__file__).parent / "batch03.json").write_text(json.dumps(flat, ensure_ascii=False, indent=1), encoding="utf-8")
print(n, sum("obody" in x["prompt"] for x in flat))
