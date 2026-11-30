# ขึ้นเว็บเฟส 1 บนโดเมนของเรา (เปิดเฉพาะแบบทดสอบ)

## สร้างโฟลเดอร์เว็บ
```
python -X utf8 tools/export_lesson_player.py
python -X utf8 tools/build_site.py
```
ได้โฟลเดอร์ `docs/` (ประมาณ 83 ไฟล์ 36 MB) แล้ว commit + push ใน repo เดียวกัน GitHub Pages ขึ้นเว็บจาก `main:/docs` ให้เอง (ถ้าย้ายโฮสต์ ก็อัปโหลดโฟลเดอร์นี้ขึ้นโฮสต์ static ที่ไหนก็ได้)

| ที่อยู่ | คืออะไร |
|---|---|
| `/` | หน้าแรก (การ์ดแบบทดสอบ + วัดระดับ 15 ข้อ + คอร์สที่จะเปิด) |
| `/test/#short` | TOEIC แบบสั้น 40 ข้อ |
| `/test/#mock200` | TOEIC Full Mock 200 ข้อ (ไม่มีเฉลยละเอียด เฉลยอยู่ในคอร์ส) |
| `/test/#kp` | แนวสอบ ก.พ. 25 ข้อ |
| `/test/#tgat` | TGAT1 แบบสั้น 30 ข้อ |
| `/test/#alevel` | A-Level แบบสั้น 30 ข้อ |
| `/test/#krutest` | ครูผู้ช่วย วิชาเอกอังกฤษ 30 ข้อ |
| `/test/#abroadtest` | อ่านวิชาการแนว IELTS 24 ข้อ |
| `/test/` หรือที่อยู่อื่นทุกแบบ | รายการแบบทดสอบ |

## ที่อยู่ปัจจุบัน (GitHub Pages + โดเมนของเรา)
- เว็บ: https://ezpzenglish.xyz/ (ที่อยู่เดิม https://marchnoppadon-dev.github.io/ezpz-english/ จะพาไปที่โดเมนนี้เอง)
- DNS ที่ Namecheap (Advanced DNS): A @ → 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 · CNAME www → marchnoppadon-dev.github.io.
- ไฟล์ `docs/CNAME` (สร้างโดย build_site.py) บอก GitHub ว่าใช้โดเมนนี้ ห้ามลบ
- repo (สาธารณะ): https://github.com/marchnoppadon-dev/ezpz-english · ต้นฉบับอยู่ที่ root เว็บอยู่ใน `docs/`
- อัปเดตเว็บ:
```
python -X utf8 tools/export_lesson_player.py
python -X utf8 tools/build_site.py
git pull --rebase
git add -A
git commit -m "Update tests"
git push
```
GitHub สร้างเว็บใหม่ให้เองภายใน 1–2 นาทีหลัง push

## ทำไมเข้าคอร์สไม่ได้
- หน้า `test/` เปิดโหมด `EZPZ_TEST_ONLY` เส้นทางคอร์สทุกเส้น (#map, #l01, #gov, #z04 ...) จะไปที่รายการแบบทดสอบ
- ไฟล์ข้อมูลคอร์ส (course.json, gov.json, grammar.json ฯลฯ) **ไม่ได้อยู่ในโฟลเดอร์เลย** จึงเปิดคอร์สไม่ได้แม้จะพิมพ์ที่อยู่เอง
- หน้าผลสอบไม่มีปุ่มพาไปคอร์ส ตารางหมวดที่ควรทวนเขียนว่า "คอร์สเปิดเร็วๆ นี้"

## ยังเหมือนเดิม
- ผลสอบทุกแบบส่งเข้า Google Form ฟอร์มเดิม (ผู้สอบกรอกช่องทางติดต่อและติ๊กยินยอมเอง)
- ความคืบหน้าและคำตอบที่ทำค้างเก็บในเบราว์เซอร์ของผู้สอบเท่านั้น ย้ายโดเมนแล้วข้อมูลที่เคยทำบนลิงก์ claude.ai จะไม่ตามมา

## ก่อนอัปโหลดทุกครั้ง
- ถ้าแก้ข้อสอบหรือหน้าแรก ให้รัน 2 คำสั่งด้านบนใหม่ แล้ว commit + push
- ห้ามคัดลอกไฟล์จาก `player/` ขึ้นโดเมนตรงๆ เพราะในนั้นมีข้อมูลคอร์สทั้งหมด

## ตอนเปิดคอร์ส (เฟส 2)
- โค้ดเฟส 2 ทำไว้แล้ว (สร้างด้วย `tools/build_site_phase2.py` ขึ้น Cloudflare Pages) ดู `DEPLOY-PHASE2.md` · ห้ามแก้ `tools/build_site.py` ให้ส่งไฟล์คอร์ส
