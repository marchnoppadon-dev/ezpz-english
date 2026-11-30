# EZPZ English: คู่มือรับช่วงงาน

อ่านไฟล์นี้ก่อนเริ่ม ถ้าใช้ Claude Code ให้เปิดโฟลเดอร์นี้ได้เลย Claude จะอ่านไฟล์สกิล `.claude/skills/ezpz-english/SKILL.md` เองและทำงานตามวิธีของโปรเจกต์

## โปรเจกต์นี้คืออะไร
เว็บแบบทดสอบและคอร์สภาษาอังกฤษสำหรับคนไทย แบ่งตามเป้าหมาย (TOEIC, สอบราชการ ก.พ., TGAT/A-Level, ครูผู้ช่วย, ไปเรียนต่อแนว IELTS, สมัครงาน, ปูพื้นไวยากรณ์)

- **เว็บที่เปิดแล้ว (เฟส 1):** https://ezpzenglish.xyz เปิดเฉพาะแบบทดสอบฟรี 8 แบบ ยังไม่เปิดคอร์ส
- **repo นี้ (`ezpz-english-source`, ส่วนตัว):** ต้นฉบับทั้งหมด ข้อสอบ บทเรียน เสียง รูป และสคริปต์สร้างเว็บ
- **repo `ezpz-english` (สาธารณะ):** เฉพาะไฟล์เว็บที่สร้างแล้ว GitHub Pages ใช้ repo นี้ อย่าแก้ไฟล์ในนั้นตรงๆ ให้แก้ที่ต้นฉบับแล้วสร้างใหม่

## ติดตั้งครั้งแรก
1. ติดตั้ง Python 3.12 และ Git
2. `pip install -r requirements.txt`
3. Clone repo นี้ แล้ว clone เว็บไว้ในโฟลเดอร์ `site/`:
   ```
   git clone https://github.com/marchnoppadon-dev/ezpz-english-source.git ezpz-english
   cd ezpz-english
   git clone https://github.com/marchnoppadon-dev/ezpz-english.git site
   ```
4. สร้างไฟล์ทั้งหมดครั้งแรก (ดูหัวข้อถัดไป)

## คำสั่งที่ใช้บ่อย
```
python -X utf8 tools/apply_patches.py
python -X utf8 tools/export_lesson_player.py
python -X utf8 tools/sync_pages.py
python -X utf8 tools/export_review_data.py
python -X utf8 tools/qc_items.py        (ทุกหมวดต้องได้ 0)
python -X utf8 tools/build_site.py      (สร้างเว็บเฟส 1 ลงใน site/)
```
อัปเว็บจริง: `cd site` แล้ว `git pull --rebase`, `git add -A`, `git commit -m "..."`, `git push` เว็บจะอัปเดตใน 1–2 นาที

ดูเว็บในเครื่อง: `python -m http.server 8772 --directory site` แล้วเปิด http://localhost:8772

## กฎที่ห้ามพลาด
1. **ห้ามอัปข้อมูลส่วนตัวของผู้ทดสอบ** (ไฟล์ CSV จาก Google Form และ `pilot/replies-*.md`) ขึ้น git หรือที่ไหนก็ตาม ไฟล์ `.gitignore` กันไว้แล้ว
2. **ข้อสอบทุกข้อต้องแต่งใหม่** ห้ามคัดลอกข้อสอบจริงของ ETS, IELTS, สำนักงาน ก.พ. หรือ ทปอ.
3. **เฟส 1 ห้ามมีข้อมูลคอร์สบนเว็บ** สคริปต์ `build_site.py` จะหยุดทำงานถ้ามีไฟล์คอร์สหลุดเข้าไป
4. **ห้ามลบ** `site/CNAME` (ผูกโดเมน) และ `site/googlea17995944ffddcd5.html` (ยืนยันเจ้าของกับ Google Search Console) สคริปต์สร้างให้เองอยู่แล้ว
5. แก้ข้อสอบแล้วต้องรันคำสั่งชุดด้านบนจนถึง `qc_items.py` ทุกครั้ง

## งานที่เหลือ (30 พ.ย. 2569)
**เฟส 1 (ตอนนี้)**
- หาคนมาลองทำแบบทดสอบ 30–50 คน (ข้อความชวนอยู่ใน `pilot/pilot-kit.md`) แล้วใช้ผลปรับความยากของข้อสอบ
- ทำหน้านโยบายความเป็นส่วนตัว (PDPA) บนเว็บ

**ก่อนเปิดคอร์ส (เฟส 2)**
- ทำวิดีโอทุกบท (สคริปต์อยู่ใน `video-script.md` ของแต่ละบท)
- ให้ติวเตอร์ตรวจข้อสอบ (หน้ารีวิวสร้างจาก `review/`) เริ่มจาก Grammar Zero และ ก.พ.
- ระบบสมาชิก ล็อกอิน และรับชำระเงิน (ตอนนี้ความคืบหน้าเก็บในเบราว์เซอร์อย่างเดียว)
- ย้ายโฮสต์ไป Cloudflare Pages ก่อนเริ่มขาย (GitHub Pages ห้ามใช้ทำเว็บขายของ)
- สร้างเว็บเวอร์ชันเปิดคอร์ส และเปลี่ยนโลโก้ในหน้าคอร์สเป็นโลโก้ลูกโป่งใหม่

**ทำเพิ่มได้**
- Grammar Zero บทเสริม a/an/the, นามนับได้-นับไม่ได้, คำบุพบท
- IELTS Mock ข้อดูแผนที่/แผนผัง · คอร์สพูด · เกม Club

## เอกสารอื่น
- **`REQUIREMENTS.md` ความต้องการและการตัดสินใจทั้งหมดของเจ้าของ (อ่านก่อนเปลี่ยนอะไรก็ตาม)**
- `README.md` ภาพรวมเดิมของโปรเจกต์ · `DEPLOY-PHASE1.md` วิธีขึ้นเว็บ · `SUMMARY-2026-11-28.md` บันทึกงาน
- `course/<คอร์ส>/README.md` รายละเอียดแต่ละคอร์ส
