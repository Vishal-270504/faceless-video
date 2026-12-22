// One look for every 3D DSA Short. Change here, not per scene.
export const theme = {
  bg: "#0b0b12",
  panel: "#13131d",
  panelEdge: "#22222f",
  text: "#f5f5f7",
  grey: "#9a9aab",
  accent: "#3b82f6", // blue: the thing we are looking at
  accentSoft: "rgba(59,130,246,0.18)",
  coral: "#e8704a", // the one moment that matters
  green: "#22c55e", // a result that is final
  sans: "Inter, Arial, sans-serif",
  mono: "'JetBrains Mono', Consolas, monospace",
};

export const FPS = 30;
export const WIDTH = 1080;
export const HEIGHT = 1920;
export const GAP_SEC = 0.25; // must match scripts/voice.py and scripts/check.mjs
export const CANVAS_TOP = 170;
export const CANVAS_H = 740;

export const enter = (frame: number, start: number, dur = 10): number => {
  const t = Math.min(1, Math.max(0, (frame - start) / dur));
  return 1 - Math.pow(1 - t, 3);
};
