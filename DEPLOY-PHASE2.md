# เฟส 2: เปิดคอร์ส + สมาชิก + ล็อกอิน + รับเงิน (โค้ดพร้อม ยังไม่เปิดใช้)

เว็บที่ออนไลน์ตอนนี้ยังเป็นเฟส 1 (`docs/` บน GitHub Pages) ไม่มีอะไรเปลี่ยน โค้ดเฟส 2 รอเจ้าของตัดสินใจและตั้งค่าตามข้อ 2

## 1. ทำอะไรไว้แล้ว

| ส่วน | ไฟล์ | ทำอะไร |
|---|---|---|
| สร้างเว็บเฟส 2 | `tools/build_site_phase2.py` | สร้าง `site/` (สาธารณะ) และ `site-private/` (เฉพาะสมาชิก) ห้าม commit ทั้งสองโฟลเดอร์ (.gitignore กันไว้แล้ว) |
| หน้าเว็บ | `site/` | หน้าแรก + `/test/` เหมือนเฟส 1 ทุกอย่าง และเพิ่ม `/course/` = รายการคอร์ส แผนที่คอร์ส บทเรียนฟรี (บทที่ขึ้นป้าย "ฟรี" เช่น L01–L03, Z01–Z04, J01–J02) และแบบทดสอบฟรี |
| เนื้อหาสมาชิก | `site-private/` | บทเรียนที่เหลือ Full Mock (mock, bmock, abmock) เสียงและรูปที่ใช้เฉพาะบทสมาชิก **ไม่อยู่ใน site/ เลย** หน้าเว็บโหลดผ่าน `/api/content/<ชุด>` หลังล็อกอินและมีสิทธิ์เท่านั้น สคริปต์ตรวจทุกครั้งว่าไม่มีเนื้อหาสมาชิกหลุดไปใน site/ |
| ระบบหลังบ้าน | `functions/api/` | Cloudflare Pages Functions: `/api/me`, `/api/auth/start`, `/api/auth/callback`, `/api/auth/logout`, `/api/content/...`, `/api/checkout`, `/api/payment/webhook` |
| ตัวเชื่อมล็อกอิน | `functions/_lib/auth/` | `dev` (ใช้ทดสอบในเครื่องเท่านั้น), `email` (ลิงก์เข้าสู่ระบบทางอีเมล), `line` (LINE Login) สองตัวหลังเป็นโครงไว้ ยังไม่เคยต่อของจริง ใช้ไม่ได้จนกว่าจะใส่คีย์ |
| ตัวเชื่อมรับเงิน | `functions/_lib/pay/` | `dev` (จ่ายปลอมทันที เฉพาะในเครื่อง), `omise` (บัตร + PromptPay), `stripe` เป็นโครงไว้เช่นกัน |
| ฐานข้อมูล | `db/schema.sql` | D1: users (อีเมลหรือรหัส LINE อย่างเดียว), sessions, login_tokens, entitlements (สิทธิ์คอร์ส), payments, webhook_events ไม่เก็บชื่อ เบอร์โทร หรือข้อมูลบัตร |
| ราคา | `config/catalog.json` | 9 คอร์ส ราคา `null` ทุกคอร์ส หน้าเว็บจึงขึ้น "สมัครสมาชิก · เร็วๆ นี้" และระบบไม่ยอมให้ซื้อ |
| ตั้งค่า Cloudflare | `wrangler.toml` | ค่าตัวอย่างเท่านั้น (id ปลอม ไม่มีรหัสลับ) |
| อัปโหลดเนื้อหาสมาชิก | `tools/upload_private.py` | ส่ง `site-private/` ขึ้น R2 |
| ทดสอบ | `tools/test_phase2.mjs` | ทดสอบทั้งระบบในเครื่อง 40 ข้อ |

การล็อกอินใช้คุกกี้ httpOnly ที่เซ็นด้วยรหัสลับ ความคืบหน้าการเรียนยังเก็บในเบราว์เซอร์เหมือนเดิม
คนที่ทำแบบทดสอบฟรีเห็นแค่คะแนนและข้อที่ผิด (มีข้อความบอกว่าเฉลยอยู่ในคอร์ส) เหมือนเฟส 1

## 2. เจ้าของต้องตัดสินใจ / ทำเอง

1. **เลือกวิธีล็อกอิน**: อีเมล (ต้องเลือกบริการส่งอีเมลด้วย เช่น Resend) และ/หรือ LINE Login (ต้องมี LINE Official Account / LINE Developers channel)
2. **เลือกผู้รับชำระเงิน**: Omise (ไทย รับ PromptPay ง่าย) หรือ Stripe ต้องสมัครบัญชีร้านค้าและยืนยันตัวตนธุรกิจเอง
3. **ตั้งราคา** ใน `config/catalog.json` (ช่อง `price` เป็นบาท) และเลือกว่าซื้อแล้วเรียนได้ตลอดไป (`access_days: null`) หรือกี่วัน
4. **สร้างบัญชี Cloudflare** แล้วสร้าง (คำสั่งรันหลัง `npx wrangler login`):
   - Pages project ชื่อ `ezpz-english`
   - D1: `npx wrangler d1 create ezpz` แล้วเอา id ไปใส่ `database_id` ใน `wrangler.toml` จากนั้น `npx wrangler d1 execute ezpz --remote --file db/schema.sql`
   - R2: `npx wrangler r2 bucket create ezpz-private` แล้ว `python -X utf8 tools/upload_private.py`
5. **ใส่รหัสลับ** (ห้ามใส่ในไฟล์ใน repo): `npx wrangler pages secret put SESSION_SECRET` (สุ่มยาว 32 ตัวขึ้นไป) และคีย์ของผู้ให้บริการที่เลือก เช่น `LINE_CHANNEL_ID`, `LINE_CHANNEL_SECRET`, `RESEND_API_KEY` + `MAIL_FROM`, `OMISE_SECRET_KEY` หรือ `STRIPE_SECRET_KEY` + `STRIPE_WEBHOOK_SECRET` แล้วแก้ `AUTH_PROVIDERS` / `PAY_PROVIDER` ใน `wrangler.toml`
6. **ตั้ง webhook** ที่หน้าผู้รับชำระเงิน: `https://ezpzenglish.xyz/api/payment/webhook?provider=omise` (หรือ `stripe`) และ callback ของ LINE: `https://ezpzenglish.xyz/api/auth/callback?provider=line`
7. **แก้ `mockup/privacy.html`** ก่อนเปิด: เพิ่มเรื่องบัญชีผู้ใช้ (เก็บอีเมลหรือรหัส LINE ไว้จำสิทธิ์คอร์ส), การชำระเงิน (ข้อมูลบัตรอยู่กับผู้ให้บริการชำระเงิน เราเก็บแค่ยอดและสถานะ), คุกกี้ล็อกอิน, ระยะเวลาเก็บ, ช่องทางขอลบบัญชี และใส่ `PRIVACY_CONTACT` ให้เรียบร้อย
8. **ย้าย DNS จาก GitHub Pages**: ผูกโดเมน ezpzenglish.xyz กับ Cloudflare Pages แล้วลบ A record 4 อันของ GitHub ที่ Namecheap (หรือย้าย nameserver ไป Cloudflare) **เก็บระเบียน TXT ของ Google ไว้** ไฟล์ยืนยัน Google ยังอยู่ใน site/
9. ทดสอบจริงด้วยโหมดทดสอบของผู้รับชำระเงินก่อน แล้วจึงเปิดขาย

## 3. ทดสอบในเครื่อง (ไม่ต้องมีบัญชี Cloudflare)

ต้องมี Node.js (wrangler 3 ใช้ได้กับ Node 21; ถ้าจะใช้ wrangler 4 ต้อง Node 22.12 ขึ้นไป)
```
python -X utf8 tools/export_lesson_player.py
python -X utf8 tools/build_site_phase2.py
npm install
copy .dev.vars.example .dev.vars
npx wrangler d1 execute ezpz --local --file db/schema.sql
python -m http.server 8797 --bind 127.0.0.1 --directory site-private     (หน้าต่างที่ 1: ไฟล์สมาชิกสำหรับทดสอบ)
npx wrangler pages dev site --port 8788                                   (หน้าต่างที่ 2)
node tools/test_phase2.mjs                                                           (หน้าต่างที่ 3)
```
เปิด http://127.0.0.1:8788/course/ : บทฟรีเปิดได้ บทอื่นขึ้นกุญแจ กด "เข้าสู่ระบบ" → "[DEV] เข้าสู่ระบบทันที" → "[DEV] ทดลองซื้อ (ไม่เสียเงิน)" แล้วบทนั้นจะเปิด
ปุ่ม [DEV] ใช้ได้เฉพาะเมื่อ `DEV_MODE=1` อยู่ใน `.dev.vars` และเปิดจากเครื่องตัวเอง (localhost) เท่านั้น ห้ามใส่ DEV_MODE บน Cloudflare

## 4. ตอนอัปเดตเนื้อหาหลังเปิดแล้ว
```
python -X utf8 tools/export_lesson_player.py
python -X utf8 tools/build_site_phase2.py
python -X utf8 tools/upload_private.py --only-json      (หรือไม่ใส่ --only-json ถ้ามีเสียง/รูปใหม่)
npx wrangler pages deploy site
```
