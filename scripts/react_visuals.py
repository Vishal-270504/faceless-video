"""Builds video-project/<name>/visuals.html for one React basics Short from scripts/react_specs.py.

Usage:  .venv\\Scripts\\python scripts\\react_visuals.py react-basics-01-components-jsx
Needs:  output\\timings\\<name>.json (run make_voice.py first) and SPECS[<name>] in scripts\\react_specs.py
Scene i = narration beat i (9 beats). Code, UI and tree scenes split the beat into steps.
Output uses only x, y and opacity tweens, so lint stays clean.
"""
import html
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PY = str(ROOT / ".venv" / "Scripts" / "python.exe")
sys.path.insert(0, str(ROOT / "scripts"))
from react_specs import SPECS  # noqa: E402

LH = 44          # code line height (px)
MAX_LINES = 10   # card height: 10 lines end near y 850
MAX_CHARS = 50   # 30 px Consolas: about 51 characters fit the card
NBEATS = 9

CSS = """
.chips{position:absolute;left:60px;right:60px;top:90px;display:flex;justify-content:space-between;align-items:center;font-size:26px;font-weight:700;color:#8b8ba3;letter-spacing:.04em}
.chip{padding:10px 22px;border:2px solid #2a2a3d;border-radius:999px}
.ct{position:absolute;left:0;top:0;width:1080px;height:1920px}
.h{position:absolute;left:60px;right:60px;top:170px;font-size:60px;font-weight:900;line-height:1.12;color:#fff;text-align:center}
.hl{background:#3b82f6;color:#fff;padding:0 12px;border-radius:10px;white-space:nowrap}
.bigtxt{position:absolute;left:60px;right:60px;text-align:center;font-weight:900;color:#fff;line-height:1.05}
.bigc{color:#e8704a}
.note{position:absolute;left:60px;right:60px;top:880px;text-align:center;font-size:34px;line-height:1.3;color:#c9d6ff}
.cnote{position:absolute;left:60px;right:60px;top:880px;text-align:center;font-size:34px;line-height:1.3;color:#c9d6ff;opacity:0}
.card{position:absolute;left:60px;right:60px;top:330px;background:#14141f;border:2px solid #26263a;border-radius:22px;overflow:hidden}
.bar{height:50px;background:#1c1c2b;border-bottom:2px solid #26263a;display:flex;align-items:center;padding:0 22px;font-size:24px;color:#8b8ba3;font-weight:700;font-family:Consolas,monospace}
.code{font-family:Consolas,monospace;font-size:30px;line-height:44px;color:#d7d7e5;padding:14px 0}
.ln{display:block;height:44px;white-space:pre}
.ln i{display:inline-block;width:62px;text-align:right;padding-right:22px;font-style:normal;color:#4b4b63}
.hbar{position:absolute;left:0;right:0;top:64px;height:44px;background:rgba(59,130,246,.28);border-left:6px solid #3b82f6;opacity:0}
.ui-body{padding:36px 40px 40px;display:flex;flex-direction:column;gap:22px}
.ui-h{font-size:70px;font-weight:900;color:#fff;line-height:1.1}
.ui-p{font-size:40px;color:#c9d6ff;line-height:1.3}
.ui-btn{align-self:flex-start;font-size:38px;font-weight:700;padding:16px 34px;border-radius:14px;background:#3b82f6;color:#fff}
.ui-btn.off{background:#26263a;color:#8b8ba3}
.ui-kv{display:flex;justify-content:space-between;align-items:center;font-size:36px;font-weight:700;padding:18px 26px;border:2px solid #26263a;border-radius:14px;color:#e6e6f0;background:#0f0f19}
.ui-kv b{font-weight:900;color:#fff}
.ui-bad{border-color:#e8704a;background:rgba(232,112,74,.16)}
.ui-bad b{color:#e8704a}
.ui-tag{align-self:flex-start;font-size:26px;font-weight:900;padding:6px 16px;border-radius:999px;background:#e8704a;color:#0b0b12}
.ui-row{display:flex;align-items:center;gap:22px;font-size:38px;color:#e6e6f0}
.ui-chk{width:34px;height:34px;border:4px solid #3b82f6;border-radius:8px;flex:none}
.ui-chk.on{background:#3b82f6}
.tn{position:absolute;border:2px solid #26263a;border-radius:18px;background:#14141f;font-size:34px;font-weight:900;color:#e6e6f0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.tn small{font-size:24px;font-weight:700;color:#8b8ba3;margin-top:8px}
.tnh{position:absolute;left:-2px;top:-2px;right:-2px;bottom:-2px;border-radius:18px;border:3px solid #3b82f6;background:rgba(59,130,246,.18);opacity:0}
.tline{position:absolute;background:#3b4363}
"""


def esc(s) -> str:
    return html.escape(str(s), quote=False)


def headline_plain(text: str, hl: str) -> str:
    t = esc(text)
    if hl and esc(hl) in t:
        t = t.replace(esc(hl), f'<span class="hl">{esc(hl)}</span>', 1)
    return t


def beat_spans(name: str) -> list:
    out = subprocess.run([PY, str(ROOT / "scripts" / "beat_times.py"), name],
                         capture_output=True, text=True, check=True, cwd=ROOT).stdout
    spans = []
    for line in out.splitlines():
        _, s, e, _ = line.split(" | ", 3)
        spans.append((float(s), float(e)))
    if len(spans) != NBEATS:
        sys.exit(f"FAILED | expected {NBEATS} beats, got {len(spans)}")
    return spans


def scene_dur(spans, i) -> float:
    start = spans[i][0]
    if i < len(spans) - 1:
        return spans[i + 1][0] - start
    return spans[i][1] - start + 0.4


def note_block(i: int, steps: list, tweens: list, start: float, dur: float) -> str:
    """Notes that fade in one after another, one per code or tree step."""
    out = []
    for k, st in enumerate(steps):
        out.append(f'<div class="cnote" id="s{i}n{k}">{esc(st["note"])}</div>')
        t = start + 0.5 + k * (dur - 0.5) / len(steps)
        tweens.append(f'tl.to("#s{i}n{k}", {{ opacity: 1, duration: 0.3 }}, {t + 0.1:.2f});')
        if k:
            tweens.append(f'tl.to("#s{i}n{k - 1}", {{ opacity: 0, duration: 0.2 }}, {t:.2f});')
    return "".join(out)


def code_body(i: int, sc: dict, start: float, dur: float, tweens: list) -> str:
    lines, steps = sc["lines"], sc["steps"]
    if len(lines) > MAX_LINES:
        sys.exit(f"FAILED | scene {i}: {len(lines)} code lines, max {MAX_LINES}")
    for l in lines:
        if len(l) > MAX_CHARS:
            sys.exit(f"FAILED | scene {i}: code line over {MAX_CHARS} characters: {l}")
    body = "".join(f'<span class="ln"><i>{k + 1}</i>{esc(l)}</span>' for k, l in enumerate(lines))
    out = (f'<div class="card v" id="s{i}card"><div class="bar">{esc(sc.get("file", ""))}</div>'
           f'<div class="code">{body}</div><div class="hbar" id="s{i}hb"></div></div>')
    out += note_block(i, steps, tweens, start, dur)
    for k, st in enumerate(steps):
        if not 0 <= st["line"] < len(lines):
            sys.exit(f"FAILED | scene {i}: step line {st['line']} out of range")
        t = start + 0.5 + k * (dur - 0.5) / len(steps)
        tweens.append(f'tl.to("#s{i}hb", {{ y: {st["line"] * LH}, opacity: 1, duration: 0.35, ease: "power2.out" }}, {t:.2f});')
    return out


def tree_body(i: int, sc: dict, start: float, dur: float, tweens: list) -> str:
    nodes = {n["id"]: n for n in sc["nodes"]}
    parts = []
    for pa, ch in sc["edges"]:
        p, c = nodes[pa], nodes[ch]
        px, py = p["x"] + p["w"] / 2, p["y"] + p["h"]
        cx, cy = c["x"] + c["w"] / 2, c["y"]
        my = (py + cy) / 2
        parts.append(f'<div class="tline" style="left:{px - 1.5:.1f}px;top:{py:.1f}px;width:3px;height:{my - py:.1f}px"></div>')
        if abs(cx - px) > 0.5:
            parts.append(f'<div class="tline" style="left:{min(px, cx) - 1.5:.1f}px;top:{my - 1.5:.1f}px;'
                         f'width:{abs(cx - px) + 3:.1f}px;height:3px"></div>')
        parts.append(f'<div class="tline" style="left:{cx - 1.5:.1f}px;top:{my:.1f}px;width:3px;height:{cy - my:.1f}px"></div>')
    for n in sc["nodes"]:
        parts.append(f'<div class="tn" style="left:{n["x"]}px;top:{n["y"]}px;width:{n["w"]}px;height:{n["h"]}px">'
                     f'<span>{esc(n["label"])}</span><small>{esc(n.get("sub", ""))}</small>'
                     f'<div class="tnh" id="s{i}t{n["id"]}"></div></div>')
    out = f'<div class="v" style="position:absolute;left:0;top:0;width:1080px;height:1920px">{"".join(parts)}</div>'
    out += note_block(i, sc["steps"], tweens, start, dur)
    for k, st in enumerate(sc["steps"]):
        t = start + 0.5 + k * (dur - 0.5) / len(sc["steps"])
        on = set(st.get("on", []))
        for n in sc["nodes"]:
            target = 1 if n["id"] in on else 0
            tweens.append(f'tl.to("#s{i}t{n["id"]}", {{ opacity: {target}, duration: 0.3 }}, {t:.2f});')
    return out


def big_body(sc: dict) -> str:
    big = sc["big"]
    size = 150 if len(big) <= 6 else 132 if len(big) <= 10 else 96 if len(big) <= 16 else 84
    cls = "bigtxt v" + (" bigc" if sc.get("color") == "bad" else "")
    return (f'<div class="{cls}" style="top:380px;font-size:{size}px">{esc(big)}</div>'
            f'<div class="note v" style="top:610px">{esc(sc.get("note", ""))}</div>')


def take_body(sc: dict) -> str:
    out = (f'<div class="bigtxt v" style="top:360px;font-size:70px">'
           f'{headline_plain(sc["rule"], sc.get("rule_hl", ""))}</div>')
    if sc.get("note"):
        out += f'<div class="note v" style="top:800px">{esc(sc["note"])}</div>'
    return out


def q_body(sc: dict) -> str:
    return (f'<div class="bigtxt v" style="top:330px;font-size:300px"><span class="hl" style="padding:0 40px">?</span></div>'
            f'<div class="note v" style="top:700px">{esc(sc.get("q", ""))}</div>')


def ui_steps(i: int, sc: dict, start: float, dur: float, tweens: list) -> str:
    steps = sc["steps"]
    seg = dur / len(steps)
    out = []
    for k, st in enumerate(steps):
        t = start + k * seg
        d = seg if k < len(steps) - 1 else start + dur - t
        note = f'<div class="note v">{esc(st["note"])}</div>' if st.get("note") else ""
        bar = esc(sc.get("bar", "localhost:5173"))
        out.append(f'<div class="clip ct" id="s{i}u{k}" data-start="{t:.2f}" data-duration="{d:.2f}" data-track-index="0">'
                   f'<div class="card v"><div class="bar">{bar}</div><div class="ui-body">{st["html"]}</div></div>'
                   f'{note}</div>')
        tweens.append(f'tl.from("#s{i}u{k} .v", {{ x: 50, opacity: 0, duration: 0.35, ease: "power2.out" }}, {t:.2f});')
    return "\n".join(out)


def build(name: str) -> str:
    spec = SPECS[name]
    beats = spec["beats"]
    if len(beats) != NBEATS:
        sys.exit(f"FAILED | spec has {len(beats)} beats, need {NBEATS}")
    spans = beat_spans(name)
    out = [f"<style>{CSS}</style>",
           f'<div class="chips"><span class="chip">React {spec["n"]} / 10</span><span class="chip">{esc(spec["chip"])}</span></div>']
    tweens = []
    for i, sc in enumerate(beats):
        start, dur = spans[i][0], scene_dur(spans, i)
        if len(sc["head"]) > 44:
            sys.exit(f"FAILED | scene {i}: headline over 44 characters: {sc['head']}")
        sid = f"s{i}"
        kind = sc["kind"]
        out.append(f'<div class="clip ct" id="{sid}" data-start="{start:.2f}" data-duration="{dur:.2f}" data-track-index="0">')
        out.append(f'<div class="h">{headline_plain(sc["head"], sc.get("hl", ""))}</div>')
        if kind == "code":
            out.append(code_body(i, sc, start, dur, tweens))
        elif kind == "tree":
            out.append(tree_body(i, sc, start, dur, tweens))
        elif kind == "big":
            out.append(big_body(sc))
        elif kind == "take":
            out.append(take_body(sc))
        elif kind == "q":
            out.append(q_body(sc))
        elif kind == "ui":
            pass  # step clips are added after this scene closes
        else:
            sys.exit(f"FAILED | scene {i}: unknown kind '{kind}'")
        out.append("</div>")
        tweens.append(f'tl.from("#{sid} .h", {{ y: 30, opacity: 0, duration: 0.4, ease: "power3.out" }}, {start + 0.05:.2f});')
        tweens.append(f'tl.from("#{sid} .v", {{ x: 60, opacity: 0, duration: 0.45, ease: "power3.out" }}, {start + 0.2:.2f});')
        if kind == "ui":
            out.append(ui_steps(i, sc, start, dur, tweens))
    script = "\n".join(tweens)
    return "\n".join(out) + f"\n<script>\n{script}\n</script>\n"


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit("usage: react_visuals.py <name>")
    name = sys.argv[1]
    if name not in SPECS:
        sys.exit(f"FAILED | no spec for {name} in scripts/react_specs.py")
    body = build(name)
    project = ROOT / "video-project" / name
    project.mkdir(parents=True, exist_ok=True)
    (project / "visuals.html").write_text(body, encoding="utf-8")
    print(f"visuals: {project / 'visuals.html'}")


if __name__ == "__main__":
    main()
