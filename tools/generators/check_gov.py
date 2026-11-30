import json
g = json.load(open("player/gov.json", encoding="utf8"))
full = lambda q: bool(q.get("why") and q.get("trick") and len(q["notes"]) == 3)
for k, c in g["content"].items():
    if "kpmock" in c:
        for m in c["kpmock"]:
            qs = [q for s in m["sections"] for q in (s.get("items") or [x for cv in s["convs"] for x in cv["qs"]])]
            print(k, m["set_id"], m["total"], "explained", sum(map(full, qs)), "steps", list(c))
        continue
    p, m = c["practice"], c["minitest"]
    print(k, len(p["items"]), len(m["items"]), m["pass"], m["seconds"], "explained", sum(map(full, p["items"] + m["items"])))
k = json.load(open("player/kp.json", encoding="utf8"))
print("kp.json (free) why fields:", json.dumps(k).count('"why"'), "total", k["total"])
