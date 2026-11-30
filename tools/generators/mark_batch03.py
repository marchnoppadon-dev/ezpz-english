import re
from pathlib import Path

p = Path(r"D:\ClaudeCode\ezpz-english\photos\batch-03-prompts.md")
s = p.read_text(encoding="utf-8")
tries = {"FND-L04-M03": 2, "FND-L04-M06": 2}
s = re.sub(r"^\| (\d+) \| (FND-L04-[PM]\d\d) \| (.*?) \| \| \|$",
           lambda m: f"| {m.group(1)} | {m.group(2)} | {m.group(3)} | {tries.get(m.group(2), 1)} | ผ่าน |", s, flags=re.M)
note = ("> ผลรอบนี้: ผ่านครบ 16 ภาพ ใช้ 18 รอบ ภาพ 13 และ 16 ต้องเจนใหม่ เพราะ prompt ไปต่อท้าย prompt ก่อนหน้าในช่องพิมพ์ "
        "(ต้องล้างช่องก่อนพิมพ์ทุกครั้ง)\n"
        "> ข้อ M04 เปลี่ยนตัวลวง D เป็น \"The chairs are arranged in a circle.\" เพราะภาพมีช่องกระจกที่เคาน์เตอร์ "
        "ทำให้ \"face a window\" อาจถูกได้\n\n## Prompts")
if "ผลรอบนี้" not in s:
    s = s.replace("## Prompts", note, 1)
p.write_text(s, encoding="utf-8")
print(s.count("| ผ่าน |"))
