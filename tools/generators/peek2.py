import json
from collections import Counter
R = r"D:\ClaudeCode\ezpz-english\items"
for p in ["part3/P3-001", "part4/P4-001", "part6/P6-001", "part7/P7-001"]:
    s = json.load(open(rf"{R}\{p}.json", encoding="utf-8"))
    g = s.get("conversations") or s.get("talks") or s.get("texts") or s.get("sets")
    print(p, Counter(i["question_type"] for x in g for i in x["items"]))
    for x in g:
        if x.get("graphic"):
            print(" graphic:", json.dumps(x["graphic"], ensure_ascii=False))
            gi = [i for i in x["items"] if i["question_type"] == "graphic"][0]
            print(" gq:", gi["question"], gi["options"], gi["key"])
            break
s = json.load(open(rf"{R}\part7\P7-001.json", encoding="utf-8"))
d = [x for x in s["sets"] if x["passage_kind"] == "double"][0]
print(json.dumps({k: v for k, v in d.items() if k != "items"}, ensure_ascii=False)[:1500])
for i in d["items"]:
    print(i["question_type"], i["needs_passages"], i["question"])
s = json.load(open(rf"{R}\part4\P4-001.json", encoding="utf-8"))
print([t["talk_type"] for t in s["talks"]])
im = [i for t in s["talks"] for i in t["items"] if i["question_type"] == "implied_meaning"][0]
print(im["question"])
s = json.load(open(rf"{R}\part6\P6-001.json", encoding="utf-8"))
si = [i for t in s["texts"] for i in t["items"] if i["question_type"] == "sentence_insertion"][0]
print(json.dumps(si, ensure_ascii=False)[:600])
