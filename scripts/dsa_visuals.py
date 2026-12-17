"""Builds video-project/<name>/visuals.html for one DSA Short from scripts/dsa_specs.py.

Usage:  .venv\\Scripts\\python scripts\\dsa_visuals.py dsa-31-best-time-buy-sell
Needs:  output\\timings\\<name>.json (run make_voice.py first) and SPECS[<name>] in scripts\\dsa_specs.py
Scene i = narration beat i (9 beats). Walkthrough steps split the example beat evenly.
Output uses only x, y and opacity tweens, so lint stays clean.
"""
import html
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PY = str(ROOT / ".venv" / "Scripts" / "python.exe")
sys.path.insert(0, str(ROOT / "scripts"))
from dsa_specs import SPECS  # noqa: E402

CSS = """
.chips{position:absolute;left:60px;right:60px;top:90px;display:flex;justify-content:space-between;align-items:center;font-size:26px;font-weight:700;color:#8b8ba3;letter-spacing:.04em}
.chip{padding:10px 22px;border:2px solid #2a2a3d;border-radius:999px}
.ct{position:absolute;left:0;top:0;width:1080px;height:1920px}
.h{position:absolute;left:60px;right:60px;top:170px;font-size:60px;font-weight:900;line-height:1.12;color:#fff;text-align:center}
.hl{background:#3b82f6;color:#fff;padding:0 12px;border-radius:10px}
.cell{position:absolute;height:120px;border-radius:16px;border:2px solid #26263a;background:#14141f;display:flex;align-items:center;justify-content:center;font-family:Consolas,monospace;font-size:46px;font-weight:900;color:#e6e6f0}
.cell.on{border-color:#3b82f6;background:rgba(59,130,246,.2);color:#fff}
.cell.bad{border-color:#e8704a;background:rgba(232,112,74,.18);color:#fff}
.ptr{position:absolute;font-size:26px;font-weight:700;color:#7fb0ff;text-align:center}
.gcell{position:absolute;width:110px;height:110px;border-radius:14px;border:2px solid #26263a;background:#14141f;display:flex;align-items:center;justify-content:center;font-family:Consolas,monospace;font-size:40px;font-weight:900;color:#e6e6f0}
.gcell.on{border-color:#3b82f6;background:rgba(59,130,246,.2);color:#fff}
.gcell.bad{border-color:#e8704a;background:rgba(232,112,74,.18);color:#fff}
.trow{position:absolute;left:60px;right:60px;height:58px;display:flex;align-items:center;justify-content:space-between;padding:0 28px;font-size:32px;font-weight:700;background:#14141f;border:2px solid #26263a;border-radius:14px;color:#e6e6f0;font-family:Consolas,monospace}
.trow.hd{color:#8b8ba3;font-size:26px;background:transparent;border-color:transparent}
.trow.on{border-color:#3b82f6;background:rgba(59,130,246,.18)}
.trow.bad{border-color:#e8704a;background:rgba(232,112,74,.16)}
.vars{position:absolute;left:60px;right:60px;text-align:center;font-size:44px;font-weight:700;color:#fff}
.note{position:absolute;left:60px;right:60px;text-align:center;font-size:32px;line-height:1.3;color:#c9d6ff}
.bigtxt{position:absolute;left:60px;right:60px;text-align:center;font-weight:900;color:#fff;line-height:1.05}
.bigc{color:#e8704a}
.tag{display:inline-block;font-size:26px;padding:6px 16px;border-radius:999px;background:#1f2a44;color:#7fb0ff;font-weight:700;vertical-align:middle}
.tagbad{background:#e8704a;color:#0b0b12;font-weight:900}
.card{position:absolute;left:60px;right:60px;top:330px;background:#14141f;border:2px solid #26263a;border-radius:22px;overflow:hidden}
.bar{height:50px;background:#1c1c2b;border-bottom:2px solid #26263a;display:flex;align-items:center;padding:0 22px;font-size:24px;color:#8b8ba3;font-weight:700}
.code{font-family:Consolas,monospace;font-size:28px;line-height:42px;color:#d7d7e5;white-space:normal;padding:12px 26px 14px}
.ln{display:block;height:42px;white-space:pre}
.hbar{position:absolute;left:0;right:0;top:62px;height:42px;background:rgba(59,130,246,.28);border-left:6px solid #3b82f6}
"""

CELL_GAP = 14
GRID_CELL = 110
GRID_GAP = 12
CODE_LH = 42  # 28 px code: about 58 characters fit a line (pre, no wrap), 13 lines fit the card


def esc(s: str) -> str:
    return html.escape(str(s), quote=False)


def headline(text: str, hl: str) -> str:
    return f'<div class="h">{headline_plain(text, hl)}</div>'


def cells_html(vals, hl=(), bad=(), ptr=None, top=480):
    n = len(vals)
    cw = min(150, (960 - CELL_GAP * (n - 1)) / n)
    total = n * cw + (n - 1) * CELL_GAP
    x0 = (1080 - total) / 2
    out = []
    for i, v in enumerate(vals):
        x = x0 + i * (cw + CELL_GAP)
        cls = "cell v" + (" on" if i in hl else "") + (" bad" if i in bad else "")
        out.append(f'<div class="{cls}" style="left:{x:.1f}px;top:{top}px;width:{cw:.1f}px">{esc(v)}</div>')
        if ptr and i in ptr:
            out.append(f'<div class="ptr v" style="left:{x:.1f}px;top:{top - 44}px;width:{cw:.1f}px">{esc(ptr[i])}</div>')
    return "".join(out)


def grid_html(g, hl=(), bad=(), top=420):
    rows, cols = len(g), len(g[0])
    total_w = cols * GRID_CELL + (cols - 1) * GRID_GAP
    x0 = (1080 - total_w) / 2
    out = []
    for r in range(rows):
        for c in range(cols):
            x = x0 + c * (GRID_CELL + GRID_GAP)
            y = top + r * (GRID_CELL + GRID_GAP)
            cls = "gcell v" + (" on" if (r, c) in hl else "") + (" bad" if (r, c) in bad else "")
            out.append(f'<div class="{cls}" style="left:{x:.1f}px;top:{y}px">{esc(g[r][c])}</div>')
    return "".join(out)


def table_html(rows, hl=(), bad=(), top=400, tight=False):
    # tight: 9 rows fit above the captions when each row is shorter
    step, height, font = (48, 44, 26) if tight else (64, 58, 32)
    out = []
    for i, row in enumerate(rows):
        cls = "trow v" + (" hd" if i == 0 else "") + (" on" if i in hl else "") + (" bad" if i in bad else "")
        cells = "".join(f"<span>{esc(c)}</span>" for c in row)
        out.append(f'<div class="{cls}" style="top:{top + i * step}px;height:{height}px;font-size:{font}px">{cells}</div>')
    return "".join(out)


def text_block(vars_text, note_text, vars_top, note_top):
    out = ""
    if vars_text:
        out += f'<div class="vars v" style="top:{vars_top}px">{esc(vars_text)}</div>'
    if note_text:
        out += f'<div class="note v" style="top:{note_top}px">{esc(note_text)}</div>'
    return out


def big_block(big, note, color=""):
    # short stats get the full size; longer phrases shrink so they stay on two lines above the note
    size = 132 if len(big) <= 10 else (96 if len(big) <= 16 else 84)
    cls = "bigtxt v" + (" bigc" if color == "bad" else "")
    return (f'<div class="{cls}" style="top:380px;font-size:{size}px">{esc(big)}</div>'
            f'<div class="note v" style="top:600px">{esc(note)}</div>')


def code_card(card_id, bar_id, title, lines, hidden=False):
    body = "".join(f'<span class="ln">{esc(l)}</span>' for l in lines)
    style = ' style="opacity:0"' if hidden else ""
    return (f'<div class="card v" id="{card_id}"{style}><div class="bar">{title}</div>'
            f'<div class="code">{body}</div><div class="hbar" id="{bar_id}"></div></div>')


def beat_spans(name: str):
    out = subprocess.run([PY, str(ROOT / "scripts" / "beat_times.py"), name],
                         capture_output=True, text=True, check=True, cwd=ROOT).stdout
    spans = []
    for line in out.splitlines():
        _, s, e, _ = line.split(" | ", 3)
        spans.append((float(s), float(e)))
    if len(spans) != 9:
        sys.exit(f"FAILED | expected 9 beats, got {len(spans)}")
    return spans


def scene_dur(spans, i):
    start = spans[i][0]
    if i < len(spans) - 1:
        return spans[i + 1][0] - start
    return spans[i][1] - start + 0.4


def build(name: str) -> str:
    spec = SPECS[name]
    spans = beat_spans(name)
    n = spec["n"]
    out = [f"<style>{CSS}</style>",
           f'<div class="chips"><span class="chip">DSA {n} / 50</span><span class="chip">{esc(spec["chip"])}</span></div>']
    tweens = []
    code_lines = spec["py"] + spec["java"]
    for line in code_lines:
        if len(line) > 58:
            sys.exit(f"FAILED | code line over 58 characters: {line}")

    # scenes (one per beat)
    for i in range(9):
        sid = f"s{i}"
        start, dur = spans[i][0], scene_dur(spans, i)
        out.append(f'<div class="clip ct" id="{sid}" data-start="{start:.2f}" data-duration="{dur:.2f}" data-track-index="0">')
        out.append(headline(spec["heads"][i], spec["hls"][i]))
        if i == 0:
            h = spec["hook"]
            out.append(cells_html(h["vals"], top=480) + text_block(h.get("label", ""), "", 650, 735))
        elif i == 1:
            b = spec["slow"]
            out.append(big_block(b["big"], b["note"], "bad"))
        elif i == 2:
            c = spec["clue"]
            out.append(big_block(c["big"], c["note"]))
        elif i == 3:
            out.append(code_card(f"s3py", "s3hpy", "Python: core loop", spec["py"]))
            out.append(code_card("s3j", "s3hj", "Java: same loop", spec["java"], hidden=True))
            py_len, j_len = len(spec["py"]), len(spec["java"])
            t0 = start + 0.8
            mid = start + dur / 2
            for k in range(py_len):
                tweens.append(f'tl.to("#s3hpy", {{ y: {k * CODE_LH}, duration: 0.3, ease: "power2.out" }}, {t0 + k * (mid - 0.5 - t0) / py_len:.2f});')
            tweens.append(f'tl.to("#s3py", {{ opacity: 0, duration: 0.4 }}, {mid:.2f});')
            tweens.append(f'tl.to("#s3j", {{ opacity: 1, duration: 0.4 }}, {mid:.2f});')
            for k in range(j_len):
                t = mid + 0.6 + k * (start + dur - 0.8 - mid - 0.6) / j_len
                tweens.append(f'tl.to("#s3hj", {{ y: {k * CODE_LH}, duration: 0.3, ease: "power2.out" }}, {t:.2f});')
        elif i == 5:
            b = spec["big"]
            out.append(big_block(b["big"], b["note"]))
        elif i == 6:
            out.append(f'<div class="trow bad v" style="top:430px"><span>{esc(spec["bad"])}</span><span class="tag tagbad">wrong</span></div>')
            out.append(f'<div class="trow v" style="top:540px"><span>{esc(spec["fix"])}</span><span class="tag">fix</span></div>')
        elif i == 7:
            out.append(f'<div class="bigtxt v" style="top:400px;font-size:62px">{headline_plain(spec["rule"], spec["rule_hl"])}</div>')
        elif i == 8:
            out.append(f'<div class="bigtxt v" style="top:330px;font-size:300px"><span class="hl" style="padding:0 40px">?</span></div>'
                       f'<div class="note v" style="top:700px">{esc(spec.get("q", ""))}</div>')
        out.append("</div>")
        tweens.append(f'tl.from("#{sid} .h", {{ y: 30, opacity: 0, duration: 0.4, ease: "power3.out" }}, {start + 0.05:.2f});')
        tweens.append(f'tl.from("#{sid} .v", {{ x: 60, opacity: 0, duration: 0.45, ease: "power3.out" }}, {start + 0.2:.2f});')

    # walkthrough: split the example beat evenly into steps (one clip each)
    kind = spec["walk"]["kind"]
    steps = spec["walk"]["steps"]
    st, sd = spans[4][0], scene_dur(spans, 4)
    k_dur = sd / len(steps)
    for k, step in enumerate(steps):
        t = st + k * k_dur
        out.append(f'<div class="clip ct" id="w{k}" data-start="{t:.2f}" data-duration="{k_dur:.2f}" data-track-index="0">')
        if kind == "cells":
            body = cells_html(step["v"], step.get("hl", ()), step.get("bad", ()), step.get("p"), top=480)
            body += text_block(step.get("vars", ""), step.get("note", ""), 650, 735)
        elif kind == "grid":
            body = grid_html(step["g"], [tuple(x) for x in step.get("hl", [])], [tuple(x) for x in step.get("bad", [])], top=420)
            body += text_block(step.get("vars", ""), step.get("note", ""), 800, 870)
        elif kind == "table":
            tight = bool(step.get("tight"))
            body = table_html(step["rows"], step.get("hl", ()), step.get("bad", ()), top=400, tight=tight)
            body += text_block(step.get("vars", ""), step.get("note", ""), 850 if tight else 810, 915 if tight else 880)
        else:
            sys.exit(f"FAILED | unknown walk kind '{kind}' (use cells, grid or table)")
        out.append(body)
        out.append("</div>")
        tweens.append(f'tl.from("#w{k} .v", {{ x: 50, opacity: 0, duration: 0.3, ease: "power2.out", stagger: 0.04 }}, {t:.2f});')

    script = "\n".join(tweens)
    return "\n".join(out) + f"\n<script>\n{script}\n</script>\n"


def headline_plain(text: str, hl: str) -> str:
    t = esc(text)
    if hl and esc(hl) in t:
        t = t.replace(esc(hl), f'<span class="hl">{esc(hl)}</span>', 1)
    return t


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit("usage: dsa_visuals.py <name>")
    name = sys.argv[1]
    if name not in SPECS:
        sys.exit(f"FAILED | no spec for {name} in scripts/dsa_specs.py")
    body = build(name)
    project = ROOT / "video-project" / name
    project.mkdir(parents=True, exist_ok=True)
    (project / "visuals.html").write_text(body, encoding="utf-8")
    print(f"visuals: {project / 'visuals.html'}")


if __name__ == "__main__":
    main()
