import json
p = "mockup/placement-items.json"
pool = json.load(open(p, encoding="utf8"))
for r in pool:
    r.pop("why", None); r.pop("transcript", None)
open(p, "w", encoding="utf8").write("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in pool) + "\n]\n")
bad = ("why", "notes", "trick", "rule", "transcript", "rationale_th")
for f in ["player/kp.json", "player/short.json", "player/mock.json", p]:
    t = open(f, encoding="utf8").read()
    print(f, {k: t.count('"%s"' % k) for k in bad}, '"key"', t.count('"key"'))
print("course.json why", open("player/course.json", encoding="utf8").read().count('"why"'))
