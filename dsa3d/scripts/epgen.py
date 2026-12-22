"""Episode builder helpers. A script ep_NN.py imports * from here and calls ep(...). See ep_52.py for a full example.
V(rows, hi, ptr, aux, bars) = one 3D scene state; P(label, col, row, color) = pointer; C(head, *lines) = card.
ep(num, lc, name, pattern, javaFile, intro, code, trace, cx) writes episodes/dsa-<num>-<slug>.json."""
import json
from pathlib import Path
OUT = str(Path(__file__).resolve().parent.parent / "episodes") + "/"

def V(rows, hi=None, ptr=None, aux=None, bars=False):
    d = {"rows": rows}
    if bars: d["bars"] = True
    if hi: d["hi"] = hi
    if ptr: d["ptr"] = [{"l": l, "c": c, **({"r": r} if r else {}), **({"col": col} if col else {})} for (l, c, r, col) in ptr]
    if aux is not None: d["aux"] = {"label": aux[0], "cells": aux[1]}
    return d
def P(l, c, r=0, col=None): return (l, c, r, col)

def ep(num, lc, name, pattern, java, intro, code, trace, cx):
    segs_i = [dict(id=f"i{n+1}", text=t, viz=v, card=c) for n, (t, v, c) in enumerate(intro)]
    segs_k = []
    for n, k in enumerate(code):
        line, up, text, viz = (list(k) + [None] * 4)[:4] if len(k) == 4 else (k[0], None, k[1], None)
        d = dict(id=f"k{n+1}", codeLine=line, text=text)
        if up: d["showUpTo"] = up
        if viz: d["viz"] = viz
        segs_k.append(d)
    segs_t = [dict(id=f"t{n+1}", codeLine=l, vars=vr, text=t, viz=v) for n, (l, vr, t, v) in enumerate(trace)]
    segs_x = [dict(id="x1", text=cx[0], card=dict(head="Complexity", big=True, lines=cx[1]))]
    slug = name.lower().replace(" ", "-")
    eid = f"dsa-{num}-{slug}"
    data = dict(id=eid, num=num, lc=lc, name=name, pattern=pattern, javaFile=java,
                voice=dict(name="af_heart", speed=1.0),
                sections=[dict(kind="intro", segments=segs_i), dict(kind="code", segments=segs_k),
                          dict(kind="trace", segments=segs_t), dict(kind="complexity", segments=segs_x)])
    open(OUT + eid + ".json", "w", encoding="utf-8").write(json.dumps(data, indent=1))
    print(eid)

C = lambda head, *lines: dict(head=head, lines=list(lines))

