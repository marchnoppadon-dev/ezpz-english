import json
for p in ["part1/P1-001", "part2/P2-001", "part3/P3-001", "part4/P4-001", "part5/P5-001", "part6/P6-001", "part7/P7-001"]:
    s = json.load(open(rf"D:\ClaudeCode\ezpz-english\items\{p}.json", encoding="utf-8"))
    top = {k: v for k, v in s.items() if k not in ("items", "conversations", "talks", "texts", "sets")}
    print("=====", p, json.dumps(top, ensure_ascii=False)[:700])
    g = s.get("conversations") or s.get("talks") or s.get("texts") or s.get("sets")
    if g:
        g0 = dict(g[0]); its = g0.pop("items")
        print(json.dumps(g0, ensure_ascii=False)[:1600]); print(json.dumps(its[0], ensure_ascii=False)[:900])
        print("groups", len(g), "qs", sum(len(x["items"]) for x in g), [len(x["items"]) for x in g])
    else:
        print(json.dumps(s["items"][0], ensure_ascii=False)[:1000]); print("items", len(s["items"]))
