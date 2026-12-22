// Checks one episode before any render: node scripts/check.mjs <id>
// Reads src/generated/episode.json (written by voice.py). Exit 1 with one line per problem.
import { readFileSync, existsSync, mkdtempSync } from "node:fs";
import { join, dirname } from "node:path";
import { tmpdir } from "node:os";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const GAP = 0.25; // keep in sync with voice.py and src/theme.ts
// Template: 30 s question and topic, 40-55 s Java line by line, then trace and complexity. Whole video 100-120 s.
const BANDS = { intro: [28, 33], code: [40, 55], trace: [18, 38], complexity: [5, 14], total: [100, 120] };
const MAX_LINES = 13;
const MAX_CHARS = 52;
const MAX_CAPTION = 165;

export function checkEpisode(id) {
  const problems = [];
  const saved = join(root, "timings", `${id}.json`);
  const gen = existsSync(saved) ? saved : join(root, "src", "generated", "episode.json");
  if (!existsSync(gen)) return ["no timings: run voice.py first"];
  const ep = JSON.parse(readFileSync(gen, "utf8"));
  if (ep.id !== id) problems.push(`generated timings are for ${ep.id}, not ${id}; rerun voice.py`);

  const lines = ep.code.lines;
  if (lines.length > MAX_LINES) problems.push(`code has ${lines.length} lines, max ${MAX_LINES}`);
  lines.forEach((l, i) => l.length > MAX_CHARS && problems.push(`code line ${i + 1} is ${l.length} chars, max ${MAX_CHARS}`));

  let total = 0;
  for (const sec of ep.sections) {
    const len = sec.segments.reduce((s, g) => s + g.durSec + GAP, 0);
    total += len;
    const b = BANDS[sec.kind];
    if (b && (len < b[0] || len > b[1])) problems.push(`${sec.kind} is ${len.toFixed(1)}s, must be ${b[0]}-${b[1]}s`);
  }
  if (total - GAP < BANDS.total[0] || total - GAP > BANDS.total[1]) problems.push(`total ${(total - GAP).toFixed(1)}s, must be ${BANDS.total[0]}-${BANDS.total[1]}s`);

  const kinds = ep.sections.map((s) => s.kind).join(",");
  if (kinds !== "intro,code,trace,complexity") problems.push(`sections are ${kinds}, must be intro,code,trace,complexity`);

  // Code section: every line shown and explained, in order.
  const code = ep.sections.find((s) => s.kind === "code");
  if (code) {
    const covered = new Set();
    let prev = 0;
    for (const g of code.segments) {
      if (!g.codeLine || g.codeLine < 1 || g.codeLine > lines.length) { problems.push(`${g.id} codeLine ${g.codeLine} out of range`); continue; }
      if (g.codeLine < prev) problems.push(`${g.id} explains line ${g.codeLine} after ${prev}`);
      prev = g.codeLine;
      for (let n = g.codeLine; n <= (g.showUpTo ?? g.codeLine); n++) covered.add(n);
    }
    for (let n = 1; n <= lines.length; n++) if (!covered.has(n)) problems.push(`code line ${n} is never explained`);
  }
  const trace = ep.sections.find((s) => s.kind === "trace");
  if (trace) for (const g of trace.segments) if (!g.codeLine || !g.vars) problems.push(`${g.id} (trace) needs codeLine and vars`);
  const intro = ep.sections.find((s) => s.kind === "intro");
  if (intro && intro.segments.some((g) => !g.card)) problems.push("every intro segment needs a card");
  const cx = ep.sections.find((s) => s.kind === "complexity");
  if (cx && cx.segments.some((g) => !g.card)) problems.push("every complexity segment needs a card");

  for (const sec of ep.sections)
    for (const g of sec.segments) {
      if (!existsSync(join(root, "public", g.audio))) problems.push(`missing audio ${g.audio}`);
      if (g.text.length > MAX_CAPTION) problems.push(`${g.id} caption ${g.text.length} chars, max ${MAX_CAPTION}`);
      if (/\/\/|[\[\]{}<>]/.test(g.text)) problems.push(`${g.id} narration has code symbols; say them in words`);
    }

  // The Java file must compile and pass its asserts.
  const jf = join(root, "..", "dsa-code", ep.javaFile);
  const out = mkdtempSync(join(tmpdir(), "dsa3d-java-"));
  const c = spawnSync("javac", ["-d", out, jf], { encoding: "utf8", shell: true });
  if (c.status !== 0) problems.push(`javac failed: ${c.stderr.trim().split("\n")[0]}`);
  else {
    const r = spawnSync("java", ["-ea", "-cp", out, ep.javaFile.replace(".java", "")], { encoding: "utf8", shell: true });
    if (r.status !== 0) problems.push(`java asserts failed: ${(r.stderr || r.stdout).trim().split("\n")[0]}`);
  }
  return problems;
}

if (process.argv[1]?.endsWith("check.mjs")) {
  const p = checkEpisode(process.argv[2]);
  p.forEach((x) => console.log(`FAIL ${x}`));
  if (p.length) process.exit(1);
  console.log("OK check");
}
