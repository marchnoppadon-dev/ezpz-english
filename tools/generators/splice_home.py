import shutil
from pathlib import Path

old = Path(r"D:\ClaudeCode\ezpz-english\mockup\home.html")
tpl = Path(__file__).with_name("home_new_template.html").read_text(encoding="utf-8")
src = old.read_text(encoding="utf-8")
start = src.index("  // ---------- Placement test: 15 adaptive items ----------")
end = src.index("  paintMeter();", start) + len("  paintMeter();")
engine = src[start:end]
engine = engine.replace('const SKILL_COLOR = { grammar: "var(--pink)", vocab: "var(--sun)", listening: "var(--sky)" };',
                        'const SKILL_COLOR = { grammar: "var(--accent)", vocab: "#e8a300", listening: "var(--sky)" };')
assert "SKILL_COLOR = { grammar: \"var(--accent)\"" in engine
shutil.copy2(old, old.with_name("home-v1-dark.html"))
old.write_text(tpl.replace("/*TEST_ENGINE*/", engine), encoding="utf-8")
print(len(engine), "chars of test engine spliced; backup at home-v1-dark.html")
