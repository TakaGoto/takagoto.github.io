#!/usr/bin/env python3
"""Draws the 1200x630 share picture of each post into assets/img/og/<slug>.jpg.

Run from the repo root:  python3 _og/make.py [slug ...]
A new post needs a drawing in ART below and `image: /assets/img/og/<slug>.jpg` in its
front matter. Without one it keeps the site's default picture. Needs Chrome and Pillow.
"""
import glob, html, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
BG, RAISED, TEXT, MUTED, LINE = "#0F1117", "#1C1F2B", "#E8E6E3", "#8B8580", "#3A3E4D"
GREEN, AMBER, RED, BLUE = "#10B981", "#F59E0B", "#EF4444", "#3B82F6"


def box(x, y, w, h, r=18, fill=RAISED, stroke=LINE, sw=3, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def text(x, y, s, size=30, fill=TEXT, anchor="middle", mono=True, weight=400, extra=""):
    font = "JetBrains Mono" if mono else "Space Grotesk"
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{html.escape(s)}</text>'


def line(x1, y1, x2, y2, c=LINE, w=5, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {extra}/>'


def cross(cx, cy, r, c=RED, w=12):
    return line(cx - r, cy - r, cx + r, cy + r, c, w) + line(cx + r, cy - r, cx - r, cy + r, c, w)


def check(cx, cy, r, c=GREEN, w=12):
    return f'<polyline points="{cx-r},{cy} {cx-r*.25},{cy+r*.75} {cx+r},{cy-r*.75}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def arrow(x1, y1, x2, y2, c=MUTED, w=5):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    tips = "".join(line(x2, y2, x2 - 16 * math.cos(a + d), y2 - 16 * math.sin(a + d), c, w) for d in (0.6, -0.6))
    return line(x1, y1, x2, y2, c, w) + tips


def svg(inner):
    return f'<svg viewBox="0 0 440 510" width="440" height="510" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'


def phones(*files):
    return '<div class="phones n%d">' % len(files) + "".join(f'<img src="file://{ROOT}/assets/img/{f}">' for f in files) + "</div>"


def rows(items, h=66, gap=16, top=None):
    """Stacked labels, each with a mark on the right."""
    top = (510 - len(items) * (h + gap) + gap) / 2 if top is None else top
    out = ""
    for i, (label, mark) in enumerate(items):
        y = top + i * (h + gap)
        out += box(20, y, 400, h) + text(44, y + h / 2 + 9, label, 26, anchor="start") + (mark(384, y + h / 2, 11) if mark else "")
    return out


def thin(f, c):
    return lambda x, y, r: f(x, y, r, c, 7)


ART = {
    # a close button whose X missed the middle
    "my-ai-cant-center-an-x-button-on-mobile": lambda: svg(
        box(50, 85, 340, 340, 80, sw=5)
        + line(220, 60, 220, 450, MUTED, 3, 'stroke-dasharray="4 14"') + line(25, 255, 415, 255, MUTED, 3, 'stroke-dasharray="4 14"')
        + cross(278, 196, 54, TEXT, 22)),
    # the photo that uploaded fine and held nothing
    "what-ai-wont-tell-you-about-building-a-mobile-app-with-it": lambda: svg(
        box(40, 75, 360, 360, 28, "none", MUTED, 4, 'stroke-dasharray="14 14"')
        + text(220, 250, "photo.jpg", 36) + text(220, 306, "0 bytes", 36, RED)),
    "what-ai-cant-debug-lessons-from-a-react-native-build-crash": lambda: svg(
        box(20, 85, 180, 320, 34, sw=5) + check(110, 245, 40) + text(110, 455, "debug", 28, MUTED)
        + box(240, 85, 180, 320, 34, "#07080B", sw=5) + cross(330, 245, 32) + text(330, 455, "production", 28, MUTED)),
    "automating-development-with-claude-code-subagents": lambda: svg(
        "".join(f'<path d="M220 165 C220 260 {x} 240 {x} 330" fill="none" stroke="{LINE}" stroke-width="6"/>' for x in (80, 220, 360))
        + box(160, 75, 120, 100, 26, GREEN, GREEN) + "".join(box(x - 48, 330, 96, 84, 22, sw=4, stroke=GREEN) for x in (80, 220, 360))),
    "claude-in-xcode-a-developers-first-impressions": lambda: svg(
        box(10, 85, 420, 340, 22, sw=4) + line(290, 87, 290, 423, LINE, 4)
        + "".join(line(x, y, x + w, y, c, 12) for x, y, w, c in ((40, 135, 110, BLUE), (64, 175, 170, MUTED), (64, 215, 120, GREEN), (88, 255, 150, MUTED), (88, 295, 90, AMBER), (64, 335, 140, MUTED), (40, 375, 40, BLUE)))
        + box(312, 120, 96, 60, 16, LINE, LINE) + box(312, 200, 96, 130, 16, GREEN, GREEN)),
    "building-rag-locally-to-actually-understand-it": lambda: svg("".join(
        box(90, 15 + i * 84, 260, 58, 14, GREEN if s == "retrieve" else RAISED, GREEN if s == "retrieve" else LINE)
        + text(220, 53 + i * 84, s, 27, BG if s == "retrieve" else TEXT) + (line(220, 75 + i * 84, 220, 97 + i * 84, MUTED, 4) if i < 5 else "")
        for i, s in enumerate(("ingest", "chunk", "embed", "retrieve", "prompt", "generate")))),
    "reducing-app-store-rejection-friction": lambda: svg(rows([
        ("privacy manifest", thin(cross, RED)), ("permissions", thin(check, GREEN)), ("privacy policy", thin(check, GREEN)),
        ("restore purchase", thin(cross, RED)), ("app icon", thin(check, GREEN))])),
    "four-claude-code-features-you-probably-arent-using": lambda: svg("".join(
        box(x, y + 12, 195, 195, 30, "#07080B", LINE, 4) + box(x, y, 195, 190, 30, sw=4) + text(x + 97, y + 95 + z * .34, s, z, GREEN)
        for x, y, s, z in ((15, 50, "!", 84), (230, 50, "-p", 72), (15, 265, "^G", 72), (230, 265, "@", 84)))),
    # a written rule lets the arrow through, a real check stops it
    "claude-rules-vs-real-rules": lambda: svg(
        line(230, 60, 230, 225, MUTED, 8, 'stroke-dasharray="2 22"') + arrow(40, 142, 400, 142, RED, 9) + text(20, 92, "CLAUDE.md", 26, MUTED, "start")
        + line(230, 290, 230, 455, GREEN, 18) + arrow(40, 372, 196, 372, TEXT, 9) + text(20, 322, "CI", 26, MUTED, "start")),
    "stop-sprinting-start-learning": lambda: svg(
        box(10, 95, 400, 110, 30, GREEN, GREEN) + text(210, 161, "why this approach?", 32, BG)
        + box(30, 240, 400, 150, 30) + text(230, 303, "what are the", 32) + text(230, 349, "downsides?", 32)),
    "announcing-rag-academy": lambda: f'<img src="file://{ROOT}/ragacademy/icon.svg" style="width:320px;height:320px">',
    "is-ai-killing-framework-innovation": lambda: svg("".join(
        box(60, 30 + i * 118, 320, 92, 20) + text(220, 88 + i * 118, s, 36) for i, s in enumerate(("jQuery", "Angular", "React")))
        + box(60, 384, 320, 92, 20, "none", AMBER, 4, 'stroke-dasharray="12 12"') + text(220, 443, "?", 40, AMBER)),
    "custom-software-is-finally-affordable-for-small-businesses": lambda: svg(
        text(220, 215, "$60,000+", 84, MUTED, mono=False, weight=700) + line(20, 188, 420, 188, RED, 10)
        + text(220, 345, "a weekend", 76, GREEN, mono=False, weight=700)),
    "i-built-a-harness-that-releases-ios-apps": lambda: phones("apps/mopsmash-1.jpg", "apps/divebell-1.jpg", "apps/kneelbloom-1.jpg"),
    "mobile-farm-part-1-the-apps-i-threw-away": lambda: '<div class="tossed">' + phones("harness/before-turnbook.jpg") + "</div>",
    "mobile-farm-part-2-what-the-simulator-didnt-catch": lambda: '<div class="real">' + phones("apps/divebell-1.jpg") + "</div>",
    "mobile-farm-part-3-testing-the-harness": lambda: phones("harness/kneelbloom-a.jpg", "harness/kneelbloom-b.jpg", "harness/kneelbloom-c.jpg"),
}

CSS = f"""
*{{margin:0;box-sizing:border-box}} body{{width:1200px;height:630px;background:{BG};color:{TEXT};font-family:'Space Grotesk';overflow:hidden;position:relative}}
h1{{position:absolute;left:72px;top:72px;width:590px;font-size:68px;line-height:1.08;font-weight:700;letter-spacing:-.025em;text-wrap:balance}}
h1.long{{font-size:58px}} p{{position:absolute;left:72px;bottom:60px;font:400 24px 'JetBrains Mono';color:{MUTED}}}
.art{{position:absolute;right:56px;top:0;width:440px;height:630px;display:flex;align-items:center;justify-content:center}}
.phones img{{display:block;border-radius:30px;border:3px solid {LINE};width:252px}}
.phones.n3{{position:relative;width:440px;height:510px}} .phones.n3 img{{position:absolute;width:196px;border-radius:24px}}
.n3 img:nth-child(1){{left:-34px;top:70px}} .n3 img:nth-child(2){{left:122px;top:28px;z-index:2;box-shadow:0 0 60px {BG}}} .n3 img:nth-child(3){{right:-34px;top:70px}}
.tossed{{transform:rotate(14deg) translate(10px,46px);opacity:.82}}
"""


def title(slug):
    path, = glob.glob(f"{ROOT}/_posts/????-??-??-{slug}.md")
    return re.search(r'^title: "(.*)"$', open(path, encoding="utf-8").read(), re.M).group(1)


def draw(slug):
    t = title(slug)
    page = f"""<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400&family=Space+Grotesk:wght@400;700&display=block">
<style>{CSS}</style><h1 class="{'long' if len(t) > 46 else ''}">{re.sub(r"Part (\d):", r"Part&nbsp;\1:", html.escape(t))}</h1><p>takagoto.github.io</p><div class="art">{ART[slug]()}</div>"""
    with tempfile.TemporaryDirectory() as d:
        src, raw = f"{d}/card.html", f"{d}/card.png"
        open(src, "w", encoding="utf-8").write(page)
        # taller window than the card: headless Chrome can leave a band at the bottom edge
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={d}/profile", "--allow-file-access-from-files",
                        "--window-size=1200,900", "--virtual-time-budget=6000", f"--screenshot={raw}", f"file://{src}"], check=True, capture_output=True, timeout=60)
        out = f"{ROOT}/assets/img/og/{slug}.jpg"
        Image.open(raw).convert("RGB").crop((0, 0, 1200, 630)).save(out, quality=90, subsampling=0, optimize=True)
    return f"{os.path.getsize(out) // 1024:>4} KB  {slug}"


if __name__ == "__main__":
    os.makedirs(f"{ROOT}/assets/img/og", exist_ok=True)
    with ThreadPoolExecutor(3) as pool:
        for done in pool.map(draw, sys.argv[1:] or ART):
            print(done)
