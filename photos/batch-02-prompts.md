# ภาพ Part 1 · Batch 02 (16 ภาพ) สำหรับบทเรียน L02 "Part 1 ภาพคน"

## วิธีใช้ (เหมือน Batch 01)
1. ตั้ง Flow เป็น **4:3** ในเมนูตั้งค่า แล้วคัดลอก prompt ทั้งก้อนไปวาง
2. ตรวจภาพกับคอลัมน์ **ต้องเห็น** และ **ห้ามมี** ถ้าสิ่งที่ห้ามมีโผล่มาแม้แต่นิดเดียว ตัวลวงจะกลายเป็นคำตอบที่ถูกไปด้วย ภาพนั้นใช้ไม่ได้
3. ถ้าผิดจุดเล็กน้อย ให้ใช้**แก้เฉพาะจุด** (edit) แทนการเจนใหม่ทั้งภาพ
4. ส่งภาพมาในแชตได้เลย ผมตรวจแล้วบันทึกเป็น `photos/<รหัส>.jpg` ให้

> **จุดที่ต้องระวังเป็นพิเศษในชุดนี้**
> - ภาพชุดนี้เป็นภาพคนทั้งหมด จุดพลาดหลักคือ AI ชอบ**เติมคนเข้ามาเป็นฉากหลัง** prompt จึงระบุจำนวนคนชัดๆ ทุกภาพ
> - หลายข้อสอน "wearing (ใส่อยู่แล้ว) กับ putting on (กำลังใส่)" ภาพ **7 และ 15** ต้องเห็นว่าถุงมือหรือผ้ากันเปื้อนถูกใส่เรียบร้อยแล้ว มือไม่ได้กำลังจับ
> - หลายข้อใช้กับดัก **being** (เช่น "ม่านกำลังถูกปิด") ภาพจึงต้องไม่มีใครแตะสิ่งนั้นเลย
> - **ป้ายหรือโปสเตอร์ให้เป็นป้ายเปล่า** (ภาพ 11)

> **ผลรอบนี้ (Claude สร้างผ่าน Chrome, 25 พ.ย. 2026):** ผ่านครบ 16 ภาพ ใช้ 17 รอบ (เฉลี่ย 1.06 รอบต่อภาพ) ไม่เสียเครดิต
> - ภาพ 5: รอบแรกดูเหมือนกำลังพิมพ์ ไม่ใช่เสียบสาย จึงแก้ prompt ให้ปลั๊กเป็นจุดเด่น (v2)
> - ภาพ 6, 7, 13, 14: มีของที่ตัวลวงพูดถึงอยู่ในภาพ (เตียงตรวจ, ต้นไม้, กล่องบนพื้น, ที่ใส่นามบัตร) แต่ไม่มีใครทำสิ่งนั้น ตัวลวงจึงยังผิดชัด และได้แก้คำอธิบายตัวลวงให้ตรงกับภาพแล้ว

## ตารางตรวจภาพ

| # | รหัส | ภาพ | ต้องเห็น | ห้ามมี | ประโยคคำตอบ | ครั้งที่สร้าง | ผล |
|---|---|---|---|---|---|---|---|
| 1 | FND-L02-P01 | ออฟฟิศ: รดน้ำต้นไม้ | น้ำไหลจากบัวรดน้ำลงกระถาง, เธอยืนอยู่ | หน้าต่างที่กำลังเปิด, การขุดดิน/ปลูก, เธอนั่ง | She's watering some plants. | 1 | ผ่าน |
| 2 | FND-L02-P02 | คาเฟ่: 2 คนดูเมนู | ทั้งคู่ถือเมนูที่เปิดอยู่ | ขวดน้ำหรือเหยือกที่กำลังรินน้ำ, เงินหรือบัตร, พนักงานเสิร์ฟ, อาหาร | They're looking at menus. | 1 | ผ่าน |
| 3 | FND-L02-P03 | เข็นรถเข็นกล่อง | รถเข็น 2 ล้อ + กล่อง 3 ใบ, มือจับทั้งสองข้าง, ประตูปิด | รถบรรทุก/รถตู้, เทปปิดกล่องในมือ, ประตูเปิด | He's pushing a cart with some boxes. | 1 | ผ่าน |
| 4 | FND-L02-P04 | จับมือที่ล็อบบี้ | จับมือกันชัดเจน, แฟ้มอยู่ใต้แขนผู้หญิง | ใครนั่ง, แฟ้มที่กำลังส่งให้กัน, แถวคนรอ | They're shaking hands with each other. | 1 | ผ่าน |
| 5 | FND-L02-P05 | เสียบสายแล็ปท็อป | ปลั๊กกำลังเข้าช่องข้างแล็ปท็อป, หูฟังวางบนโต๊ะ, แล็ปท็อปเปิด | หูฟังบนหัวหรือในมือ, มือจับแก้ว | He's connecting a cable to a computer. | 2 | ผ่าน |
| 6 | FND-L02-P06 | คลินิก: วัดความดัน | ผ้าพันแขนวัดความดันบนต้นแขน, ผู้ป่วยนั่ง, ตู้ปิด | เตียงคนไข้, ตู้เปิดหรือมือแตะตู้, มือกำลังพับแขนเสื้อ | A nurse is checking a patient's blood pressure. | 1 | ผ่าน |
| 7 | FND-L02-P07 | ครัว: เช็ดเคาน์เตอร์ | ถุงมือใส่อยู่บนมือทั้งสองข้าง, ผ้าเช็ดบนเคาน์เตอร์, อ่างว่าง | จาน/ฟองน้ำในอ่าง, ต้นไม้, มือกำลังดึงถุงมือ | She's cleaning a counter. | 1 | ผ่าน |
| 8 | FND-L02-P08 | ผู้ชมปรบมือ | มือผู้ชมประกบกัน, นักกีตาร์บนเวที, ม่านเปิดสุด | คนยืนจัดเก้าอี้, มือนักดนตรีอยู่ที่ลูกบิดตั้งสาย, คนจับม่าน | The audience is applauding a performer. | 1 | ผ่าน |
| 9 | FND-L02-P09 | โรงงาน: ตรวจชิ้นส่วน | ถือชิ้นส่วนโลหะระดับสายตา, แว่นนิรภัยใส่อยู่, สายพาน | กล่องหรือการแพ็กของ, เครื่องมือซ่อม, มือจับแว่น, คนอื่น | She's inspecting a component. | 1 | ผ่าน |
| 10 | FND-L02-P10 | โรงแรม: ยื่นคีย์การ์ด | การ์ดอยู่ระหว่างมือสองคนกลางเคาน์เตอร์, กระเป๋าตั้งตรงปิดอยู่ | กระเป๋าเปิด, บันได, มือบนกระดิ่ง | A card is being passed across a counter. | 1 | ผ่าน |
| 11 | FND-L02-M01 | ร้านค้า: ติดโปสเตอร์ | มือทั้งสองกดโปสเตอร์เปล่าบนผนัง, ม้วนเทปบนโต๊ะ | ตัวหนังสือบนโปสเตอร์, ปากกา/กระดานเขียน, มือจับสินค้า | He's putting up a poster. | 1 | ผ่าน |
| 12 | FND-L02-M02 | ออฟฟิศ: ดูเอกสารด้วยกัน | ทั้งคู่มองกระดาษแผ่นเดียวกัน, ปากกาชี้ตัวเลข, แล็ปท็อปปิด | แล็ปท็อปเปิด, ปลายปากกาแตะกระดาษเหมือนเซ็น, เครื่องพิมพ์ | They're reviewing a document together. | 1 | ผ่าน |
| 13 | FND-L02-M03 | ห้องเก็บของ: เอื้อมหยิบ | เขย่งเท้า แขนเหยียดขึ้นไปหากล่องบนชั้นบนสุด | บันได/เก้าอี้ยืน, โต๊ะ, กล่องบนพื้น | She's reaching for an item on a shelf. | 1 | ผ่าน |
| 14 | FND-L02-M04 | เคาน์เตอร์บริการ | พนักงานชี้จอแท็บเล็ตให้ลูกค้าดู, ป้ายชื่อบนพนักงาน, ที่กั้นคิวว่าง | คนต่อแถว, นามบัตร, มือแตะป้ายชื่อ | A staff member is assisting a customer. | 1 | ผ่าน |
| 15 | FND-L02-M05 | ร้านอาหาร: รินกาแฟ | กาแฟไหลจากกาลงแก้ว, ผ้ากันเปื้อนผูกเรียบร้อย, เก้าอี้ว่าง | ลูกค้านั่ง, มือที่ผ้ากันเปื้อน, จานที่กำลังถูกเก็บ | He's filling a cup with a beverage. | 1 | ผ่าน |
| 16 | FND-L02-M06 | สัมภาษณ์งาน | ผู้สัมภาษณ์ 2 คนนั่งหลังโต๊ะ, ผู้สมัครกำลังพูด, แก้วน้ำเต็มทุกใบ | คนยืน, เหยือกที่กำลังรินน้ำ, การแจกเอกสาร | An applicant is being interviewed. | 1 | ผ่าน |

## Prompts

### 1 · FND-L02-P01
```
Photorealistic stock photograph, eye-level, 4:3 landscape. A woman in smart office clothes stands beside a windowsill lined with green potted plants in a bright open-plan office. She holds a small green watering can and a stream of water is pouring from its spout into one of the pots. Empty desks with computer monitors are behind her. She is the only person in the photo. Soft daylight, natural colors, realistic hands.
```

### 2 · FND-L02-P02
```
Photorealistic stock photograph, eye-level, 4:3 landscape. A man and a woman sit across from each other at a small round cafe table. Each of them holds an open paper menu with both hands and reads it. Two empty drinking glasses stand on the bare table. A large window with soft daylight is behind them. They are the only two people in the photo. Warm natural colors, realistic hands, menus with blank pages.
```

### 3 · FND-L02-P03
```
Photorealistic stock photograph, eye-level, 4:3 landscape. A delivery worker in a plain blue uniform pushes a two-wheeled metal hand truck along a city sidewalk. Three sealed cardboard boxes are stacked on the hand truck, and he grips both handles. He is walking toward the closed glass entrance doors of a modern office building. He is the only person in the photo, and the street beside the sidewalk is empty. Daylight, realistic hands, plain unbranded boxes.
```

### 4 · FND-L02-P04
```
Photorealistic stock photograph, eye-level, 4:3 landscape. In a bright office reception area, a man and a woman in business suits stand facing each other and shake hands, smiling. The woman holds a closed blue folder tucked under her other arm. An empty reception desk and a tall potted plant are in the background. They are the only two people in the photo. Soft daylight, realistic hands.
```

### 5 · FND-L02-P05 (v2: v1 looked like typing, so the plug is now in focus)
\Photorealistic stock photograph, eye-level medium shot, 4:3 landscape. A young man sits at a wooden desk beside an open laptop that is turned sideways toward the camera. His right hand holds the white plug at the end of a charging cable and is pushing it into the charging port on the side of the laptop; the plug, the port and his fingers are clearly visible and in sharp focus in the foreground. His left hand rests flat on the desk, away from the keyboard. A pair of over-ear headphones lies flat on the desk, and a coffee mug stands beside them. A bookshelf is in the background. He is the only person in the photo. Soft daylight, realistic hands, blank laptop screen.
\
### 6 · FND-L02-P06
```
Photorealistic stock photograph, eye-level, 4:3 landscape. In a clean, bright clinic room, a female nurse in light blue scrubs wraps a blood pressure cuff around the upper arm of an older man who sits on a chair. His arm rests on a small side table. A closed white wall cabinet with blank labels is behind them. They are the only two people in the photo. Even clinical lighting, realistic hands.
```

### 7 · FND-L02-P07
```
Photorealistic stock photograph, eye-level, 4:3 landscape. In a bright modern apartment kitchen, a woman wearing yellow rubber gloves on both hands wipes a white countertop with a blue cleaning cloth. A spray bottle stands on the counter beside her. The stainless-steel sink next to her is completely empty and dry. She is the only person in the photo. Daylight from a window, realistic hands.
```

### 8 · FND-L02-P08
```
Photorealistic stock photograph, eye-level from the back of the room, 4:3 landscape. Inside a small community hall, about ten audience members sit in rows of folding chairs and clap their hands, looking toward a low stage. On the stage, one guitarist stands holding an acoustic guitar at his side and smiles at the audience. The red stage curtains are fully open and tied back at both sides. Warm stage lighting, documentary style.
```

### 9 · FND-L02-P09
```
Photorealistic stock photograph, eye-level, 4:3 landscape. In a clean factory, a female worker wearing clear safety glasses and a hair net holds a small shiny metal part up at eye level between her fingers and examines it closely. In front of her, a conveyor belt carries a line of identical metal parts. Large machines fill the background. She is the only person in the photo. Bright industrial lighting, realistic hands.
```

### 10 · FND-L02-P10
```
Photorealistic stock photograph, eye-level, 4:3 landscape. At a hotel front desk, a female receptionist reaches across the counter and hands a plastic key card to a male guest, and both of their hands are touching the card. A closed suitcase stands upright beside the guest with its handle extended. A small silver service bell and a computer monitor sit on the counter. They are the only two people in the photo. Warm lobby lighting, realistic hands.
```

### 11 · FND-L02-M01
```
Photorealistic stock photograph, eye-level, 4:3 landscape. Inside a retail store, a man stands facing a white wall and presses a large blank poster flat against the wall with both palms, smoothing its top corners. The poster has no text or images, just a plain light color. A roll of tape lies on a small table beside him. Shelves of neatly arranged products are behind him. He is the only person in the photo. Bright store lighting, realistic hands.
```

### 12 · FND-L02-M02
```
Photorealistic stock photograph, eye-level, 4:3 landscape. Two office workers, a man and a woman, sit side by side at a desk and look together at a single printed spreadsheet that the woman holds in both hands. The man points at one number on the page with the closed tip of a pen, held just above the paper. A calculator and a closed laptop lie on the desk. They are the only two people in the photo. Soft office lighting, realistic hands.
```

### 13 · FND-L02-M03
```
Photorealistic stock photograph, eye-level, 4:3 landscape. In a small office supply room, a woman stands on her tiptoes on the floor with her right arm fully stretched upward, reaching toward a box of printer paper on the top shelf of a tall metal shelving unit. The lower shelves hold neatly stacked office supplies. She is the only person in the photo. Bright even lighting, plain unbranded boxes, realistic hands.
```

### 14 · FND-L02-M04
```
Photorealistic stock photograph, eye-level, 4:3 landscape. At a customer service counter, a male staff member wearing a name badge on his shirt leans forward and points at the screen of a tablet on the counter. A female customer standing on the other side of the counter looks at the tablet. A queue barrier with a retractable belt stands beside the counter, and the area behind it is empty. They are the only two people in the photo. Bright lighting, blank screen, blank badge, realistic hands.
```

### 15 · FND-L02-M05
```
Photorealistic stock photograph, eye-level, 4:3 landscape. In a quiet restaurant before opening, a waiter wearing a neatly tied black apron pours coffee from a glass coffee pot into a white cup on a table that is already set with plates, napkins and cutlery. Both chairs at the table are empty. Large windows with daylight are in the background. He is the only person in the photo. Realistic hands, visible stream of coffee.
```

### 16 · FND-L02-M06
```
Photorealistic stock photograph, eye-level, 4:3 landscape. In a small bright office, two interviewers, a man and a woman, sit side by side behind a desk, facing a young female job candidate who sits across from them. The candidate is speaking and gesturing with one hand. The male interviewer writes notes on a clipboard. A full glass of water stands on the desk in front of each person. All three people are seated, and they are the only people in the photo. Soft daylight, realistic hands.
```
