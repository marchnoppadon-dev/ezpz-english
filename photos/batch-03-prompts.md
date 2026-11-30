# ภาพ Part 1 · Batch 03 (16 ภาพ) สำหรับบทเรียน L04 "ภาพสิ่งของและสถานที่"

Claude สร้างผ่าน Google Flow ใน Chrome (Nano Banana 2.1, 4:3, x4) แล้วตรวจกับประโยคคำตอบและตัวลวงของแต่ละข้อ
จุดเสี่ยงของชุดนี้: AI ชอบเติมคน ภาพทุกภาพต้องว่างเปล่า และต้องไม่มีใครแตะสิ่งที่ตัวลวง being พูดถึง

| # | รหัส | ประโยคคำตอบ | ครั้งที่สร้าง | ผล |
|---|---|---|---|---|
| 1 | FND-L04-P01 | A lamp has been placed on a desk. | 1 | ผ่าน |
| 2 | FND-L04-P02 | The tables have been set for a meal. | 1 | ผ่าน |
| 3 | FND-L04-P03 | Boxes have been stacked on pallets. | 1 | ผ่าน |
| 4 | FND-L04-P04 | Some boxes have been left on the floor. | 1 | ผ่าน |
| 5 | FND-L04-P05 | A suitcase has been placed on a rack. | 1 | ผ่าน |
| 6 | FND-L04-P06 | Helmets are hanging on hooks. | 1 | ผ่าน |
| 7 | FND-L04-P07 | Books have been stacked on a table. | 1 | ผ่าน |
| 8 | FND-L04-P08 | Cables have been tied together. | 1 | ผ่าน |
| 9 | FND-L04-P09 | Clothing items have been arranged in piles. | 1 | ผ่าน |
| 10 | FND-L04-P10 | A waiting area is unoccupied. | 1 | ผ่าน |
| 11 | FND-L04-M01 | A projector has been set on a table. | 1 | ผ่าน |
| 12 | FND-L04-M02 | Binders are lined up on a shelf. | 1 | ผ่าน |
| 13 | FND-L04-M03 | A ladder is leaning against some shelves. | 2 | ผ่าน |
| 14 | FND-L04-M04 | Magazines have been left on a table. | 1 | ผ่าน |
| 15 | FND-L04-M05 | An aircraft is parked near the terminal. | 1 | ผ่าน |
| 16 | FND-L04-M06 | Painting supplies have been left on the floor. | 2 | ผ่าน |

> ผลรอบนี้: ผ่านครบ 16 ภาพ ใช้ 18 รอบ ภาพ 13 และ 16 ต้องเจนใหม่ เพราะ prompt ไปต่อท้าย prompt ก่อนหน้าในช่องพิมพ์ (ต้องล้างช่องก่อนพิมพ์ทุกครั้ง)
> ข้อ M04 เปลี่ยนตัวลวง D เป็น "The chairs are arranged in a circle." เพราะภาพมีช่องกระจกที่เคาน์เตอร์ ทำให้ "face a window" อาจถูกได้

## Prompts

### 1 · FND-L04-P01
```
Photorealistic stock photograph, eye-level, 4:3 landscape. An empty office desk against a plain wall. A closed laptop sits in the center, a desk lamp stands on the left corner, and a small potted plant sits on the right corner. A rolling chair is pushed under the desk. The space is completely empty and unoccupied. Natural light, realistic detail, plain unbranded objects, any signs or labels are blank.
```

### 2 · FND-L04-P02
```
Photorealistic stock photograph, eye-level, 4:3 landscape. Several round tables in an empty restaurant are set with white tablecloths, folded napkins, plates and wine glasses. All chairs are tucked in around the tables. The space is completely empty and unoccupied. Natural light, realistic detail, plain unbranded objects, any signs or labels are blank.
```

### 3 · FND-L04-P03
```
Photorealistic stock photograph, eye-level, 4:3 landscape. In a warehouse aisle, sealed cardboard boxes are stacked on wooden pallets along both sides. A forklift is parked at the end of the aisle with an empty driver's seat. Tall metal shelves are filled with more boxes. Natural light, realistic detail, plain unbranded objects, any signs or labels are blank.
```

### 4 · FND-L04-P04
```
Photorealistic stock photograph, eye-level, 4:3 landscape. A bright, empty apartment living room. Several sealed cardboard moving boxes sit on the wooden floor. The curtains are fully open, and a sofa stands against the wall. The space is completely empty and unoccupied. Natural light, realistic detail, plain unbranded objects, any signs or labels are blank.
```

### 5 · FND-L04-P05
```
Photorealistic stock photograph, eye-level, 4:3 landscape. A tidy hotel room. A closed suitcase rests on a folding luggage rack at the foot of a neatly made bed. A folded white towel lies on the bed beside two pillows. The space is completely empty and unoccupied. Natural light, realistic detail, plain unbranded objects, any signs or labels are blank.
```

### 6 · FND-L04-P06
```
Photorealistic stock photograph, eye-level, 4:3 landscape. A quiet factory floor after work hours. A row of white safety helmets hangs on wall hooks beside large machines that are switched off. A yellow safety line is painted on the clean concrete floor. The space is completely empty and unoccupied. Natural light, realistic detail, plain unbranded objects, any signs or labels are blank.
```

### 7 · FND-L04-P07
```
Photorealistic stock photograph, eye-level, 4:3 landscape. The reading area of a small community library. Books are lined up on tall wooden shelves, and a few books are stacked neatly on a low table between two empty armchairs. The space is completely empty and unoccupied. Natural light, realistic detail, plain unbranded objects, any signs or labels are blank.
```

### 8 · FND-L04-P08
```
Photorealistic stock photograph, eye-level, 4:3 landscape. A clean server room with rows of tall server racks. Bundles of network cables are neatly tied together with cable ties and run along the top of the racks. Small status lights glow on the servers. The space is completely empty and unoccupied. Natural light, realistic detail, plain unbranded objects, any signs or labels are blank.
```

### 9 · FND-L04-P09
```
Photorealistic stock photograph, eye-level, 4:3 landscape. A clothing store display. Folded sweaters are arranged in neat piles by color on a long wooden table, each with a blank price tag. A tall mirror leans against the wall behind the table. The space is completely empty and unoccupied. Natural light, realistic detail, plain unbranded objects, any signs or labels are blank.
```

### 10 · FND-L04-P10
```
Photorealistic stock photograph, eye-level, 4:3 landscape. A customer service lobby after closing time. Rows of empty waiting chairs face a long counter. Retractable belt barriers form an empty queue lane in front of the counter. The lights are on. The space is completely empty and unoccupied. Natural light, realistic detail, plain unbranded objects, any signs or labels are blank.
```

### 11 · FND-L04-M01
```
Photorealistic stock photograph, eye-level, 4:3 landscape. An empty meeting room with a long table. A projector sits in the middle of the table, and chairs are placed around it. A blank whiteboard hangs on the wall. The space is completely empty and unoccupied. Natural light, realistic detail, plain unbranded objects, any signs or labels are blank.
```

### 12 · FND-L04-M02
```
Photorealistic stock photograph, eye-level, 4:3 landscape. An accountant's desk with neatly stacked folders, a calculator and a pen holder. The desk chair is empty. Binders are lined up in a row on a shelf behind the desk. The space is completely empty and unoccupied. Natural light, realistic detail, plain unbranded objects, any signs or labels are blank.
```

### 13 · FND-L04-M03
```
Photorealistic stock photograph, eye-level, 4:3 landscape. A stockroom with metal shelves holding plastic bins of supplies with blank labels. A folded step ladder leans against the side of one shelf. The space is completely empty and unoccupied. Natural light, realistic detail, plain unbranded objects, any signs or labels are blank.
```

### 14 · FND-L04-M04
```
Photorealistic stock photograph, eye-level, 4:3 landscape. An empty clinic waiting room. Chairs line the wall facing a reception desk, and a few magazines lie on a low table in the middle. A water dispenser stands in the corner. The space is completely empty and unoccupied. Natural light, realistic detail, plain unbranded objects, any signs or labels are blank.
```

### 15 · FND-L04-M05
```
Photorealistic stock photograph, eye-level, 4:3 landscape. An empty airport gate waiting area with rows of seats. Through a large glass window, an airplane is parked at the gate next to the terminal. The space is completely empty and unoccupied. Natural light, realistic detail, plain unbranded objects, any signs or labels are blank.
```

### 16 · FND-L04-M06
```
Photorealistic stock photograph, eye-level, 4:3 landscape. A freshly painted empty room. Paint cans, a roller and a tray sit on a plastic drop cloth on the floor. A folded ladder leans against the wall. The space is completely empty and unoccupied. Natural light, realistic detail, plain unbranded objects, any signs or labels are blank.
```
