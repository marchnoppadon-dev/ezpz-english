# ภาพ Part 1 · Batch 01 (10 ภาพแรก) สำหรับ Google Flow

## วิธีใช้
1. คัดลอก **Prompt** ของแต่ละภาพไปวางใน Flow ทั้งข้อความ (ส่วนท้ายที่เป็นสไตล์ภาพรวมอยู่ในแต่ละ prompt แล้ว)
2. ตั้งสัดส่วนภาพเป็น **แนวนอน** (4:3 ถ้ามี ถ้าไม่มีใช้ 16:9) และสร้างครั้งละ 4 ภาพ
3. ตรวจภาพที่ได้กับคอลัมน์ **ต้องเห็น** และ **ห้ามมี** ในตาราง ถ้ามีสิ่งที่ห้ามมีแม้แต่นิดเดียว ภาพนั้นใช้ไม่ได้ เพราะตัวลวงจะกลายเป็นคำตอบที่ถูกไปด้วย
4. บันทึกภาพที่ผ่านเป็น PNG ตั้งชื่อตาม **รหัส** เช่น `P1-001-01.png` ไว้ในโฟลเดอร์ `photos/`
5. จดจำนวนครั้งที่สร้างจนได้ภาพที่ใช้ได้ (ช่อง "ครั้งที่สร้าง") จะได้รู้ต้นทุนจริงต่อภาพ

> **สิ่งที่เรียนรู้จากภาพ 1–6**
> - ตั้งสัดส่วน **4:3 ในเมนูตั้งค่าของ Flow** การเขียน "landscape" ใน prompt อย่างเดียวไม่พอ
> - จุดอ่อนของ Flow คือ**ตัวหนังสือบนป้าย** prompt ที่มีโอกาสเกิดป้ายจึงเติมประโยค "blank signs" ไว้แล้ว
> - ถ้าเนื้อหาถูกแต่ผิดจุดเล็กๆ ให้**แก้เฉพาะจุด**แทนการเจนใหม่ทั้งภาพ (ใช้ได้ผลกับภาพ 5)
> - สิ่งที่เป็น**คำตอบ**ต้องเขียนใน prompt ให้เห็นชัดที่สุด เช่น ภาพ 6 ต้องเขียนว่า "chair back touches the edge of the desk"
> - AI ชอบ**เติมคนเข้ามาเป็นฉากหลัง** (ภาพ 7 มีลูกค้านั่งอยู่ด้านหลัง ซึ่งทำให้ตัวลวง "sitting" ถูกไปด้วย) ภาพที่มีคน ให้ระบุว่าฉากหลังว่าง และมีเฉพาะคนที่ต้องการเท่านั้น

> **ทำไม prompt ไม่เขียนว่า "no truck"?**
> ถ้าใส่ชื่อสิ่งที่ห้ามมีลงไปใน prompt เช่น "no truck" AI มักจะใส่สิ่งนั้นเข้ามาในภาพแทน prompt จึงบรรยายแค่สิ่งที่ต้องการให้มี ส่วนสิ่งที่ห้ามมีให้ใช้ตรวจภาพด้วยตาหลังสร้างเสร็จ

## ตารางตรวจภาพ

| # | รหัส | ภาพ | ต้องเห็น | ห้ามมี | ประโยคคำตอบ | ครั้งที่สร้าง | ผล |
|---|---|---|---|---|---|---|---|
| 1 | P1-001-01 | คลังสินค้า: ผู้หญิงสแกนบาร์โค้ด | เครื่องสแกนชี้ที่ฉลากบนกล่อง, กล่องวางบนชั้น | รถบรรทุกหรือท่าขนของขึ้นรถ, เธอยกกล่อง, ใครกำลังประกอบชั้นวาง | She's scanning a label on a package. | | |
| 2 | P1-001-02 | ห้องประชุม: ชายชี้ที่จอ | คนหนึ่งชี้ที่กราฟบนจอ (จอเปิดอยู่), อีกคนพิมพ์โน้ตบุ๊ก | การจับมือ, มือแตะปุ่มปิดจอ, ใครกำลังขยับเก้าอี้ | One of the men is pointing at a display. | | |
| 3 | P1-001-03 | ล็อบบี้โรงแรมไม่มีคน | อาร์มแชร์ล้อมโต๊ะกลม, แจกันดอกไม้ | คนทุกคน (พนักงานหรือแขก), บัวรดน้ำ, เก้าอี้ซ้อนกันชิดผนัง | Some chairs have been placed around a table. | | |
| 4 | P1-001-04 | ครัว: พ่อครัวหั่นแครอท | ผ้ากันเปื้อนผูกเรียบร้อย, มีดกับแครอทบนเขียง, หม้อบนเตา | มือจับหม้อหรือทัพพี, กำลังล้างจาน, กำลังผูกหรือใส่ผ้ากันเปื้อน | He's cutting some food. | | |
| 5 | P1-001-05 | ชานชาลารถไฟ | คนยืนรอหลังเส้นเหลือง, รถไฟอยู่ไกล ประตูยังปิด | คนกำลังขึ้นรถไฟ, ประตูรถไฟเปิด, ช่างซ่อมรถไฟ, ใครอยู่บนราง | Some people are waiting on a platform. | | |
| 6 | P1-001-06 | ออฟฟิศว่างตอนค่ำ | เก้าอี้ดันเข้าใต้โต๊ะทุกตัว, จอดับ, มู่ลี่ปิดครึ่ง | เอกสารบนโต๊ะ, คน, กล่องอุปกรณ์หรือจอที่กำลังติดตั้ง | Chairs have been pushed under the desks. | | |
| 7 | P1-002-01 | คาเฟ่: ส่งแก้วกาแฟ | แก้วอยู่ระหว่างมือบาริสต้ากับลูกค้า | บัตรเครดิต, เงิน, กระเป๋าสตางค์, คนนั่ง, เก้าอี้ซ้อนกัน | A woman is handing a cup to a customer. | | |
| 8 | P1-002-02 | ห้องประชุมว่าง | โน้ตบุ๊กปิดอยู่, ขวดน้ำบนโต๊ะ, ไวท์บอร์ดว่าง | โน้ตบุ๊กที่เปิดอยู่, ตัวหนังสือบนไวท์บอร์ด, คน, ภาพจากโปรเจกเตอร์ | Water bottles have been placed on a table. | | |
| 9 | P1-002-03 | ช่างยืนบนบันได | ยืนอยู่บนขั้นบันได, มือเอื้อมไปที่โคมไฟ | สีหรือแปรงทาสี, ไม้กวาด, ช่างถือบันได | He's standing on a ladder. | | |
| 10 | P1-002-04 | ที่จอดจักรยาน | จักรยานเรียงกันในราวจอด | คน, เครื่องมือซ่อม, จักรยานพิงต้นไม้ | Some bicycles are lined up in a rack. | | |

## Prompts

### 1 · P1-001-01
```
Photorealistic stock photograph, eye-level, landscape. A woman in her thirties wearing a yellow high-visibility vest stands in a warehouse aisle. She holds a handheld barcode scanner and points it at a white label on a cardboard box that sits on a waist-high metal shelf. Tall metal shelving filled with neatly stacked cardboard boxes stretches behind her. Bright, even warehouse lighting, natural colors, realistic hands, plain unbranded packaging.
```

### 2 · P1-001-02
```
Photorealistic stock photograph, eye-level, landscape. Two men in business casual clothes in a small modern meeting room. One man stands beside a large wall-mounted screen showing a simple colorful bar chart and points at one of the bars with his index finger. The other man sits at the meeting table typing on an open laptop. The remaining chairs are tucked neatly around the table. Soft daylight from a window, realistic hands.
```

### 3 · P1-001-03
```
Photorealistic stock photograph, eye-level, landscape. An empty, elegant hotel lobby. Four upholstered armchairs are arranged in a circle around a low round wooden coffee table, with a glass vase of fresh flowers in the center of the table. An empty reception counter stands in the background. Warm afternoon light, calm and tidy, unoccupied space.
```

### 4 · P1-001-04
```
Photorealistic stock photograph, eye-level, landscape. A male chef in a white chef's jacket and tall white hat, with a white apron already tied around his waist, slices carrots with a chef's knife on a wooden cutting board in a professional stainless-steel restaurant kitchen. Both of his hands are on the knife and the carrots. Several steel pots sit on the stove behind him. Bright kitchen lighting, realistic hands.
```

### 5 · P1-001-05
```
Photorealistic stock photograph, eye-level, landscape. Several commuters in coats stand on a train platform behind the yellow safety line, waiting. A train is visible far down the track, approaching the station. In the foreground, one woman looks down at her phone. All station signs and display boards are blank, with no lettering. Overcast daylight, documentary style.
```

### 6 · P1-001-06
```
Photorealistic stock photograph, eye-level, landscape. An empty open-plan office in the early evening, seen from the end of a row of desks. Every office chair is pushed all the way in under its desk, so each chair back touches the edge of the desk. Every desk surface is completely bare apart from keyboards, all computer monitors are switched off with black screens, and the window blinds are half closed. Several ceiling lights are still on, so the room is softly but clearly lit. Quiet and orderly, unoccupied space.
```
v2: รอบแรกเก้าอี้ด้านหน้ายื่นออกมา และภาพมืดเกินไป ถ้าเก้าอี้ยังยื่นอยู่ ให้แก้เฉพาะจุดด้วยคำสั่ง *"Push the front chairs all the way in under the desk."*

### 7 · P1-002-01
```
Photorealistic stock photograph, eye-level, landscape. Inside a bright, modern café, a female barista in an apron stands behind the counter and hands a paper coffee cup across the counter to a female customer, who reaches out with one hand to take it. Both women are standing. An espresso machine is behind the barista. The menu boards on the wall are plain dark panels with no lettering, and the cup is plain white. The seating area behind them is quiet and empty, with only the two women in the café. Natural window light, realistic hands.
```

### 8 · P1-002-02
```
Photorealistic stock photograph, eye-level, landscape. An empty meeting room. Three closed silver laptops and several clear plastic water bottles are spaced along a long wooden table. A ceiling-mounted projector is switched off, and a clean, completely blank white whiteboard hangs on the wall. Photographed from inside the room, with nothing between the camera and the scene. Even daylight, tidy and unoccupied room.
```

### 9 · P1-002-03
```
Photorealistic stock photograph, eye-level, landscape. In a bright office corridor, a maintenance worker in a blue work uniform stands on the third step of an aluminum stepladder and reaches up with both hands to replace a light bulb in a round ceiling light fixture. The polished floor around the ladder is clear. Realistic hands and ladder proportions.
```

### 10 · P1-002-04
```
Photorealistic stock photograph, eye-level, landscape. Outside a modern glass office building on a sunny day, about eight bicycles are parked side by side in a neat row in a metal bike rack on a wide paved sidewalk. Open sidewalk around the rack, and the building facade has no signs or lettering. Clear blue sky, unoccupied street scene.
```

## ตรวจทุกภาพเพิ่มอีก 4 ข้อ
- ☐ มือและนิ้วปกติ (5 นิ้ว ไม่บิดเบี้ยว) และสัดส่วนคนกับสิ่งของสมจริง
- ☐ ไม่มีตัวหนังสือที่อ่านได้ ไม่มีโลโก้หรือแบรนด์จริง (ตัวหนังสือที่ AI สร้างมักเพี้ยน และอาจไปซ้ำกับแบรนด์จริง)
- ☐ หน้าตาคนไม่คล้ายคนดัง
- ☐ ภาพชัดพอดูบนมือถือ สิ่งที่คำตอบพูดถึงต้องเห็นได้ชัดโดยไม่ต้องซูม

ถ้าภาพไหนได้ไม่ดีหลายรอบ ส่งภาพที่ใกล้เคียงที่สุดมาให้ผมดู ผมจะปรับ prompt ให้ หรือปรับประโยคตัวเลือกให้เข้ากับภาพแทน
