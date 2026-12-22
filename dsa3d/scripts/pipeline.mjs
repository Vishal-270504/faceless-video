// One video: node scripts/pipeline.mjs <id> [--no-render]
// voice -> check -> typecheck -> render -> QA (length, size, audio) -> frame per segment.
import { spawnSync } from "node:child_process";
import { mkdirSync, readFileSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { checkEpisode } from "./check.mjs";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const id = process.argv[2];
const noRender = process.argv.includes("--no-render");
const python = process.env.DSA_PYTHON || join(root, "..", ".venv", "Scripts", "python.exe");
const sh = (label, cmd, args, opts = {}) => {
  console.log(`\n== ${label}`);
  const r = spawnSync(cmd, args, { cwd: root, stdio: "inherit", shell: true, ...opts });
  if (r.status !== 0) { console.error(`STOP: ${label} failed`); process.exit(1); }
};

sh("voice", `"${python}"`, ["scripts/voice.py", id]);
const problems = checkEpisode(id);
if (problems.length) { problems.forEach((p) => console.log(`FAIL ${p}`)); console.error("STOP: check failed"); process.exit(1); }
console.log("OK check");
if (noRender) process.exit(0);

sh("typecheck", "npx", ["tsc", "--noEmit"]);
mkdirSync(join(root, "out"), { recursive: true });
const out = join(root, "out", `${id}.mp4`);
sh("render", "npx", ["remotion", "render", "src/index.ts", "Episode", `"${out}"`, "--gl=angle", "--concurrency=4"]);

const probe = JSON.parse(spawnSync("ffprobe", ["-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height", "-of", "json", `"${out}"`], { encoding: "utf8", shell: true }).stdout);
const dur = parseFloat(probe.format.duration);
const v = probe.streams.find((s) => s.codec_type === "video");
const a = probe.streams.find((s) => s.codec_type === "audio");
console.log(`duration ${dur.toFixed(1)}s | ${v.width}x${v.height} | audio ${a ? "yes" : "NO"}`);
if (dur < 100 || dur > 122 || v.width !== 1080 || v.height !== 1920 || !a) { console.error("STOP: QA failed"); process.exit(1); }

const ep = JSON.parse(readFileSync(join(root, "src", "generated", "episode.json"), "utf8"));
const qa = join(root, "notes", "qa", id);
mkdirSync(qa, { recursive: true });
for (const sec of ep.sections) for (const g of sec.segments)
  spawnSync("ffmpeg", ["-y", "-v", "error", "-ss", (g.startSec + g.durSec * 0.8).toFixed(2), "-i", `"${out}"`, "-frames:v", "1", "-vf", "scale=540:-1", `"${join(qa, g.id + ".png")}"`], { shell: true });
console.log(`DONE ${id}: out/${id}.mp4, frames in notes/qa/${id}`);
