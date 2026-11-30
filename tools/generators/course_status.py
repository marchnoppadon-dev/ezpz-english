import json
b = json.load(open("player/course.json", encoding="utf8"))
print(list(b.keys()))
c = b["content"]
syl = {l["id"]: l for l in b["lessons"]}
for lid, l in syl.items():
    v = c.get(lid)
    if not v:
        print(lid, "NOT BUILT", l["title_th"]); continue
    steps = {}
    for k, x in v.items():
        s = json.dumps(x)
        steps[k] = s.count('"key"') if '"key"' in s else ("yes" if x else "-")
    print(lid, "W%s" % l["week"], l["skill"], "FREE" if l.get("free_preview") else "", l["title_th"][:45], steps)
