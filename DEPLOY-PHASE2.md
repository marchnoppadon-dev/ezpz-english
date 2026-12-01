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
| **เฟส 3 องค์กร** | `/org/`, `functions/api/org/`, `functions/api/assess/`, `functions/api/progress.js`, `functions/api/admin/org.js` | บริษัท ที่นั่ง แบบวัดระดับ 40 ข้อ (สุ่ม ตรวจบนเซิร์ฟเวอร์) เป้าหมาย แดชบอร์ด HR Achievement ดู REQUIREMENTS ข้อ 12 คลังข้ออยู่ที่ `site-private/assess/` ทดสอบ `tools/test_phase3.mjs` (68 ข้อ) |

การล็อกอินใช้คุกกี้ httpOnly ที่เซ็นด้วยรหัสลับ ความคืบหน้าการเรียนยังเก็บในเบราว์เซอร์เหมือนเดิม
คนที่ทำแบบทดสอบฟรีเห็นแค่คะแนนและข้อที่ผิด (มีข้อความบอกว่าเฉลยอยู่ในคอร์ส) เหมือนเฟส 1

## 2. เจ้าของต้องตัดสินใจ / ทำเอง

1. **เลือกวิธีล็อกอิน**: **Google (Gmail)** ตามที่เจ้าของเลือกเมื่อ 1 ธ.ค. 2569 และเสริมด้วยอีเมล (ต้องเลือกบริการส่งอีเมล เช่น Resend) และ/หรือ LINE Login ได้
   - Google: Google Cloud console → APIs & Services → OAuth consent screen (ใส่ชื่อ EZPZ English, โดเมน, ลิงก์ privacy.html) → Credentials → Create OAuth client ID (Web application) → Authorized redirect URI: `https://ezpzenglish.xyz/api/auth/callback?provider=google` แล้วใส่ secret `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` และตั้ง `AUTH_PROVIDERS = "google"` ใน `wrangler.toml`
   - ขอแค่ scope `openid email`: ได้อีเมลที่ยืนยันแล้วอย่างเดียว ไม่เอาชื่อหรือรูป บัญชี Gmail กับบัญชีอีเมลลิงก์ที่อีเมลเดียวกันคือบัญชีเดียวกัน
   - หลังเข้าสู่ระบบครั้งแรก หน้าเว็บถามโปรไฟล์สั้นๆ: เป้าหมาย (บังคับ), ระดับที่ประเมินเอง, เดือนที่จะสอบ, รู้จักจากไหน, ยินยอมรับข่าวสาร (ไม่บังคับ) ข้ามได้
2. **เลือกผู้รับชำระเงิน**: Omise (ไทย รับ PromptPay ง่าย) หรือ Stripe ต้องสมัครบัญชีร้านค้าและยืนยันตัวตนธุรกิจเอง
3. **ตั้งราคา** ใน `config/catalog.json` (ช่อง `price` เป็นบาท) และเลือกว่าซื้อแล้วเรียนได้ตลอดไป (`access_days: null`) หรือกี่วัน
4. **สร้างบัญชี Cloudflare** แล้วสร้าง (คำสั่งรันหลัง `npx wrangler login`):
   - Pages project ชื่อ `ezpz-english`
   - D1: `npx wrangler d1 create ezpz` แล้วเอา id ไปใส่ `database_id` ใน `wrangler.toml` จากนั้น `npx wrangler d1 execute ezpz --remote --file db/schema.sql`
   - R2: `npx wrangler r2 bucket create ezpz-private` แล้ว `python -X utf8 tools/upload_private.py`
5. **ใส่รหัสลับ** (ห้ามใส่ในไฟล์ใน repo): `npx wrangler pages secret put SESSION_SECRET` (สุ่มยาว 32 ตัวขึ้นไป), `npx wrangler pages secret put ADMIN_TOKEN` (สุ่มยาว 32 ตัวขึ้นไป ใช้เปิดบริษัทในเฟส 3 เก็บไว้กับเจ้าของคนเดียว) และคีย์ของผู้ให้บริการที่เลือก เช่น `LINE_CHANNEL_ID`, `LINE_CHANNEL_SECRET`, `RESEND_API_KEY` + `MAIL_FROM`, `OMISE_SECRET_KEY` หรือ `STRIPE_SECRET_KEY` + `STRIPE_WEBHOOK_SECRET` แล้วแก้ `AUTH_PROVIDERS` / `PAY_PROVIDER` ใน `wrangler.toml`
6. **ตั้ง webhook** ที่หน้าผู้รับชำระเงิน: `https://ezpzenglish.xyz/api/payment/webhook?provider=omise` (หรือ `stripe`) และ callback ของ LINE: `https://ezpzenglish.xyz/api/auth/callback?provider=line`
7. **แก้ `mockup/privacy.html`** ก่อนเปิด: เพิ่มเรื่องบัญชีผู้ใช้ (เก็บอีเมลหรือรหัส LINE ไว้จำสิทธิ์คอร์ส), การชำระเงิน (ข้อมูลบัตรอยู่กับผู้ให้บริการชำระเงิน เราเก็บแค่ยอดและสถานะ), คุกกี้ล็อกอิน, ระยะเวลาเก็บ, ช่องทางขอลบบัญชี และใส่ `PRIVACY_CONTACT` ให้เรียบร้อย
8. **ย้าย DNS จาก GitHub Pages**: ผูกโดเมน ezpzenglish.xyz กับ Cloudflare Pages แล้วลบ A record 4 อันของ GitHub ที่ Namecheap (หรือย้าย nameserver ไป Cloudflare) **เก็บระเบียน TXT ของ Google ไว้** ไฟล์ยืนยัน Google ยังอยู่ใน site/
9. ทดสอบจริงด้วยโหมดทดสอบของผู้รับชำระเงินก่อน แล้วจึงเปิดขาย

## ขายผ่าน LINE OA ก่อนมีระบบจ่ายเงิน (รหัสเปิดคอร์ส)

ใช้ได้ทันทีหลังเปิดเฟส 2 แม้ยังไม่ได้เลือก Omise/Stripe และยังไม่ตั้งราคา
1. ใส่ลิงก์เพิ่มเพื่อน LINE OA ใน `config/catalog.json` ช่อง `line_oa` (เช่น `https://lin.ee/xxxx`) แล้วสร้างเว็บใหม่ บทสมาชิกทุกบทจะมีปุ่ม "สั่งซื้อทาง LINE" และช่อง "มีรหัสคอร์สแล้ว?"
2. ลูกค้าทักแชต แอดมินรับเงิน แล้วสร้างรหัส (ใช้ได้ครั้งเดียว ระบบเก็บแค่ค่า hash ของรหัส แอดมินต้องคัดลอกจากผลลัพธ์ทันที):
```
curl -X POST https://ezpzenglish.xyz/api/admin/codes -H "authorization: Bearer <ADMIN_TOKEN>" -H "content-type: application/json" -d "{\"course\":\"toeic-foundation\",\"days\":180,\"note\":\"LINE order 001\"}"
```
   `course` = id ใน `config/catalog.json` หรือ `all` · `days` = เรียนได้กี่วันหลังใช้รหัส (ไม่ใส่ = ตาม `access_days`) · `count` = สร้างทีละหลายรหัส (สูงสุด 200) · `valid_days` = รหัสต้องใช้ภายในกี่วัน · `note` ห้ามใส่ชื่อหรือเบอร์ลูกค้า
3. ส่งรหัส `EZPZ-XXXXX-XXXXX` ให้ลูกค้า ลูกค้าเข้าสู่ระบบแล้วกรอกในบทที่ล็อกอยู่ คอร์สเปิดทันที ซื้อซ้ำ (ต่ออายุ) จะต่อจากวันหมดอายุเดิม
- ดูว่าบัญชีไหนเปิดอะไรได้บ้าง: `GET /api/admin/user?email=ลูกค้า@gmail.com` (บัญชี LINE: `?kind=line&subject=U...`)
- เปิดคอร์สให้อีเมลโดยตรงโดยไม่ใช้รหัส (ลูกค้ายังไม่ต้องเคยเข้าสู่ระบบ): `POST /api/admin/user {"email": "...", "grant": "gov-english", "days": 365}` · ยกเลิก: `{"email": "...", "revoke": "gov-english"}`
- ดูรหัสที่สร้างและสถานะการใช้: `GET /api/admin/codes?course=toeic-foundation`
- กรอกผิดได้ 10 ครั้งต่อชั่วโมงต่อบัญชี

**รายชื่อสำหรับโฆษณา (เฉพาะคนที่ติ๊กยินยอมรับข่าวสาร):** `GET /api/admin/marketing?goal=toeic&format=googleads` ได้ไฟล์ CSV คอลัมน์ `Email` อัปโหลดเป็น Customer Match ใน Google Ads (ใช้ทำกลุ่มเป้าหมายหรือหาคนคล้ายกัน) · `?format=json` ดูจำนวนตามเป้าหมาย · ไม่ใส่ `format` ได้ CSV พร้อมเป้าหมาย ระดับ เดือนสอบ ช่องทาง คนที่ถอนความยินยอมหายจากรายชื่อทันที
หมายเหตุ: การล็อกอินด้วย Gmail ไม่ได้ส่งพฤติกรรมของผู้ใช้ให้ Google Ads เอง กลุ่มเป้าหมายมาจาก (1) รายชื่อข้างบน และ (2) แท็ก Google Ads บนเว็บ

**Google Ads:** หน้าเว็บส่งเหตุการณ์ `ezpz_line_click` (กดสั่งซื้อทาง LINE) `ezpz_redeem` (ใช้รหัสสำเร็จ) และ `ezpz_profile` (กรอกโปรไฟล์ พร้อมเป้าหมาย) เข้า `window.dataLayer` ไว้แล้ว แต่ยังไม่ได้ติดแท็ก Google Ads/GA4 ต้องมี (1) รหัสแท็กหรือ Conversion ID ของเจ้าของ และ (2) แถบขอความยินยอมคุกกี้ + แก้ `privacy.html` เพราะคุกกี้โฆษณาต้องขอความยินยอมตาม PDPA

## เฟส 3: เปิดบริษัทใหม่ (หลังบริษัทโอนเงินแล้ว)

ระบบเก็บเงินบริษัทยังไม่ทำ เจ้าของรับเงินเอง แล้วรันคำสั่งนี้ (แทน `<ADMIN_TOKEN>` และอีเมลของ HR บริษัท):
```
curl -X POST https://ezpzenglish.xyz/api/admin/org -H "authorization: Bearer <ADMIN_TOKEN>" -H "content-type: application/json" --data-binary @org.json
```
โดย `org.json` (บันทึกเป็น UTF-8 เพื่อให้ชื่อภาษาไทยถูก):
```
{ "action": "create", "name": "บริษัท ตัวอย่าง จำกัด", "seats": 30, "days": 365, "admin": { "email": "hr@company.co.th" } }
```
ได้ `join_code` กลับมา HR เข้า https://ezpzenglish.xyz/org/ ด้วยอีเมลนั้นก็เห็นแดชบอร์ดและลิงก์เชิญพนักงาน
เพิ่มที่นั่ง/ต่ออายุ: `{ "action": "update", "org_id": "org_...", "seats": 50, "days": 365 }` · จำกัดคอร์ส: `"courses": ["toeic-foundation", "grammar-zero"]` (ค่าเริ่มต้นคือทุกคอร์ส) · ดูรายชื่อบริษัท: `GET /api/admin/org`

ฐานข้อมูลที่สร้างไว้ก่อนมีเฟส 3: รัน `npx wrangler d1 execute ezpz --remote --file db/schema.sql` อีกครั้ง (ใช้ `IF NOT EXISTS` ข้อมูลเดิมไม่หาย) และอัปโหลด `site-private/assess/` ด้วย `tools/upload_private.py`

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
node tools/test_phase3.mjs                                                           (เฟส 3: ต้องมี ADMIN_TOKEN ใน .dev.vars)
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
