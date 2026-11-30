"""Build the phase-1 website for the user's own domain: free tests only, no course data.

Usage: python -X utf8 tools/build_site.py   (run after export_lesson_player.py)

docs/
  index.html             homepage (mockup/home.html), test links point to test/ instead of claude.ai
  placement-items.json   + audio/   the built-in 15-item placement test
  test/index.html        the lesson player in TEST_ONLY mode (routes: #short #mock200 #kp #tgat #alevel #krutest #abroadtest;
                         anything else shows the test list)
  test/*.json            only the 7 free-test files; mock.json ships without explanations (they belong to the course)
  test/audio/, photos/   only the files those tests use
Pages are wrapped in a full HTML document (the claude.ai artifact skeleton adds this when publishing there).
Commit and push docs/ (GitHub Pages serves main:/docs). Any static host can serve the folder as-is.
"""
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from export_lesson_player import strip_explanations  # noqa: E402

PLAYER, MOCKUP, SITE = ROOT / "player", ROOT / "mockup", ROOT / "docs"  # GitHub Pages serves main:/docs
MAIN = "https://claude.ai/artifact/XxT76552xF42R5NRUwJTHX"
ABROAD = "https://claude.ai/artifact/8xWY5PSyAdnRrey2e3QnTt"
HOME = "https://claude.ai/artifact/CcJkBpkrXueDrTZxhXxVNb"
SITE_URL = "https://ezpzenglish.xyz/"  # custom domain (Namecheap DNS -> GitHub Pages)
# Contact for PDPA requests on privacy.html. Owner to set a real channel (LINE OA / email) before wide launch;
# while empty, requests go through the comment box of the trial Google Form.
PRIVACY_CONTACT = ""
FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSebVSOb8dE3ahSPj7ffkpCIl2IEiVMejlE0Z2oaQruIVCdehQ/viewform"
TESTS = ["short.json", "mock.json", "kp.json", "tgat.json", "alevel.json", "kru.json", "abroad-test.json"]

HEAD = """<!doctype html>
<html lang="th">
<head>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>
"""


def page(fragment, extra_head=""):
    """Artifact fragments start with <meta charset> + <title> + <style>; wrap them as a full document."""
    assert not fragment.lstrip().lower().startswith("<!doctype"), "already a full document"
    return HEAD + extra_head + fragment.rstrip() + "\n</html>\n"


def sub(text, old, new, count=None):
    n = text.count(old)
    assert n and (count is None or n == count), (old, n)
    return text.replace(old, new)


def main():
    # Clear the old build (docs/ is the GitHub Pages folder of this same repo, marchnoppadon-dev/ezpz-english)
    SITE.mkdir(exist_ok=True)
    for p in SITE.iterdir():
        if p.name != ".git":
            shutil.rmtree(p) if p.is_dir() else p.unlink()
    (SITE / "test").mkdir(parents=True)
    (SITE / ".nojekyll").write_text("", encoding="utf-8")  # serve files as-is (no Jekyll processing)
    (SITE / "CNAME").write_text("ezpzenglish.xyz\n", encoding="utf-8")  # GitHub Pages custom domain
    # Google Search Console ownership file (URL-prefix property https://ezpzenglish.xyz/) - keep it, or ownership is lost
    (SITE / "googlea17995944ffddcd5.html").write_text("google-site-verification: googlea17995944ffddcd5.html", encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"  <url><loc>{SITE_URL}</loc><changefreq>weekly</changefreq><priority>1.0</priority></url>\n"
        f"  <url><loc>{SITE_URL}test/</loc><changefreq>weekly</changefreq><priority>0.8</priority></url>\n"
        f"  <url><loc>{SITE_URL}privacy.html</loc><changefreq>yearly</changefreq><priority>0.3</priority></url>\n"
        "</urlset>\n", encoding="utf-8")

    # ---- homepage
    home = (MOCKUP / "home.html").read_text(encoding="utf-8")
    home = sub(home, f'const MAIN = "{MAIN}", ABROAD = "{ABROAD}";', 'const MAIN = "test/", ABROAD = "test/";', 1)
    home = sub(home, 'MAIN + "#l24"', 'MAIN + "#mock200"', 1)
    assert "claude.ai/artifact" not in home, "homepage still links to claude.ai"
    home = sub(home, '<meta property="og:image" content="assets/icon-512.png">', f'<meta property="og:image" content="{SITE_URL}assets/icon-512.png">', 1)
    shutil.copytree(MOCKUP / "assets", SITE / "assets")  # balloon logo + E icons
    (SITE / "index.html").write_text(page(home), encoding="utf-8")
    # ---- privacy / PDPA page (light theme, linked from the homepage footer + FAQ and the test page footer)
    privacy = (MOCKUP / "privacy.html").read_text(encoding="utf-8")
    contact = PRIVACY_CONTACT or (f'พิมพ์คำขอในช่อง "ความคิดเห็น" ของ<a href="{FORM_URL}" target="_blank" rel="noopener">แบบฟอร์มทดลอง</a> '
                                  "พร้อมชื่อเล่นและช่องทางติดต่อที่เคยส่ง")
    if not PRIVACY_CONTACT:
        print("note: PRIVACY_CONTACT is empty; privacy.html sends PDPA requests to the trial Google Form")
    (SITE / "privacy.html").write_text(page(sub(privacy, "__PRIVACY_CONTACT__", contact, 1)), encoding="utf-8")
    shutil.copy2(MOCKUP / "placement-items.json", SITE / "placement-items.json")
    items = json.loads((MOCKUP / "placement-items.json").read_text(encoding="utf-8"))
    for it in items:
        for key in ("audio", "photo"):
            if it.get(key):
                src = MOCKUP / it[key]
                if not src.exists():  # Part 1 photos live in the project's photos/ (the homepage artifact maps them)
                    src = ROOT / it[key]
                (SITE / it[key]).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, SITE / it[key])

    # ---- test player (TEST_ONLY)
    html = (PLAYER / "index.html").read_text(encoding="utf-8")
    html = sub(html, "<title>EZPZ TOEIC Foundation</title>", "<title>EZPZ แบบทดสอบฟรี</title>", 1)
    html = sub(html, '<a class="logo" href="#map" aria-label="EZPZ คอร์ส TOEIC Foundation">', '<a class="logo" href="../" aria-label="EZPZ หน้าแรก">', 1)
    html = sub(html, "<small>TOEIC Foundation</small>", "<small>แบบทดสอบฟรี</small>", 1)
    html = sub(html, "<span>E</span><span>Z</span><span>P</span><span>Z</span><small>",
               '<img src="../assets/logo-light.png" alt="EZPZ English" width="83" height="44"><small>', 1)
    html = sub(html, "<title>EZPZ แบบทดสอบฟรี</title>", "<title>EZPZ แบบทดสอบฟรี</title>\n"
               '<link rel="icon" type="image/png" sizes="32x32" href="../assets/icon-32.png">\n'
               '<link rel="icon" type="image/png" sizes="192x192" href="../assets/icon-192.png">\n'
               '<link rel="apple-touch-icon" href="../assets/icon-180.png">\n'
               '<meta name="description" content="แบบทดสอบภาษาอังกฤษฟรี: TOEIC แบบสั้นและ Full Mock 200 ข้อ, แนวสอบ ก.พ., TGAT1, A-Level, ครูผู้ช่วย และอ่านวิชาการแนว IELTS ได้คะแนนโดยประมาณทันที">\n'
               "<style>.top .logo{align-items:center;gap:10px}.top .logo img{display:block;height:44px;width:auto}</style>", 1)
    html = sub(html, f'<a class="btn small ghost" href="{HOME}#test" target="_blank" rel="noopener">', '<a class="btn small ghost" href="../#test">', 1)
    html = sub(html, "ความคืบหน้าเก็บไว้ในเบราว์เซอร์นี้เท่านั้น\n",
               'ความคืบหน้าเก็บไว้ในเบราว์เซอร์นี้เท่านั้น · <a href="../privacy.html">นโยบายความเป็นส่วนตัว</a>\n', 1)
    html = sub(html, "<script>\n(() => {","<script>window.EZPZ_TEST_ONLY = true;</script>\n<script>\n(() => {", 1)
    (SITE / "test" / "index.html").write_text(page(html), encoding="utf-8")

    used = set()
    for name in TESTS:
        data = json.loads((PLAYER / name).read_text(encoding="utf-8"))
        if name == "mock.json":
            strip_explanations(data)  # the course's Full Mock keeps explanations; the free one does not
        text = json.dumps(data, ensure_ascii=False)
        (SITE / "test" / name).write_text(text, encoding="utf-8")
        used |= set(re.findall(r'(?:audio|photos)/[^"\s]+\.(?:mp3|jpg|jpeg|png|webp)', text))
    for rel in sorted(used):
        dst = SITE / "test" / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(PLAYER / rel, dst)

    # course bundles must not ship
    leaked = [p.name for p in (SITE / "test").glob("*.json") if p.name not in TESTS]
    assert not leaked, leaked
    size = sum(f.stat().st_size for f in SITE.rglob("*") if f.is_file())
    n = sum(1 for f in SITE.rglob("*") if f.is_file())
    print(f"docs/: {n} files, {size / 1e6:.1f} MB · test assets {len(used)} · placement audio {sum(1 for i in items if i.get('audio'))}")


if __name__ == "__main__":
    main()
