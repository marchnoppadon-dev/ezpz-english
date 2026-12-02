"""Build the PHASE 2 website (courses + membership) for Cloudflare Pages. Not live yet: see DEPLOY-PHASE2.md.

Usage: python -X utf8 tools/build_site_phase2.py   (run after export_lesson_player.py; phase 1 = tools/build_site.py, unchanged)

site/            public, world-readable (deploy with Cloudflare Pages; functions/ serves /api/*)
  index.html, privacy.html, assets/, placement-items.json   homepage as in phase 1 (menu links to course/)
  test/          the phase-1 free-test page, identical (built by tools/build_site.py into this folder)
  course/        the lesson page in PHASE 2 mode (window.EZPZ_PHASE2): course hub, every course map,
                 FREE lessons only (free_preview in the syllabus) + the free tests; audio/photos those use
  admin/         owner / LINE OA admin page (mockup/admin.html): approve orders, grant/remove courses, make codes
  org/           phase 3 company page (mockup/org.html): employees join with a code, take the placement assessment,
                 see their level + achievements; company admins see the dashboard. Data only via /api/org/* and /api/assess/*
  _routes.json   only /api/* runs Functions; _headers = basic security headers
site-private/    MEMBER-ONLY (upload to the R2 bucket, never to Pages, never commit)
  <bundle>.json  member lessons of each course bundle ({"content": {...}}) and the full mocks (mock, bmock, abmock)
  media/         audio/photos used only by member content; their paths are rewritten to /api/content/<bundle>/...
  manifest.json  which media files each bundle may serve
  assess/        phase 3 placement-assessment bank with keys + its listening clips (tools/build_assessment_bank.py)
Bundles and prices: config/catalog.json. The page fetches member bundles from /api/content/<bundle> after login.
"""
import contextlib
import io
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build_site  # noqa: E402  (phase-1 builder: reused with another output folder)
import build_assessment_bank  # noqa: E402  (phase 3: site-private/assess/)
from export_lesson_player import strip_explanations  # noqa: E402

PLAYER = ROOT / "player"
SITE, PRIVATE = ROOT / "site", ROOT / "site-private"
COURSE = SITE / "course"
SITE_URL = build_site.SITE_URL
HOME = build_site.HOME
FREE_TESTS = ["short.json", "kp.json", "tgat.json", "alevel.json", "kru.json", "abroad-test.json"]  # open routes on the course page
MEDIA = re.compile(r'(?:audio|photos)/[^"\s]+\.(?:mp3|jpg|jpeg|png|webp)')
MEDIA_Q = re.compile(r'"((?:audio|photos)/[^"\s]+\.(?:mp3|jpg|jpeg|png|webp))"')
SAFE_MEDIA = re.compile(r"^(audio|photos)/[A-Za-z0-9._-]+\.(mp3|jpg|jpeg|png|webp)$")  # what functions/api/content accepts
sub = build_site.sub


def id_range(ids):
    return ids[0] if len(ids) == 1 else f"{ids[0]}–{ids[-1]}"


def strings(o, out):
    """Long text values (explanations, sheets, stems) used by the leak check."""
    if isinstance(o, dict):
        for v in o.values():
            strings(v, out)
    elif isinstance(o, list):
        for v in o:
            strings(v, out)
    elif isinstance(o, str) and len(o) >= 40:
        out.add(o)
    return out


def course_page(catalog, bundles_info):
    html = (PLAYER / "index.html").read_text(encoding="utf-8")
    html = sub(html, "<title>EZPZ TOEIC Foundation</title>", "<title>EZPZ คอร์สเรียน</title>\n"
               '<link rel="icon" type="image/png" sizes="32x32" href="../assets/icon-32.png">\n'
               '<link rel="icon" type="image/png" sizes="192x192" href="../assets/icon-192.png">\n'
               '<link rel="apple-touch-icon" href="../assets/icon-180.png">\n'
               '<meta name="description" content="คอร์สภาษาอังกฤษตามเป้าหมาย: TOEIC, สอบราชการ ก.พ., TGAT1/A-Level, ครูผู้ช่วย, ไปเรียนต่อ, สมัครงาน และไวยากรณ์จากศูนย์ เรียนบทแรกฟรี">\n'
               "<style>.top .logo{align-items:center;gap:10px}.top .logo img{display:block;height:44px;width:auto}</style>", 1)
    html = sub(html, '<a class="logo" href="#map" aria-label="EZPZ คอร์ส TOEIC Foundation">', '<a class="logo" href="#courses" aria-label="EZPZ คอร์สเรียน">', 1)
    html = sub(html, "<span>E</span><span>Z</span><span>P</span><span>Z</span><small>TOEIC Foundation</small>",
               '<img src="../assets/logo-light.png" alt="EZPZ English" width="83" height="44"><small>คอร์สเรียน</small>', 1)
    html = sub(html, f'<a class="btn small ghost" href="{HOME}#test" target="_blank" rel="noopener">', '<a class="btn small ghost" href="../#test">', 1)
    html = sub(html, f'el("a", {{ href: "{HOME}#test", target: "_blank", rel: "noopener" }}, "ไปวัดระดับ")', 'el("a", { href: "../#test" }, "ไปวัดระดับ")', 1)
    html = sub(html, 'const MAIN_URL = "https://claude.ai/artifact/XxT76552xF42R5NRUwJTHX", BOOST_URL = "https://claude.ai/artifact/VX2jemmTfvgYBxTba9C3hL";',
               'const MAIN_URL = "./", BOOST_URL = "#booster";', 1)
    html = sub(html, 'href: BOOST_URL, target: "_blank", rel: "noopener" }', "href: BOOST_URL }", 1)
    html = sub(html, "หน้านี้เป็นต้นแบบ ความคืบหน้าเก็บไว้ในเบราว์เซอร์นี้เท่านั้น\n",
               'ความคืบหน้าการเรียนเก็บไว้ในเบราว์เซอร์นี้ · <a href="../privacy.html">นโยบายความเป็นส่วนตัว</a>\n', 1)
    assert "claude.ai/artifact" not in html, "course page still links to claude.ai"
    cfg = {"private": sorted(f"{b}.json" for b, i in bundles_info.items() if i["whole"]),
           "courses": [{"id": c["id"], "title": c["title_th"], "hash": c["hash"], "free": bundles_info[c["bundles"][0]]["free"]} for c in catalog["courses"]]}
    html = sub(html, "<script>\n(() => {", f"<script>window.EZPZ_PHASE2 = {json.dumps(cfg, ensure_ascii=False)};</script>\n<script>\n(() => {{", 1)
    (COURSE / "index.html").write_text(build_site.page(html), encoding="utf-8")


def main():
    catalog = json.loads((ROOT / "config" / "catalog.json").read_text(encoding="utf-8"))
    assert all(c["price"] is None or isinstance(c["price"], (int, float)) for c in catalog["courses"]), "price must be a number or null"

    # 1) homepage + free-test page exactly as phase 1, into site/ (build_site keeps its own course-data assert)
    build_site.SITE = SITE
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        build_site.main()
    print(out.getvalue().replace("docs/:", "site/ (phase-1 part):"), end="")
    for name in ("CNAME", ".nojekyll"):  # GitHub Pages only
        (SITE / name).unlink(missing_ok=True)
    home = (SITE / "index.html").read_text(encoding="utf-8")
    home = sub(home, '<a href="#courses">คอร์สที่จะเปิด</a>', '<a href="course/">คอร์สเรียน</a>', 2)
    (SITE / "index.html").write_text(home, encoding="utf-8")
    (SITE / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"  <url><loc>{SITE_URL}</loc><changefreq>weekly</changefreq><priority>1.0</priority></url>\n"
        f"  <url><loc>{SITE_URL}course/</loc><changefreq>weekly</changefreq><priority>0.9</priority></url>\n"
        f"  <url><loc>{SITE_URL}test/</loc><changefreq>weekly</changefreq><priority>0.8</priority></url>\n"
        f"  <url><loc>{SITE_URL}privacy.html</loc><changefreq>yearly</changefreq><priority>0.3</priority></url>\n"
        "</urlset>\n", encoding="utf-8")
    (SITE / "_routes.json").write_text(json.dumps({"version": 1, "include": ["/api/*"], "exclude": []}), encoding="utf-8")
    (SITE / "_headers").write_text("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n"
                                   "  X-Frame-Options: SAMEORIGIN\n", encoding="utf-8")

    # 2) split every course bundle: lesson list + free lessons public, member lessons private
    if PRIVATE.exists():
        shutil.rmtree(PRIVATE)
    PRIVATE.mkdir()
    COURSE.mkdir()
    public, private, info = {}, {}, {}
    free_strings, member_strings = set(), set()
    for c in catalog["courses"]:
        main_b, *extra = c["bundles"]
        data = json.loads((PLAYER / f"{main_b}.json").read_text(encoding="utf-8"))
        free = [l["id"] for l in data["lessons"] if l.get("free_preview")]
        member = [l["id"] for l in data["lessons"] if not l.get("free_preview") and l["id"] in data["content"]]
        assert free and member, (c["id"], free, member)
        pub_content = {k: v for k, v in data["content"].items() if k in free}
        priv_content = {k: v for k, v in data["content"].items() if k not in free}
        strings(pub_content, free_strings)
        strings([data["course"], data["lessons"]], free_strings)  # course map: titles + focus lines are public by design
        strings(priv_content, member_strings)
        public[f"{main_b}.json"] = dict(data, content=pub_content, phase2={"course": c["id"], "bundle": main_b, "member": member})
        private[main_b] = {"content": priv_content}
        info[main_b] = {"course": c["id"], "whole": False, "free": id_range(free)}
        for b in extra:  # full mocks: member-only as a whole
            whole = json.loads((PLAYER / f"{b}.json").read_text(encoding="utf-8"))
            strings(whole, member_strings)
            private[b] = whole
            info[b] = {"course": c["id"], "whole": True}
    for name in FREE_TESTS:
        data = strip_explanations(json.loads((PLAYER / name).read_text(encoding="utf-8")))  # free tests: results + wrong items only
        strings(data, free_strings)
        public[name] = data

    # 3) write public files + their media
    used = set()
    for name, data in public.items():
        text = json.dumps(data, ensure_ascii=False)
        (COURSE / name).write_text(text, encoding="utf-8")
        used |= set(MEDIA.findall(text))
    for rel in sorted(used):
        (COURSE / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(PLAYER / rel, COURSE / rel)
    course_page(catalog, info)
    (SITE / "org").mkdir()
    (SITE / "org" / "index.html").write_text(build_site.page((ROOT / "mockup" / "org.html").read_text(encoding="utf-8")), encoding="utf-8")
    # owner / LINE OA admin page (orders, grants, codes); not linked, noindex; every call needs ADMIN_TOKEN
    (SITE / "admin").mkdir()
    (SITE / "admin" / "index.html").write_text(build_site.page((ROOT / "mockup" / "admin.html").read_text(encoding="utf-8")), encoding="utf-8")

    # 4) write private files; media only members use move behind /api/content/<bundle>/...
    manifest = {"bundles": {}}
    priv_media = set()
    for b, data in private.items():
        text = json.dumps(data, ensure_ascii=False)
        assert len(MEDIA.findall(text)) == len(MEDIA_Q.findall(text)), f"{b}: media path not a whole JSON string"
        mine = sorted({m for m in MEDIA_Q.findall(text) if m not in used})
        for rel in mine:
            assert SAFE_MEDIA.match(rel), rel
        text = MEDIA_Q.sub(lambda m: f'"/api/content/{b}/{m.group(1)}"' if m.group(1) not in used else m.group(0), text)
        (PRIVATE / f"{b}.json").write_text(text, encoding="utf-8")
        manifest["bundles"][b] = {"course": info[b]["course"], "media": mine}
        priv_media |= set(mine)
    for rel in sorted(priv_media):
        (PRIVATE / "media" / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(PLAYER / rel, PRIVATE / "media" / rel)
    (PRIVATE / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    build_assessment_bank.main()  # after site/ exists: it leaves out every item already public there
    bank = json.loads((PRIVATE / "assess" / "bank.json").read_text(encoding="utf-8"))
    strings([[it["q"] for it in bank["items"]], [p["body"] for p in bank["passages"].values()]], member_strings)

    # 5) leak checks: no member bundle file, no member lesson, no member-only text anywhere in site/
    names = {p.name for p in SITE.rglob("*.json")}
    assert not {"bmock.json", "abmock.json", "bank.json"} & names, "full mock / assessment bank shipped publicly"
    assert not (COURSE / "mock.json").exists(), "mock.json must not be public on the course page"
    for name in public:
        d = json.loads((COURSE / name).read_text(encoding="utf-8"))
        if "phase2" in d:
            leaked = set(d["content"]) & set(d["phase2"]["member"])
            assert not leaked, (name, leaked)
    for p in (SITE / "test").glob("*.json"):  # phase-1 free tests (incl. the Full Mock 200 without explanations) are public by design
        strings(json.loads(p.read_text(encoding="utf-8")), free_strings)
    secret = member_strings - free_strings
    shipped = set()
    for p in SITE.rglob("*.json"):
        strings(json.loads(p.read_text(encoding="utf-8")), shipped)
    pages = "\n".join(p.read_text(encoding="utf-8") for p in SITE.rglob("*.html"))
    leaks = (secret & shipped) | {t for t in secret if t[:60] in pages}
    assert not leaks, f"{len(leaks)} member-only texts found in site/: {list(leaks)[:3]}"

    n_pub = sum(1 for f in SITE.rglob("*") if f.is_file())
    size_pub = sum(f.stat().st_size for f in SITE.rglob("*") if f.is_file())
    n_priv = sum(1 for f in PRIVATE.rglob("*") if f.is_file())
    size_priv = sum(f.stat().st_size for f in PRIVATE.rglob("*") if f.is_file())
    print(f"site/: {n_pub} files, {size_pub / 1e6:.1f} MB · course page: {len(public)} public JSON, {len(used)} media")
    print(f"site-private/: {n_priv} files, {size_priv / 1e6:.1f} MB · {len(private)} member bundles, {len(priv_media)} member-only media · "
          f"leak check: {len(secret)} member-only texts, 0 public")
    unpriced = [c["id"] for c in catalog["courses"] if c["price"] is None]
    if unpriced:
        print(f"note: no price yet for {len(unpriced)} courses (pages show 'สมัครสมาชิก · เร็วๆ นี้')")


if __name__ == "__main__":
    main()
