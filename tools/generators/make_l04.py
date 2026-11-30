"""Write L04 practice/minitest sets (Part 1, objects and scenes) from a compact table."""
import json
from pathlib import Path

OUT = Path(r"D:\ClaudeCode\ezpz-english\course\toeic-foundation\lessons\L04")
OUT.mkdir(parents=True, exist_ok=True)

# (id, type, level, domain, accent, brief, statements A-D, key, distractor types, rationale, notes)
P = [
 ("P01", "object_position", 3, "office_facilities", "US",
  "An empty office desk against a plain wall. A closed laptop sits in the center, a desk lamp stands on the left corner, and a small potted plant sits on the right corner. A rolling chair is pushed under the desk. Nobody is in the room.",
  ["A lamp has been placed on a desk.", "Someone is working on a laptop.", "A plant is being watered.", "The chair is next to a window."], "A",
  {"B": "not_in_stimulus", "C": "meaning", "D": "meaning"},
  "มีโคมไฟวางอยู่บนโต๊ะ (has been placed = ถูกวางไว้แล้ว ภาพนิ่ง)",
  {"B": "ไม่มีคนในภาพ", "C": "กับดัก being: ไม่มีใครรดน้ำต้นไม้", "D": "ไม่มีหน้าต่างในภาพ เก้าอี้อยู่ใต้โต๊ะ"}),
 ("P02", "object_state", 3, "dining_catering", "UK",
  "Several round tables in an empty restaurant are set with white tablecloths, folded napkins, plates and wine glasses. All chairs are tucked in around the tables. Nobody is present.",
  ["Diners are ordering some food.", "The tables have been set for a meal.", "Napkins are being folded.", "Chairs are stacked in a corner."], "B",
  {"A": "not_in_stimulus", "C": "meaning", "D": "meaning"},
  "โต๊ะถูกจัดเตรียมไว้แล้ว (have been set)",
  {"A": "ไม่มีคนในร้าน", "C": "กับดัก being: ผ้าเช็ดปากพับไว้แล้ว ไม่มีใครกำลังพับ", "D": "เก้าอี้อยู่รอบโต๊ะ ไม่ได้ซ้อนกันที่มุม"}),
 ("P03", "object_position", 4, "shipping_logistics", "AU",
  "In a warehouse aisle, sealed cardboard boxes are stacked on wooden pallets along both sides. A forklift is parked at the end of the aisle with nobody in the driver's seat. Tall metal shelves are filled with more boxes.",
  ["A worker is lifting a box.", "A forklift is being driven.", "Boxes have been stacked on pallets.", "The shelves are empty."], "C",
  {"A": "not_in_stimulus", "B": "meaning", "D": "contradiction"},
  "กล่องถูกวางซ้อนบนพาเลทไว้แล้ว (have been stacked)",
  {"A": "ไม่มีคนในภาพ", "B": "กับดัก being: รถยกจอดอยู่ ไม่มีคนขับ", "D": "ชั้นวางมีกล่องเต็ม"}),
 ("P04", "object_state", 4, "housing_property", "CA",
  "A bright, empty apartment living room. Several sealed cardboard moving boxes sit on the wooden floor. The curtains are fully open, and a sofa stands against the wall. Nobody is in the room.",
  ["Some boxes are being unpacked.", "People are moving furniture.", "The curtains are being closed.", "Some boxes have been left on the floor."], "D",
  {"A": "meaning", "B": "not_in_stimulus", "C": "meaning"},
  "กล่องถูกวางทิ้งไว้บนพื้น (have been left)",
  {"A": "กับดัก being: กล่องยังปิดอยู่ ไม่มีใครแกะ", "B": "ไม่มีคนในภาพ", "C": "กับดัก being: ม่านเปิดอยู่และไม่มีใครปิด"}),
 ("P05", "object_position", 5, "travel_hotels", "US",
  "A tidy hotel room. A closed suitcase rests on a folding luggage rack at the foot of a neatly made bed. A folded white towel lies on the bed beside two pillows. Nobody is in the room.",
  ["A suitcase has been placed on a rack.", "A bed is being made.", "A guest is unpacking a bag.", "Towels are hanging in a bathroom."], "A",
  {"B": "meaning", "C": "not_in_stimulus", "D": "not_in_stimulus"},
  "กระเป๋าถูกวางบนที่วางกระเป๋า (rack)",
  {"B": "กับดัก being: เตียงปูไว้แล้ว ไม่มีใครกำลังปู", "C": "ไม่มีแขกในห้อง", "D": "ผ้าขนหนูพับอยู่บนเตียง ไม่มีห้องน้ำในภาพ"}),
 ("P06", "object_state", 5, "manufacturing", "UK",
  "A quiet factory floor after work hours. A row of white safety helmets hangs on wall hooks beside large machines that are switched off. A yellow safety line is painted on the clean concrete floor. Nobody is present.",
  ["Workers are putting on helmets.", "The machines are being repaired.", "Helmets are hanging on hooks.", "Some helmets are lying on a bench."], "C",
  {"A": "not_in_stimulus", "B": "meaning", "D": "meaning"},
  "หมวกนิรภัยแขวนอยู่บนตะขอ",
  {"A": "ไม่มีคนงานในภาพ", "B": "กับดัก being: เครื่องปิดอยู่ ไม่มีใครซ่อม", "D": "หมวกแขวนอยู่ ไม่ได้วางบนม้านั่ง"}),
 ("P07", "object_position", 6, "entertainment_community", "AU",
  "The reading area of a small community library. Books are lined up on tall wooden shelves, and a few books are stacked neatly on a low table between two empty armchairs. Nobody is present.",
  ["Some readers are sitting in armchairs.", "Books have been stacked on a table.", "Shelves are being installed.", "A librarian is returning some books."], "B",
  {"A": "not_in_stimulus", "C": "meaning", "D": "not_in_stimulus"},
  "หนังสือถูกวางซ้อนบนโต๊ะ (have been stacked)",
  {"A": "อาร์มแชร์ว่าง", "C": "กับดัก being: ชั้นติดตั้งเสร็จแล้ว", "D": "ไม่มีบรรณารักษ์ในภาพ"}),
 ("P08", "object_state", 6, "technology_it", "CA",
  "A clean server room with rows of tall server racks. Bundles of network cables are neatly tied together with cable ties and run along the top of the racks. Small status lights glow on the servers. Nobody is present.",
  ["Cables are being plugged in.", "A technician is checking a monitor.", "The racks are empty.", "Cables have been tied together."], "D",
  {"A": "meaning", "B": "not_in_stimulus", "C": "contradiction"},
  "สายเคเบิลถูกมัดรวมกันไว้แล้ว (have been tied together)",
  {"A": "กับดัก being: ไม่มีใครเสียบสาย", "B": "ไม่มีช่างในภาพ", "C": "ตู้มีเซิร์ฟเวอร์เต็ม"}),
 ("P09", "object_position", 7, "marketing_sales", "US",
  "A clothing store display. Folded sweaters are arranged in neat piles by color on a long wooden table, each with a blank price tag. A tall mirror leans against the wall behind the table. Nobody is in the store.",
  ["Some sweaters are being folded.", "Customers are trying on clothes.", "Clothing items have been arranged in piles.", "A mirror is hanging from the ceiling."], "C",
  {"A": "meaning", "B": "not_in_stimulus", "D": "meaning"},
  "เสื้อผ้าถูกจัดเป็นกองๆ แล้ว (sweaters = clothing items)",
  {"A": "กับดัก being: เสื้อพับไว้แล้ว", "B": "ไม่มีลูกค้า", "D": "กระจกพิงผนัง ไม่ได้แขวนจากเพดาน"}),
 ("P10", "object_state", 7, "customer_service", "UK",
  "A customer service lobby after closing time. Rows of empty waiting chairs face a long counter. Retractable belt barriers form an empty queue lane in front of the counter. The lights are on. Nobody is present.",
  ["A waiting area is unoccupied.", "Customers are lined up at a counter.", "Chairs are being arranged in rows.", "The barriers have been taken down."], "A",
  {"B": "not_in_stimulus", "C": "meaning", "D": "contradiction"},
  "พื้นที่รอว่างเปล่า (unoccupied = ไม่มีคนอยู่)",
  {"B": "ช่องเข้าแถวว่าง ไม่มีลูกค้า", "C": "กับดัก being: เก้าอี้จัดไว้แล้ว", "D": "ที่กั้นยังตั้งอยู่"}),
]
M = [
 ("M01", "object_position", 3, "office_meetings", "CA",
  "An empty meeting room with a long table. A projector sits in the middle of the table, and chairs are placed around it. A blank whiteboard hangs on the wall. Nobody is present.",
  ["A meeting is in progress.", "A projector has been set on a table.", "A whiteboard is being cleaned.", "Chairs are stacked by the door."], "B",
  {"A": "not_in_stimulus", "C": "meaning", "D": "meaning"},
  "เครื่องฉายถูกวางบนโต๊ะ",
  {"A": "ไม่มีคนประชุม", "C": "กับดัก being: ไม่มีใครเช็ดกระดาน", "D": "เก้าอี้อยู่รอบโต๊ะ"}),
 ("M02", "object_state", 4, "finance_budget", "US",
  "An accountant's desk with neatly stacked folders, a calculator and a pen holder. The desk chair is empty. Binders are lined up in a row on a shelf behind the desk. Nobody is present.",
  ["Someone is using a calculator.", "Folders are being filed.", "Papers are scattered on the floor.", "Binders are lined up on a shelf."], "D",
  {"A": "not_in_stimulus", "B": "meaning", "C": "contradiction"},
  "แฟ้มเรียงเป็นแถวบนชั้น (lined up)",
  {"A": "ไม่มีคนในภาพ", "B": "กับดัก being: ไม่มีใครเก็บแฟ้ม", "C": "พื้นเรียบร้อย ไม่มีกระดาษกระจาย"}),
 ("M03", "object_position", 5, "purchasing_orders", "AU",
  "A stockroom with metal shelves holding plastic bins of supplies with blank labels. A folded step ladder leans against the side of one shelf. Nobody is present.",
  ["A ladder is leaning against some shelves.", "A worker is climbing a ladder.", "Bins are being carried out.", "The shelves are being assembled."], "A",
  {"B": "not_in_stimulus", "C": "meaning", "D": "meaning"},
  "บันไดพิงชั้นวางอยู่ (leaning against)",
  {"B": "ไม่มีคนในภาพ", "C": "กับดัก being: ไม่มีใครขนกล่อง", "D": "กับดัก being: ชั้นประกอบเสร็จแล้ว"}),
 ("M04", "object_state", 5, "health_clinic", "UK",
  "An empty clinic waiting room. Chairs line the wall facing a reception desk, and a few magazines lie on a low table in the middle. A water dispenser stands in the corner. Nobody is present.",
  ["Patients are waiting to be seen.", "Magazines are being handed out.", "Magazines have been left on a table.", "The chairs are arranged in a circle."], "C",
  {"A": "not_in_stimulus", "B": "meaning", "D": "meaning"},
  "นิตยสารถูกวางไว้บนโต๊ะ (have been left)",
  {"A": "ไม่มีผู้ป่วยในภาพ", "B": "กับดัก being: ไม่มีใครแจก", "D": "เก้าอี้เรียงชิดผนัง ไม่ได้ล้อมเป็นวง"}),
 ("M05", "object_position", 6, "travel_hotels", "CA",
  "An empty airport gate waiting area with rows of seats. Through a large glass window, an airplane is parked at the gate next to the terminal. Nobody is present.",
  ["Passengers are boarding a plane.", "An airplane is taking off.", "Seats are being removed.", "An aircraft is parked near the terminal."], "D",
  {"A": "not_in_stimulus", "B": "meaning", "C": "meaning"},
  "เครื่องบินจอดอยู่ใกล้อาคารผู้โดยสาร (airplane = aircraft)",
  {"A": "ไม่มีผู้โดยสาร", "B": "เครื่องบินจอดนิ่ง ไม่ได้กำลังขึ้น", "C": "กับดัก being: ไม่มีใครถอดเก้าอี้"}),
 ("M06", "object_state", 7, "housing_property", "US",
  "A freshly painted empty room. Paint cans, a roller and a tray sit on a plastic drop cloth on the floor. A folded ladder leans against the wall. Nobody is present.",
  ["Painting supplies have been left on the floor.", "A wall is being painted.", "Workers are taking a break.", "The floor has been covered with carpet."], "A",
  {"B": "meaning", "C": "not_in_stimulus", "D": "meaning"},
  "อุปกรณ์ทาสีถูกวางทิ้งไว้บนพื้น",
  {"B": "กับดัก being: สีใหม่แต่ไม่มีใครกำลังทา", "C": "ไม่มีคนงาน", "D": "พื้นปูผ้าพลาสติก ไม่ใช่พรม"}),
]


def build(rows, set_id, mode):
    items = []
    for iid, qt, lvl, dom, acc, brief, st, key, dt, why, notes in rows:
        full = f"FND-L04-{iid}"
        items.append({"item_id": full, "part": 1, "skill": "listening", "question_type": qt, "difficulty_level": lvl,
                      "cefr": "A2" if lvl <= 3 else "B1" if lvl <= 5 else "B2", "domain": dom, "accent": acc,
                      "photo_brief": brief, "photo": f"photos/{full}.jpg",
                      "statements": dict(zip("ABCD", st)), "key": key, "distractor_types": dt,
                      "rationale_th": why, "distractor_notes_th": notes, "status": "draft", "pool": "course"})
    return {"set_id": set_id, "lesson": "L04", "part": 1, "version": 1, "created": "2026-11-26", "mode": mode,
            "audio": {"start_number": 1, "gap_after_item_sec": 5}, "items": items}


for name, rows, sid, mode in [
    ("practice", P, "FND-L04-P", "practice: untimed, play up to 3 times, transcript shown after answering"),
    ("minitest", M, "FND-L04-M", "timed like the real Part 1: each item plays once, 5 s to answer; 6 items; pass 5/6")]:
    (OUT / f"{name}.json").write_text(json.dumps(build(rows, sid, mode), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
