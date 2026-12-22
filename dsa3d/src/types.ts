// Shape of episodes/<id>.json after scripts/voice.py has added the timings.
export type Color = "blue" | "coral" | "green" | "dim";
export type Cell = number | string;

export type Viz = {
  rows: Cell[][]; // one row = an array; several rows = a grid or a pyramid
  bars?: boolean; // box height follows the number (heights, counts)
  hi?: Record<string, Color>; // "3" for row 0 cell 3, "1,2" for row 1 cell 2, "a0" for aux cell 0
  ptr?: { l: string; c: number; r?: number; col?: Color }[]; // floating arrows over cells
  aux?: { label: string; cells: Cell[] }; // a second small row in front (set, counts, result)
};

export type Card = { head: string; lines: string[]; big?: boolean };

export type Segment = {
  id: string;
  text: string;
  viz?: Viz; // omitted = the scene keeps the previous state
  card?: Card; // intro and complexity: the panel under the scene
  codeLine?: number; // code and trace: the line being explained (1-based)
  showUpTo?: number; // code: lines visible up to here (defaults to codeLine)
  vars?: string; // trace: the live values, one short line
  startSec: number;
  durSec: number;
  audio: string;
};

export type Section = { kind: "intro" | "code" | "trace" | "complexity"; segments: Segment[] };

export type EpisodeData = {
  id: string;
  num: number;
  lc: number;
  name: string;
  pattern: string;
  code: { lines: string[] };
  voice: { name: string; speed: number };
  sections: Section[];
  totalSec: number;
};
