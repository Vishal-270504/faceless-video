import React from "react";
import { AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame } from "remotion";
import { EpisodeData, Segment, Viz } from "./types";
import { CANVAS_H, CANVAS_TOP, FPS, GAP_SEC, HEIGHT, WIDTH, enter, theme } from "./theme";
import { Scene3D } from "./Scene3D";
import generated from "./generated/episode.json";

export const episode = generated as unknown as EpisodeData;

type Flat = Segment & { kind: string; from: number; viz: Viz; prevViz?: Viz };
const LABEL: Record<string, string> = { intro: "THE QUESTION", code: "JAVA, LINE BY LINE", trace: "TRACE IT", complexity: "COMPLEXITY" };

// Flatten once. A segment without its own viz keeps the previous one (no transition).
const flat: Flat[] = [];
episode.sections.forEach((sec) =>
  sec.segments.forEach((seg) => {
    const last = flat[flat.length - 1];
    const viz = seg.viz ?? last?.viz;
    if (!viz) throw new Error(`${seg.id}: the first segment needs a viz`);
    flat.push({ ...seg, kind: sec.kind, from: Math.round(seg.startSec * FPS), viz, prevViz: seg.viz ? last?.viz : undefined });
  })
);

const Caption: React.FC<{ text: string; f: number }> = ({ text, f }) => (
  <div style={{ position: "absolute", left: 50, right: 50, top: CANVAS_TOP + CANVAS_H + 14, height: 140, padding: "16px 28px", boxSizing: "border-box", background: "rgba(19,19,29,0.95)", border: `2px solid ${theme.panelEdge}`, borderRadius: 20, fontSize: 34, lineHeight: 1.3, fontWeight: 600, display: "flex", alignItems: "center", opacity: enter(f, 0, 8) }}>
    {text}
  </div>
);

const LOWER_TOP = CANVAS_TOP + CANVAS_H + 14 + 140 + 18;
const LINE_H = 46;
const CHAR_W = 28 * 0.6;
const GUTTER = 64;

const CodePanel: React.FC<{ lines: string[]; seg: Flat; f: number }> = ({ lines, seg, f }) => {
  const cur = seg.codeLine ?? 0;
  const upTo = seg.kind === "code" ? seg.showUpTo ?? cur : lines.length;
  return (
    <div style={{ position: "absolute", left: 50, right: 50, top: LOWER_TOP, background: theme.panel, border: `2px solid ${theme.panelEdge}`, borderRadius: 20, padding: "14px 0 16px" }}>
      <div style={{ fontFamily: theme.mono, fontSize: 22, color: theme.grey, padding: "0 28px 8px" }}>Solution.java</div>
      {lines.map((line, i) => {
        const n = i + 1;
        if (n > upTo) return <div key={n} style={{ height: LINE_H }} />;
        const hot = n === cur;
        const isNew = seg.kind === "code" && n >= cur;
        const guides = Math.floor((line.length - line.trimStart().length) / 4);
        return (
          <div key={n} style={{ position: "relative", display: "flex", alignItems: "center", height: LINE_H, background: hot ? theme.accentSoft : "transparent", borderLeft: `6px solid ${hot ? theme.accent : "transparent"}`, opacity: isNew ? enter(f, 0, 10) : 1 }}>
            {Array.from({ length: guides }, (_, g) => (
              <div key={g} style={{ position: "absolute", top: 0, bottom: 0, left: GUTTER + g * 4 * CHAR_W + 2 * CHAR_W, width: 1, background: "rgba(154,154,171,0.2)" }} />
            ))}
            <div style={{ width: GUTTER, textAlign: "right", paddingRight: 20, color: theme.grey, fontFamily: theme.mono, fontSize: 24 }}>{n}</div>
            <div style={{ fontFamily: theme.mono, fontSize: 28, whiteSpace: "pre", color: hot ? theme.text : "#cfcfdc", fontWeight: hot ? 700 : 400 }}>{line}</div>
          </div>
        );
      })}
    </div>
  );
};

const CardPanel: React.FC<{ seg: Flat; f: number }> = ({ seg, f }) => {
  const c = seg.card;
  if (!c) return null;
  return (
    <div style={{ position: "absolute", left: 50, right: 50, top: LOWER_TOP, minHeight: 360, background: theme.panel, border: `2px solid ${theme.panelEdge}`, borderRadius: 20, padding: "28px 36px", opacity: enter(f, 0, 10) }}>
      <div style={{ fontSize: 28, fontWeight: 800, letterSpacing: 2, color: theme.accent, marginBottom: 18 }}>{c.head.toUpperCase()}</div>
      {c.lines.map((l, i) => (
        <div key={i} style={{ fontFamily: c.big ? theme.sans : theme.mono, fontSize: c.big ? 64 : 34, fontWeight: c.big ? 900 : 500, lineHeight: 1.35, color: c.big ? theme.text : "#e4e4ee", marginBottom: c.big ? 18 : 8, opacity: enter(f, i * 5, 10), whiteSpace: "pre-wrap" }}>
          {l}
        </div>
      ))}
    </div>
  );
};

export const Episode: React.FC = () => {
  const frame = useCurrentFrame();
  let idx = 0;
  for (let i = 0; i < flat.length; i++) if (flat[i].from <= frame) idx = i;
  const seg = flat[idx];
  const local = frame - seg.from;
  const total = Math.ceil(episode.totalSec * FPS);

  return (
    <AbsoluteFill style={{ background: theme.bg, fontFamily: theme.sans, color: theme.text, width: WIDTH, height: HEIGHT }}>
      <div style={{ position: "absolute", top: 0, left: 0, width: WIDTH, height: 10, background: theme.panelEdge }}>
        <div style={{ width: `${Math.min(100, (frame / total) * 100)}%`, height: "100%", background: theme.accent }} />
      </div>
      <div style={{ position: "absolute", top: 54, left: 50, right: 50, display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <div style={{ padding: "10px 24px", borderRadius: 999, background: theme.accentSoft, border: `2px solid ${theme.accent}`, fontSize: 30, fontWeight: 800 }}>
          LeetCode {episode.lc} · {episode.pattern}
        </div>
        <div style={{ fontSize: 26, fontWeight: 800, letterSpacing: 2, color: theme.grey }}>{LABEL[seg.kind]}</div>
      </div>
      <div style={{ position: "absolute", top: CANVAS_TOP, left: 0, width: WIDTH, height: CANVAS_H }}>
        <Scene3D frame={frame} local={local} viz={seg.viz} prev={seg.prevViz} />
        {seg.vars && (
          <div style={{ position: "absolute", left: 50, right: 50, bottom: 14, textAlign: "center", fontFamily: theme.mono, fontSize: 34, fontWeight: 700, color: theme.text, background: "rgba(11,11,18,0.8)", border: `2px solid ${theme.accent}`, borderRadius: 16, padding: "8px 16px", opacity: enter(local, 0, 8) }}>
            {seg.vars}
          </div>
        )}
      </div>
      <Caption text={seg.text} f={local} />
      {seg.kind === "code" || seg.kind === "trace" ? <CodePanel lines={episode.code.lines} seg={seg} f={local} /> : <CardPanel seg={seg} f={local} />}
      {flat.map((s) => (
        <Sequence key={s.id} from={s.from} durationInFrames={Math.round((s.durSec + GAP_SEC) * FPS)}>
          <Audio src={staticFile(s.audio)} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
