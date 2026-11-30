from pathlib import Path

p = Path(r"D:\ClaudeCode\ezpz-english\player\index.html")
s = p.read_text(encoding="utf-8")
head = Path(__file__).with_name("player_head.html").read_text(encoding="utf-8")
i = s.index('<main class="wrap" id="app"')
p.with_name("index-v1-dark.html").write_text(s, encoding="utf-8")
p.write_text(head + s[i:], encoding="utf-8")
print("ok")
