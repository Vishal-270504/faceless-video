"""Render one 941x1672 (9:16) PNG per Short, in metadata order, from scripts/thumbnail_data.py.

Output: thumbnails/NN-<slug>.png only. The HTML is written to the temp folder, not the repo.
Uses the Chrome or Edge already on this PC (headless screenshot), so nothing is downloaded.
Usage: python scripts/make_thumbnail.py            (all)
       python scripts/make_thumbnail.py 1 5 81     (by number, 1-based)
"""
import html
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from thumbnail_data import THUMBS  # noqa: E402

OUT = ROOT / "thumbnails"
TMP = pathlib.Path(tempfile.gettempdir()) / "shorts-thumb-html"
BROWSERS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]
W, H = 941, 1672

# Colour sets: each thumbnail picks one, rotating so neighbours differ.
PAL = [
    dict(bg="#ff6a13", text="#ffffff", hl="#111111", hl_fg="#ffffff", stat="#ffffff", card="#140e0a", ok="#fde047", bad="#ff3b5c"),
    dict(bg="#5b21b6", text="#ffffff", hl="#facc15", hl_fg="#111111", stat="#facc15", card="#120a2a", ok="#a78bfa", bad="#fb7185"),
    dict(bg="#d9ff3f", text="#0a0a0a", hl="#0a0a0a", hl_fg="#d9ff3f", stat="#0a0a0a", card="#0a0a0a", ok="#d9ff3f", bad="#ff4d6d"),
    dict(bg="#ff2d7a", text="#ffffff", hl="#ffffff", hl_fg="#ff2d7a", stat="#ffffff", card="#1f0010", ok="#fbcfe8", bad="#fde047"),
    dict(bg="#06b6d4", text="#0b1020", hl="#0b1020", hl_fg="#67e8f9", stat="#0b1020", card="#0b1020", ok="#67e8f9", bad="#fb7185"),
    dict(bg="#facc15", text="#111111", hl="#111111", hl_fg="#facc15", stat="#111111", card="#111111", ok="#facc15", bad="#ef4444"),
    dict(bg="#064e3b", text="#ffffff", hl="#34d399", hl_fg="#022c22", stat="#34d399", card="#022c22", ok="#34d399", bad="#f97316"),
    dict(bg="#dc2626", text="#ffffff", hl="#fef08a", hl_fg="#111111", stat="#ffffff", card="#1c0202", ok="#fca5a5", bad="#fef08a"),
]


def markup(text):
    s = html.escape(text)
    s = re.sub(r"\[\[(.+?)\]\]", r'<span class="hl">\1</span>', s)
    s = re.sub(r"\(\((.+?)\)\)", r'<span class="bad">\1</span>', s)
    return s


def stat_px(n):
    """Shrink the big fact so it fits the 820 px column (uppercase words are wider)."""
    upper_word = n.isupper() and n.replace(" ", "").isalpha()
    factor = 0.8 if upper_word else 0.6
    return min(260, int(820 / (max(len(n), 1) * factor)))


def page(t, i):
    P = PAL[(i * 3) % len(PAL)]
    fs = stat_px(t["n"])
    layout_a = i % 2 == 0  # A: headline top, big fact below. B: big fact top, headline below.
    h_top, s_top, c_top = (250, 820, 1200) if layout_a else (560, 200, 1150)
    lines = "".join(f"<div>{markup(l)}</div>" for l in t["h"])
    tone_colour = {"ok": P["ok"], "bad": P["bad"], "plain": "#7c8294"}
    rows = "".join(
        f'<div class="row"><i style="background:{tone_colour[tone]}"></i><span>{html.escape(text)}</span></div>'
        for text, tone in t["r"]
    )
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:{P["bg"]};color:{P["text"]};font-family:'Segoe UI',Arial,sans-serif}}
.logo{{position:absolute;left:64px;top:64px;width:150px;height:150px;border-radius:30px;background:{P["hl"]};color:{P["hl_fg"]};
font:900 38px/1 'Segoe UI Black','Segoe UI',Arial;display:flex;align-items:center;justify-content:center;text-align:center;letter-spacing:.02em}}
.chip{{position:absolute;left:246px;top:100px;font:700 32px 'Segoe UI',Arial;letter-spacing:.12em;border:3px solid {P["text"]};border-radius:999px;padding:10px 26px}}
.h{{position:absolute;left:64px;width:820px;margin:0;font:900 102px/1.1 'Segoe UI Black','Segoe UI',Arial;text-transform:uppercase;letter-spacing:-.01em}}
.hl{{background:{P["hl"]};color:{P["hl_fg"]};padding:0 18px;border-radius:18px}}
.bad{{background:{P["bad"]};color:#111;padding:0 18px;border-radius:18px}}
.stat{{position:absolute;left:60px;white-space:nowrap;font:900 {fs}px/.9 'Segoe UI Black','Segoe UI',Arial;color:{P["stat"]};letter-spacing:-.03em}}
.unit{{position:absolute;left:68px;width:820px;font:700 46px 'Segoe UI',Arial;opacity:.92}}
.card{{position:absolute;left:64px;width:813px;background:{P["card"]};color:#f3f4f8;border-radius:30px;overflow:hidden}}
.row{{display:flex;align-items:center;gap:22px;padding:26px 34px;border-top:2px solid rgba(255,255,255,.08);font:600 36px Consolas,'Cascadia Mono',monospace}}
.row:first-child{{border-top:none}}
.row i{{width:22px;height:22px;border-radius:50%;flex:none}}
</style></head><body>
<div class="logo">{html.escape(t["g"])}</div>
<div class="chip">{html.escape(t["c"])}</div>
<h1 class="h" style="top:{h_top}px">{lines}</h1>
<div class="stat" style="top:{s_top}px">{html.escape(t["n"])}</div>
<div class="unit" style="top:{s_top + 262}px">{html.escape(t["u"])}</div>
<div class="card" style="top:{c_top}px">{rows}</div>
</body></html>"""


def chrome():
    for p in BROWSERS:
        if pathlib.Path(p).exists():
            return p
    raise SystemExit("No Chrome or Edge found")


def render(i):
    t = THUMBS[i]
    name = f"{i + 1:02d}-{t['s']}"
    TMP.mkdir(parents=True, exist_ok=True)
    html_path = TMP / f"{name}.html"
    png_path = OUT / f"{name}.png"
    html_path.write_text(page(t, i), encoding="utf-8")
    subprocess.run(
        [chrome(), "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={W},{H}",
         f"--screenshot={png_path}", html_path.resolve().as_uri()],
        check=True, capture_output=True, timeout=90,
    )
    assert png_path.exists() and png_path.stat().st_size > 5000, f"render failed: {name}"
    return name


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    args = sys.argv[1:]
    idxs = range(len(THUMBS)) if not args else [int(a) - 1 for a in args]
    for i in idxs:
        print("OK", render(i))
