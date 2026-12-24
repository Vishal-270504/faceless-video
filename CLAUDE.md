# Faceless Shorts Factory: instructions for Claude

Read this whole file before doing any video task. It is the only context you need. Do not ask the user for paths, commands or the workflow again.

## GITHUB LAYOUT (user decision Dec 24): push ONLY 4 folders
GitHub (branch main) holds only: `videos/` (final MP4s), `thumbnails/` (PNGs), `metadata/` (all-videos.md: title, description, hashtags, thumbnail prompt), `docs/` (improvements.md, notes), plus the root files `README.md`, `CLAUDE.md`, `.gitignore`. `.gitignore` is an allowlist, so everything else stays local: scripts, sources, `input/`, audio, timings, `output/`, `video-project/`, `dsa3d/`, `.venv`, node_modules. Do not add other folders or un-ignore anything without the user's OK.
- The full repo before the restructure is the branch `archive/full-snapshot-2026-12-24` and the tag `archive-2026-12-24`. NEVER delete, rewrite or force-push them.
- After rendering a video: copy the MP4 to `videos/<name>.mp4`, the thumbnail to `thumbnails/`, add the entry to `metadata/all-videos.md`, then `git add --ignore-removal videos thumbnails` and `git add metadata docs` (NEVER a plain `git add videos`/`-A`/`commit -a`: older videos are deleted from the local disk on purpose and would be staged as deletions) and push (push command is in the push-workaround memory: gh credential helper, `-c http.postBuffer=1048576000`). Old paths `output/video/` are local scratch only. After a push, delete the local media as before.

## Standing process (user decision Dec 24): push to main, then delete local media
When a video or batch is finished and QA has passed, do this without asking:
1. Copy MP4s to `videos/`, thumbnails to `thumbnails/`, add the entries to `metadata/all-videos.md`, log in `docs/improvements.md`.
2. Commit (staging rule above) and push to `origin main`.
3. Confirm `origin/main` is at the new commit. Only then delete local media: the pushed MP4s and thumbnails, `dsa3d/out`, `react3d/out`, `public/audio`, `notes/qa`, `output/` media, push logs.
- NEVER delete sources (scripts, episodes, timings, `dsa-code/`, narration): they are not on GitHub, so deleting them is permanent. If the push fails, delete nothing and report it.
- A video that failed QA is not pushed or deleted; say which one and why.

## Visual and teaching standard (user decision Dec 25): every NEW video, all series
Goal: hold the viewer and teach better. Render time is not a constraint. Older videos are NEVER re-rendered. Where this differs from the older look or script rules below, this wins.

Visuals (middle ground: still Remotion + three.js, not photo-real):
- Each video gets its own real-object scene that fits the idea (lockers for a hash map, plates for a stack, train cars for a linked list). No two videos share the same scene idea.
- Soft shadows, a floor the objects stand on, matte or slightly glossy materials.
- Objects lift, travel in arcs and settle with a small bounce. Something on screen changes every 2-4 s.
- Camera moves in for the key moment and pulls back for the overview.
- Use the whole frame: no empty lower third, no overlapping or clipped labels.
- Quiet sound effects on swaps, matches and the answer; very soft music only if a licence-free file is in `assets/music/`. Voice stays clearly on top.
- Left out on purpose: photo-realism/Blender, heavy background blur, particle effects. Clarity beats decoration.

Teaching:
- First 2 s: a moving scene plus the question, topic or surprising result as large text. No greeting.
- Default, most videos: explain the topic, then the code, directly. No broken version first. Only a minority (about 2 in 10), where it really helps, show the slow or broken way and then the fix. This also replaces "show the broken version" and "broken approach" in the older script rules below. Vary the shape from video to video.
- Once per video, ask the viewer to predict the next step, pause about 1 s, then reveal.
- Define each new term when it first appears; end with one takeaway rule and one question.
- Existing length and section bands (`check.mjs`) still apply.

Quality gate: apply the previous batch's notes in `docs/improvements.md`; check several frames per segment (not one), and transcribe the narration with faster-whisper to catch mispronounced words.
- The user chose to skip a sample video (Dec 25): build what the engine lacks and go straight to the batch.

## DSA from episode 91 (user decision Dec 25): second repo, batches of 10
- DSA 91+ goes to the private repo `Vishal-270504/dsa-shorts`, cloned at `C:\Users\Visha\OneDrive\Desktop\dsa-shorts` (`videos/`, `metadata/batch-NN.md`, `docs/`). Push 5 videos per commit. faceless-video takes no more DSA videos.
- List: `dsa-shorts/docs/dsa-roadmap.md` (60 videos, 10 per batch). Never redo a topic.
- The standing process (push, confirm, delete local media, never delete sources) applies there too.

## DEFAULT RENDERER FROM DEC 24 (user decision): 3D
Every NEW video in this repo, in any series, is built with Remotion + three.js (React code, 3D scenes, per-segment Kokoro voice), like the DSA 3D Shorts (`dsa3d/`, see "DSA 3D series"). HyperFrames (below) is legacy: use it only to fix or re-render an existing video. React basics 11-20 use a sibling project `react3d/` built from `dsa3d/`. Older videos are not re-rendered.

## What this project does
Turns a short script into a finished faceless YouTube Short (1080x1920, 60-90 s target, never over 180 s) entirely on this PC, free:
script -> narration (Kokoro TTS, local) -> word timings (faster-whisper, local) -> visuals (HyperFrames HTML, one per beat) + word-synced captions -> MP4.

Repo: https://github.com/Vishal-270504/faceless-video (public). This folder is its clone.
Topic source (outside the repo, the user's file): `C:\Users\Visha\OneDrive\Desktop\video-topics-brief.md`. Use it to pick the next topic. Do not push it.

## Folder map
- `CLAUDE.md` - these instructions.
- `.claude/agents/` - agents for each pipeline step (see Agents).
- `scripts/make_voice.py` - script -> `output/audio/<name>.wav` + `output/timings/<name>.json`.
- `scripts/beat_times.py` - prints each script beat's start and end time from the timings.
- `scripts/build_short.py` - builds `video-project/<name>/index.html` (captions + audio + visuals.html).
- `input/<name>.txt` - the narration script (committed).
- `output/audio/`, `output/timings/`, `output/video/` - committed artifacts for each video.
- `video-project/<name>/` - `index.html` (generated), `visuals.html` (hand-written, committed). `assets/` and `renders/` are generated and not committed.
- `metadata/all-videos.md` - title, description and thumbnail prompt for every video, one entry per video (committed). Add a new entry for each new video.
- `assets/music/`, `assets/broll/` - optional user-supplied files. Empty now.
- `.venv/` - local Python env. Not committed.

## Environment (already installed on this PC)
- Windows 11. Shell: PowerShell or Git Bash. Use the venv Python explicitly: `./.venv/Scripts/python.exe` (Bash) or `.venv\Scripts\python.exe` (PowerShell).
- Node 22+, FFmpeg, Python 3.12, git (HTTPS push to the repo).
- HyperFrames plugin is installed (`hyperframes@hyperframes`). CLI is always run as `npx --yes hyperframes@0.9.26 <cmd>`.
- If `.venv` is missing: `python -m venv .venv` then `.venv\Scripts\python -m pip install torch --index-url https://download.pytorch.org/whl/cpu kokoro soundfile faster-whisper numpy`. First run downloads Kokoro (~330 MB) and Whisper `base.en` (~150 MB) once.

## Improvement loop (read first, every video)
- Read `docs/improvements.md` before writing any script or visual. Apply every open item.
- After each video: read its contact sheet, add 2-3 concrete items to the log, update the open items.
- Each video must be better than the last in story, explanation and visuals. If nothing improved, say why in the log.
- Mechanical steps run in one command: `.venv\Scripts\python scripts\pipeline.py <name>` (narration, beat times, build, lint, render, copy, QA). It needs `input/<name>.txt` and `video-project/<name>/visuals.html` first.

## Full workflow for one video (`<name>` = kebab-case slug, e.g. `ux-5-states`)
1. **Pick the topic** from the brief (the next one whose status is not Recorded/Uploaded). Skip topics already in the status list below.
2. **Write the script** `input/<name>.txt` following the Script rules below.
3. **Narration:** `./.venv/Scripts/python.exe scripts/make_voice.py input/<name>.txt`
   - Must print `OK`. If `TOO LONG` or the word count is off, shorten the script and rerun.
   - Output words count may differ from the script by 1-2 (Whisper). That is fine.
4. **Beat times:** `./.venv/Scripts/python.exe scripts/beat_times.py <name>`
   - Prints `index | start | end | first words` for each beat (beats are blank-line separated paragraphs in the script).
   - Use these times in visuals.html. Do not guess times.
5. **Visuals:** write `video-project/<name>/visuals.html` (rules below). Create the folder first if needed.
6. **Build:** `./.venv/Scripts/python.exe scripts/build_short.py <name>` (no title card by default).
   - It copies the WAV into `video-project/<name>/assets/` and writes `index.html`.
7. **Lint:** `cd video-project/<name> && npx --yes hyperframes@0.9.26 lint`. Must show `0 error(s)`. Warnings about nested structure are accepted. Any error: fix and rebuild.
8. **Render:** in the same folder, `npx --yes hyperframes@0.9.26 render` (about 2-6 min). The MP4 goes to `video-project/<name>/renders/`.
9. **Publish locally:** copy the newest `renders/*.mp4` to `output/video/<name>.mp4`, then delete `video-project/<name>/renders/`.
10. **Check the result:** use ffmpeg to pull one frame per beat (`ffmpeg -ss <mid-beat> -i output/video/<name>.mp4 -frames:v 1 -vf scale=360:-1 <png>`). Put them in a contact sheet with `hstack`, read it, and confirm each visual matches its beat and captions are readable. Fix and re-render if not. Check that the video has an audio stream with ffprobe.
11. **Metadata:** add an entry to `metadata/all-videos.md` (format below).
12. **Commit, push to main, then delete local media** without asking (see "Standing process").

## Script rules
- Length: 60-90 s (150-230 spoken words, about 2.6 words per second; the DSA series measured about 3, see its section). YouTube Shorts accept up to 3 minutes, so the hard cap is 180 s. The script must print OK. The DSA series is the exception: 100-120 s, 265-310 words (see "DSA series" below).
- Quality gaps and the fixes for each are in `docs/improvements.md` under "Quality gaps (Dec 16)". Read that section before every batch.
- Each beat is one idea with its visual. Long videos need more points, not padding: add a point, example or check rather than repeating the hook.
- Plain text in `input/<name>.txt`. No headings, no stage directions, no emojis, no brackets.
- Beats are separated by one blank line. Aim for 8-12 beats: hook, points (4-8), takeaway, question.
- Structure: hook (name the viewer's problem) -> idea (one sentence) -> points (one fix or example per beat, each starting with a short label like "Errors:") -> takeaway (the rule to remember) -> question (invite a comment).
- Simple words. Explain a technical term in a few words the first time, or drop it. One code name is fine; no code walkthroughs.
- One idea per video. Show the broken version before the fix.
- Cover everything the viewer needs for the topic, not just a teaser. The brief's "Broken version" and "Fix" lists are the checklist.

## Visuals rules (`video-project/<name>/visuals.html`)
This file is inserted into the composition. Format:
```
<style> ...CSS... </style>
<markup: the visual divs, no <html> or <body> tags>
<script> ...GSAP timeline calls on the existing `tl`... </script>
```
### Visual style (taste updated 2026-11-28, from the 8 reference videos in Downloads; applies to every video from now on)
- ANIMATION ONLY. No human, face, talking head, webcam or stock footage in any video. Take the content from references, never their presenters.
- Vertical 1080x1920, full-bleed background. One look per video: dark (`#0b0b12`) with a cool blue accent, or light (`#f4f4f1`) with one accent. Do not alternate dark/light scenes in one video.
- Hero visual: an animated real UI card (browser window, checklist, toggles, cookie banner, terminal, file tree), or an isometric 3D block stack that builds as the narrator speaks. Each beat changes the visual every 2-4 s; objects enter with a stagger, slide or zoom.
- Captions are the headline: a big bold line at the bottom of each beat (captions at `top:1080px` by the build), with the key word(s) inside a solid accent box (blue `#3b82f6`, coral `#e8704a` for one bad value per video).
- Persistent top chip row or progress marker (e.g. "Step 3 / 5", a status chip) on every video. Numbered points use "Rule 1", "Step 2" labels in the chip.
- Hook in the first 2 s: large bold text over the first visual. Takeaway beat: a single stat or rule, big.
- Transitions: slide or zoom between scenes. No plain fades.

### Visual style (older reference, superseded for layout, kept for the type rules)
- Scene by scene, each beat is one full-frame scene. Light scenes hold physical or product-like objects; dark scenes hold code, terminals and app UI.
- Headline on top: sentence case, regular grey words with one or two bold white words that carry the point (e.g. "Claude wrote **335** lines"). Put a thin blue selection box (`outline:2px solid #3b82f6` with light blue fill) around the bold word, like a text selection.
- Ordinal kicker per point beat: "Number one," "Number two," "Number three." Use it for the points beat; the hook and the takeaway get no number.
- Big stat numbers: the number in very large bold (900) white, with a small grey unit under or after it ("335 lines"). Count the number up on the beat; no count-ups on text-only beats.
- Show real UI as the main visual: code panels with line numbers (scroll them, fade the edges), a terminal panel that types a prompt, a calendar, a file tree, a repo header ("owner/repo"). Use real labels from the script.
- Accent: one coral/orange (`#e8704a`) badge or highlight per video for the key item (the tool name, the bad value, the answer). Everything else stays grey or white.
- Transitions: a horizontal wipe or slide between scenes, or a slow pan across a wall of blurred file names. Do not use fades alone.
- Do not copy the reference's artwork or brand logos. Only the layout, pacing and type treatment.
- Units: the reference is 720x1280; this build is 1080x1920. Scale the sizes above by 1.5 (headline about 66-72 px, stat numbers about 240-300 px, highlight box padding about 12 px). Keep text at least 24 px.

- Every beat gets a visual that shows it. No text-only videos. Visuals show the real UI or diagram of the topic, not decorative art.
- Keep one consistent look per video (same accent, same type, same grid). The older central-card layout is replaced by the scene style above: headline at top (about `top:200px`), scene content centred between `top:330px` and `top:1000px`, and a 5-segment progress bar at `top:292px` only on videos with numbered points.
- Visual area: keep all visuals between `top` 168 and 1000 px. Captions are placed by the build at `top:1080px`, two to three lines. Nothing important under 1330 px.
- Fonts: only bundled ones resolve by name: **Inter** (weights 400, 700, 900 only). Do not use 800, Arial, Helvetica or other system fonts without `@font-face`.
- Timing: each timed element has `class="clip"`, `data-start` and `data-duration` (seconds). Set times from `beat_times.py`. Land end states slightly before the end. Never exceed the video length (last beat end + 0.6 s); lint warns otherwise.
- Animation: use GSAP on the existing `tl` with absolute times, e.g. `tl.from("#x", {opacity:0, y:20, duration:0.4, ease:"power3.out"}, 12.3);`. Use eases like `power2.out`, `power3.out`, `back.out(2)` sparingly. Use `repeat` only with a finite number (never `-1`).
- No `Date.now()`, no `Math.random()`, no network fetches, no timers.
- Use `opacity` on `.clip` elements; do not tween `display`/`visibility`. Use `scale`/`y`/`x` for motion on children.
- No emojis, no clip-art, no gradient text, no glow blobs, no stock-looking icons. Checkmarks and close marks are drawn with CSS borders.
- Keep it simple and specific: real UI states, real labels, real button text from the script.

## Quality bar
- Each beat is readable on a phone at arm's length. Text in visuals is at least 22 px at 1080 width.
- The viewer should understand the topic from the visuals even muted (captions cover the words).
- Before calling a video done: lint 0 errors, render complete, contact sheet checked, audio present.

## Metadata (`metadata/all-videos.md`)
Write this for every finished video, as one entry in `metadata/all-videos.md`:
```
# <Title>
**Title:** <max 60 characters, plain, no clickbait lies>

**Description:**
<2-3 sentences: the problem and what the viewer learns.>

#hashtag #hashtag #shorts

**Thumbnail prompt for ChatGPT:**
> Vertical 9:16 image, 1080x1920. <background>. <main text, exact, in quotes>. <one central illustration of the topic>. Flat design, high contrast, lots of negative space. No people, no logos, no real brand names, no emojis.
```
Tell the user the thumbnail text may be misspelt by ChatGPT.

## Local cleanup (after commit and push)
See "Standing process" at the top: delete rendered media only, never sources.

## Git rules
- Commit and push to main after a batch is complete, without asking (see "Standing process").
- Commit identity is the user's git config (already set). Commit messages end with the attribution line the user's session specifies (Co-Authored-By for Claude).
- Repo is public: do not commit secrets, the topics brief, or anything personal.
- Do not commit `.venv`, `renders/`, `video-project/*/assets/`, `node_modules/` (all in `.gitignore`).

## Agents (`.claude/agents/`)
Run in this order. The main session coordinates; agents do the step.
- `script-writer` - writes `input/<name>.txt`.
- `voice-producer` - runs `make_voice.py` and `beat_times.py`.
- `visual-builder` - writes `visuals.html` from the beat times and the rules above.
- `video-builder` - runs `build_short.py`, lint, render, and copies the MP4 to `output/video/`.

The main session still does the visual QA (contact sheet) and metadata.

## Token-saving rules
- Do not read generated files (WAV, timings JSON, MP4, large HTML). Use one-line script output and ffmpeg frame extracts.
- Do not re-read a file you just wrote. Edit it in place.
- One render per video unless something broke. Lint first.
- Use the scripts for captions and timing. Write HTML only for visuals.

## Known gotchas (already solved; do not rediscover)
- Renderer needs the narration `<audio id="narration">` with a file inside the project. `build_short.py` handles it; a missing id = silent video.
- Whisper can split or merge a word, so word counts may differ by 1-2. `beat_times.py` aligns them.
- faster-whisper must get a numpy array (not a file path) because of a PyAV version clash. `make_voice.py` already does this.
- Do not use Arial/Helvetica/Impact; use bundled Inter.
- The HyperFrames plugin marketplace needed `git -C <plugins/marketplaces/hyperframes> lfs pull` on this PC; already done.
- `build_short.py` output is 1080x1920; the sample `sample-hello` has no visuals and its audio was silent in an early render (its repo copy still has that bug).

## Video status (completed = video rendered in output/video; metadata written when asked)
- 1 `ux-5-states` - The 5 UX states every app needs. Rendered. Metadata in `metadata/all-videos.md`.
- 2 `ux-details` - 5 small UX details that make an app feel professional. Rendered. Metadata in `metadata/all-videos.md`.
- 3 `cors-failed-to-fetch` - "Failed to fetch" is probably CORS. Rendered. Metadata in `metadata/all-videos.md`.
- 4 `react-typing-lag` - Why your React app gets slow when you type. Rendered. Metadata in `metadata/all-videos.md`.
- 5 `dark-mode-react` - Dark mode in React in 5 minutes (done right). Rendered. Metadata in `metadata/all-videos.md`.
- 6 `idor-notes-app` - API leaks other users' data (IDOR). Rendered. Metadata in `metadata/all-videos.md`.
- 7 `cache-invalidation` - Why your API returns old data. Rendered. Metadata in `metadata/all-videos.md`.
- 8 `clean-architecture-aspnet` - Clean architecture in ASP.NET Core. Rendered. Metadata in `metadata/all-videos.md`.
All eight topics on the brief have a rendered video and an entry in metadata/all-videos.md.
- 9 `api-pagination` - Pagination in a Notes API (user's older video, rebuilt). Rendered. Metadata in `metadata/all-videos.md`.
- 10 `api-validation` - Validation in a Notes API (user's older video, rebuilt). Rendered. Metadata in `metadata/all-videos.md`.
- 11 `api-rate-limiting` - Rate limiting in an API (user's older video, rebuilt). Rendered. Metadata in `metadata/all-videos.md`.
- 12 `api-error-handling` - Error handling in an API (user's older video, rebuilt). Rendered. Metadata in `metadata/all-videos.md`.
- 13 `auth-authentication` - Authentication: how your API knows who you are. Rendered. Metadata in `metadata/all-videos.md`.
- 14 `auth-authorization` - Logged in is not enough: check the owner. Rendered. Metadata in `metadata/all-videos.md`.
- 15 `db-indexes` - Why your query is slow (add an index). Rendered. Metadata in `metadata/all-videos.md`.
- 16 `aspnet-controller-service-repo` - Controller, service, repository in ASP.NET Core. Rendered. Metadata in `metadata/all-videos.md`.
- 17 `api-never-trust-client` - Never trust the client: decide on the server. Rendered. Metadata in `metadata/all-videos.md`.
- 18 `api-cache-per-user` - Cache a notes list for 60 seconds (MISS vs HIT). Rendered. Metadata in `metadata/all-videos.md`.
- 19 `ux-tap-targets` - Your buttons are too small to tap. Rendered. Metadata in `metadata/all-videos.md`.
- 20 `ux-hover-only-actions` - Hover-only buttons vanish on phones. Rendered. Metadata in `metadata/all-videos.md`.
- 21 `ux-thumb-zone` - Put your main button where the thumb rests. Rendered. Metadata in `metadata/all-videos.md`.
- 22 `ux-button-labels` - Stop using OK and Cancel: name the action. Rendered. Metadata in `metadata/all-videos.md`.
- 23 `ux-one-primary-button` - One loud button per screen. Rendered. Metadata in `metadata/all-videos.md`.
- 24 `ux-contrast` - Light grey text is invisible in sunlight. Rendered. Metadata in `metadata/all-videos.md`.
- 25 `ux-autosave-notes` - Never make users save their notes by hand. Rendered. Metadata in `metadata/all-videos.md`.
- 26 `ux-optimistic-update` - Like feels slow? Update before the server. Rendered. Metadata in `metadata/all-videos.md`.
- 27 `ux-search-as-you-type` - Why your search sends 10 requests. Rendered. Metadata in `metadata/all-videos.md`.
- 28 `ux-focus-after-dialog` - Close a dialog without losing your place. Rendered. Metadata in `metadata/all-videos.md`.
- 29 `fe-what-is-dom` - What is the DOM? (beginner). Rendered. Metadata in `metadata/all-videos.md`.
- 30 `fe-css-box-model` - Why your box is bigger than you set (beginner). Rendered. Metadata in `metadata/all-videos.md`.
- 31 `fe-flexbox-center` - Center anything in CSS with flexbox (beginner). Rendered. Metadata in `metadata/all-videos.md`.
- 32 `fe-async-await` - Why your data says undefined (intermediate). Rendered. Metadata in `metadata/all-videos.md`.
- 33 `fe-closures` - JavaScript closures in 60 seconds (intermediate). Rendered. Metadata in `metadata/all-videos.md`.
- 34 `fe-css-grid` - Build a page layout with CSS Grid (intermediate). Rendered. Metadata in `metadata/all-videos.md`.
- 35 `fe-react-keys` - The React key bug that shows the wrong row (intermediate). Rendered. Metadata in `metadata/all-videos.md`.
- 36 `fe-useeffect-cleanup` - Stop the leak: useEffect cleanup (advanced). Rendered. Metadata in `metadata/all-videos.md`.
- 37 `fe-web-workers` - Stop your page freezing with Web Workers (advanced). Rendered. Metadata in `metadata/all-videos.md`.
- 38 `fe-lazy-images` - Why your page loads 40 images before scroll (advanced). Rendered. Metadata in `metadata/all-videos.md`.
- 79 `github-repos-for-developers` - 4 GitHub repos every developer should know (65 s). Rendered (new scene style, 60-90 s). Metadata in `metadata/all-videos.md`.
- 80 `ai-ml-explained` - AI vs machine learning vs deep learning (67 s). Rendered (new scene style). Metadata in `metadata/all-videos.md`.
- 81 `ai-models-explained` - What is an AI model? Weights explained (65 s). Rendered (new scene style). Metadata in `metadata/all-videos.md`.
- 82 `typescript-vs-javascript` - TypeScript vs JavaScript: when to switch (69 s). Rendered (new scene style). Metadata in `metadata/all-videos.md`.
- 83 `ui-vs-ux` - UI vs UX: what is the difference? (63 s). Rendered (new scene style). Metadata in `metadata/all-videos.md`.
- 84 `ai-code-explain-it` - Can you explain the code AI wrote? (72 s). Rendered (animation-only taste). Metadata in `metadata/all-videos.md`.
- 85 `claude-code-plugin-picks` - Stop installing 25 Claude Code plugins (64 s). Rendered. Metadata in `metadata/all-videos.md`.
- 86 `ai-website-look-generic` - Why your AI website looks generic (63 s). Rendered. Metadata in `metadata/all-videos.md`.
- 87 `hicks-law-too-many-options` - Hick's Law: too many buttons kill apps (61 s). Rendered. Metadata in `metadata/all-videos.md`.
- 88 `app-launch-legal-checklist` - App launch legal checklist for AI apps (61 s). Rendered. Metadata in `metadata/all-videos.md`.
- 89 `ai-agent-keeps-going` - Why your AI agent stops halfway (64 s). Rendered. Metadata in `metadata/all-videos.md`.
- 90 `app-idea-to-store-steps` - From app idea to app store, step by step (61 s). Rendered. Metadata in `metadata/all-videos.md`.
- 91 `mobile-tab-bar-rules` - Mobile tab bar: 5 rules people expect (65 s). Rendered. Metadata in `metadata/all-videos.md`.
- 92 `claude-code-skills-to-try` - Four Claude Code skills to try (73 s). Rendered. Source: YouTube Short captions. Metadata in `metadata/all-videos.md`.
- 93 `ai-repos-to-learn-2027` - Five AI repos to learn from in 2027 (68 s). Rendered. Source: YouTube Short captions. Metadata in `metadata/all-videos.md`.
- 94 `repomix-pack-repo-for-ai` - Pack your repo into one file for Claude (69 s). Rendered, GitHub page shown. Metadata in `metadata/all-videos.md`.
- 95 `k6-load-test-api` - Load test your API before launch day (76 s). Rendered, GitHub page shown. Metadata in `metadata/all-videos.md`.
- 96 `dive-docker-image-size` - Why your Docker image is so big (74 s). Rendered, GitHub page shown. Metadata in `metadata/all-videos.md`.
- 97 `duckdb-sql-on-csv` - Run SQL on a CSV file, no server needed (69 s). Rendered, GitHub page shown. Metadata in `metadata/all-videos.md`.
- 98 `mermaid-plan-as-text` - Draw your plan as text, GitHub shows it (73 s). Rendered, GitHub page shown. Metadata in `metadata/all-videos.md`.
- 99 `ccusage-claude-token-cost` - See what your Claude Code tokens cost (70 s). Rendered, GitHub page shown. Metadata in `metadata/all-videos.md`.
- DSA series (up to 120 s each, LeetCode pattern, Java and Python, animated visuals). Code verified in `dsa-code/`. Narration and visuals in `input/dsa-*.txt` and `video-project/dsa-*/`.
  - DSA 01 `dsa-01-two-pointers` (LeetCode 167), 02 `dsa-02-sliding-window` (3), 03 `dsa-03-prefix-sum` (303), 04 `dsa-04-hash-map` (1), 05 `dsa-05-stack` (20), 06 `dsa-06-binary-search` (704), 07 `dsa-07-fast-slow-pointers` (141), 08 `dsa-08-bfs` (102), 09 `dsa-09-backtracking` (78), 10 `dsa-10-merge-intervals` (56). All rendered to `output/video/`. Metadata in `metadata/all-videos.md`.
  - DSA 11 `dsa-11-heap-kth-largest` (215), 12 `dsa-12-monotonic-stack` (739), 13 `dsa-13-tree-depth` (104), 14 `dsa-14-grid-islands` (200), 15 `dsa-15-dp-climbing-stairs` (70), 16 `dsa-16-dp-coin-change` (322), 17 `dsa-17-reverse-linked-list` (206), 18 `dsa-18-greedy-jump-game` (55), 19 `dsa-19-bit-xor-single-number` (136), 20 `dsa-20-binary-search-answer` (875). All rendered to `output/video/` (batch 2, Dec 5). Metadata in `metadata/all-videos.md`.
  - DSA 21-30 (batch 3, Dec 10): sliding window max, trapping rain water, LCS, number of provinces, course schedule, network delay, trie, Kadane, LCA, LRU cache. Code in `dsa-code/`. Metadata in `metadata/all-videos.md`.
  - DSA 31-50 (batch 4, Dec 16-17): all 20 rendered (1080x1920, 101-118 s). Log in `docs/improvements.md` under "DSA batch 4". New patterns, not in 01-30. Topics and LeetCode numbers are in the "DSA series" section below. Code in `dsa-code/31_*.py` and `dsa-code/Q31*.java`.
  - DSA 51-60 (Dec 22, 3D template, `dsa3d/`): see "DSA 3D series" below.
  - React basics 01-10 (Dec 18, 100-114 s each, 1080x1920 with audio): 01 `react-basics-01-components-jsx`, 02 `react-basics-02-props`, 03 `react-basics-03-usestate`, 04 `react-basics-04-events-inputs`, 05 `react-basics-05-show-hide`, 06 `react-basics-06-lists-keys`, 07 `react-basics-07-useeffect`, 08 `react-basics-08-share-state`, 09 `react-basics-09-fetch-states`, 10 `react-basics-10-todo-app`. Rendered to `output/video/` (not committed yet). Metadata in `metadata/all-videos.md` under "React basics". Series log in `docs/improvements.md`.

## DSA series (up to 120 s, code on screen, for early graduates)
- Length: narration 100-118 s. Measured Dec 16: 347 words took 115.2 s, so the speaking rate is about 3 words per second. Aim for 300-350 words. Hard cap 120 s: make_voice must print OK and the render must be 95-120 s (ffprobe).
- Audience: early graduates preparing for placement interviews. Plain words. Define each new term in the sentence where it first appears.
- Beat order: hook (the viewer's moment) -> problem (LeetCode number, the input) -> broken approach with its cost -> clue -> the fix -> code (the core loop only, 6-8 lines) -> a worked example -> complexity with one reason -> takeaway rule -> question.
- Code: every video has a Python and a Java solution in `dsa-code/` (same logic, both checked by `assert`). The visuals show the core loop as code cards, and the narration names the same function and variable names.
- Visuals: state the viewer must remember is drawn as a changing box, bar or table (window, stack, deque, table cells), with the coral accent on the moment that matters.
- Quality checks before upload: one full-size frame per code scene, the takeaway card held 3 s, render length 95-120 s.
- From DSA 51 on use the "DSA 3D series" section instead of this workflow. Old workflow (DSA 01-50): write `input/dsa-NN-<slug>.txt` (9 beats, blank-line separated), `dsa-code/NN_<name>.py` and `dsa-code/QNN<Name>.java` (both run with asserts), then `make_voice.py` on the script, then add the video's entry to `scripts/dsa_specs.py` (headlines, code lines, walkthrough steps), then `scripts/dsa_visuals.py <name>` writes `visuals.html` from the beat times. Do not hand-write DSA visuals. Then build, lint, render, copy, QA (`pipeline.py` does not re-run this step, so run them in order).
- Code on screen: the Python card shows the core loop first, then the Java card. Line length max 58 characters, 13 lines per card (15 for the longest snippets).
- Topic list for batch 4 (LeetCode): 121 buy and sell stock, 238 product except self, 128 longest consecutive, 347 top K frequent, 560 subarray sum K, 54 spiral matrix, 33 rotated search, 75 sort colors, 435 non-overlapping intervals, 134 gas station, 62 unique paths, 198 house robber, 300 LIS, 139 word break, 994 rotting oranges, 79 word search, 46 permutations, 5 longest palindrome, 21 merge two sorted lists, 98 validate BST.

## Animation tools: Manim and React (Remotion), added Dec 5
HyperFrames (HTML + GSAP on `tl`) stays the builder: narration, captions, the final MP4. Two extra clip sources can feed it. Both render MP4s at 1080x1920 that play muted.
- **Manim** (MIT, installed in `.venv`): best for diagrams that move (arrays, trees, graphs, DP tables). Scenes live in `manim-lib/`. Render from that folder: `..\.venv\Scripts\python.exe -m manim -ql --format mp4 <file>.py <Scene>`. Set the 1080x1920 size inside the file (see `manim-lib/array_swap.py`). Use the `Inter` font.
- **React / Remotion** (`react-video/`, npm packages installed): best for React-style scenes where springs and per-frame logic matter. Scenes in `react-video/src/`. Render: `npx remotion render src/index.ts Scene out/<name>.mp4`. Set `durationInFrames` to the narration length x 30 fps. Remotion's own license decides whether a paid license is needed for your use; check it before a commercial release.
- **Use a clip** (verified Dec 5 with a Remotion MP4 in a HyperFrames render): copy the MP4 to `video-project/<name>/assets/`, then in `visuals.html`: `<video class="clip" src="assets/<file>.mp4" muted playsinline data-start="<s>" data-duration="<d>" data-track-index="0" style="position:absolute;left:0;top:0;width:1080px;height:1920px;"></video>`. Use `data-track-index="0"` so it stays behind the captions. Scene timing still comes from `beat_times.py`.
- Default stays `visuals.html` (GSAP). Reach for Manim or Remotion only when a beat needs what GSAP can't do easily.
- shortcut: `build_short.py` copies only the WAV and `bg.mp4`, so clip files are copied by hand. Upgrade to a clips copy in `build_short.py` once two videos use clips.

## React basics series (10 Shorts, Dec 18, about 2 minutes each)
For beginners: components, props, useState, events and inputs, show or hide, lists and keys, useEffect, sharing state, fetching data, a to-do app. Each short combines 3 topics. JavaScript and JSX code on screen, like the DSA series.
- Length: 9 beats (one per narration paragraph), 300-330 words, narration 100-115 s. Measured rate about 2.9 words per second. Render must be 95-120 s (qa.py reports it).
- Code: a code card holds at most 10 lines and 50 characters a line (build fails otherwise). Before a batch, compile and render the complete snippets once (esbuild and react-dom/server, one-off check, not committed) and confirm the first screen matches the narration.
- Visuals are generated, not hand-written: beats live in `scripts/react_specs.py` (kinds code, tree, ui, big, take, q), and `scripts/react_visuals.py <name>` writes `visuals.html` from the beat times. Highlighted phrases use nowrap.
- Workflow: `input/react-basics-NN-<slug>.txt` (9 blank-line separated beats) -> `make_voice.py` -> add the spec -> `react_visuals.py <name>` -> `build_short.py <name>` -> lint -> render -> copy to `output/video/` -> `qa.py`. Run these in order; `pipeline.py` re-runs `make_voice`, which is slower and would re-time the visuals.

## React basics continuation (11-20, started Dec 24; applies ONLY to the React basics series)
Same pipeline, look and length as React basics 01-10 (HyperFrames, `scripts/react_specs.py` + `react_visuals.py`, 100-120 s, 1080x1920, voice af_heart). These rules are new and apply to 11-20; they replace "each short combines 3 topics" for this set:
- Audience: students and beginners. Plain words, define every term where it first appears, one clear takeaway per Short, useful for projects and interviews.
- Shape per Short is chosen by the topic: (a) a real topic with React/JavaScript code on screen when code helps; (b) a topic with no code when a picture explains it better (for example props vs state as a diagram); (c) a topic that is too small gets 2-3 related ideas combined; (d) a COMPARISON (A vs B: when to use which, same example written both ways) when two things confuse beginners. Do not pad: add a second idea or a comparison instead.
- Never repeat a topic from 01-10 (components and JSX, props, useState, events and inputs, show or hide, lists and keys, useEffect basics, sharing state, fetching data and states, to-do app) or from each other. Check `metadata/all-videos.md` ("React basics" headings) before writing.
- Code on screen: only snippets that were compiled and run once (esbuild + react-dom/server one-off check like 01-10), at most 10 lines and 50 characters a line. Narration names the same variables as the code.
- Every Short ends with a takeaway rule and one question to the viewer. The hook states the beginner's real problem in the first 2 seconds.
- Topics for 11-20 (agent may reorder, keep all distinct): 11 Vite project setup and folder structure (CRA vs Vite, where files go), 12 children prop and composition (plus fragments), 13 useRef vs useState (focus an input, keep a value without re-render), 14 forms: controlled vs uncontrolled inputs and onSubmit, 15 derived state: do not store what you can compute, 16 useEffect pitfalls: dependency array, infinite loops, cleanup, 17 useContext vs prop drilling, 18 useReducer vs useState, 19 custom hooks (useLocalStorage), 20 React Router basics (routes, Link, params).
- Files: `input/react-basics-NN-<slug>.txt`, spec in `react_specs.py`, outputs `output/video/react-basics-NN-<slug>.mp4`; metadata entries under the "React basics" headings; log in `docs/improvements.md`. Commit and push in chunks, then delete local media.

## React 3D series (react3d/, React basics 11-20, started Dec 24)
Built from `dsa3d/` (same Remotion + three.js engine, 1080x1920, 30 fps, per-segment Kokoro `af_heart`). It shows React ideas as blocks. Code in the lower panel is JavaScript/JSX.
- Sections and bands (seconds, enforced by `react3d/scripts/check.mjs`): hook 20-32 (the beginner's problem, in the first 2 s), explain 38-62 (3D scene plus code line by line), example 14-38 (worked example or A-vs-B comparison), wrap 8-20 (takeaway rule + one question, two segments). Total 100-120 s.
- Limits: code snippet at most 10 lines and 50 characters a line; caption at most 175 characters; no code symbols in narration (say them in words). Every snippet must be compiled and run once in a scratch folder (esbuild + react-dom/server, react-router for 20).
- Viz (block mode): `blocks` (id, label, val, x, z, col blue/coral/green/dim, shape box/flat/cube; same id in the next state = it moves/recolours, a changed `val` pops), `links` (arrows, `flow` = a coral cube travels a to b), `plats` (labelled platforms for A vs B groups). Parent at the back (z negative), children in front, about 2.6 apart. The old array viz still works. Lower panel: a card (`card`) or the current code snippet (`code`, `codeLine` highlights the line being explained); a segment without either keeps the last one.
- Files: `react3d/scripts/ep_NN.py` (helpers in `epgen.py`: B, L, PL, V, K, C, Ep.S) writes `episodes/<id>.json`; `scripts/voice.py <id> [--no-gen]` voices each segment into `public/audio/` and writes `timings/<id>.json`; `node scripts/pipeline.mjs <id>` = voice, check, typecheck, render, QA, one frame per segment in `notes/qa/<id>/`. Set `REACT_PYTHON` to the main checkout's `.venv/Scripts/python.exe` when working in a worktree. Run `npm install` once in `react3d/`. Never run two pipelines at once (they share `src/generated/episode.json`; `voice.py --no-gen` is safe).
- Not committed: `react3d/node_modules`, `out/`, `public/audio/`, `notes/`. Committed: episodes, timings, source.

## DSA 3D series (template for every DSA Short from DSA 51 on, started Dec 22)
From DSA 51 on, every DSA Short uses this template and the `dsa3d/` project. DSA 01-50 are NOT re-rendered. Only DSA uses it; other series keep HyperFrames. Length stays up to 2 minutes (100-120 s, 1080x1920, 30 fps, with audio). Java only (no Python card).
- Template (seconds): intro 28-33 (the LeetCode question, an example, the topic or pattern), Java code line by line 40-55 (every line gets its own spoken sentence, the line lights up as it is explained), trace 18-38 (a small example, one live-values strip), complexity 5-14 (Time and Space, one reason). Total 100-120. `scripts/check.mjs` enforces these bands.
- Tech: Remotion + three.js (`@remotion/three`, `@react-three/fiber`). Free, runs locally, no new service. It was chosen over Next.js because a video needs a frame-by-frame renderer, not a web server. Remotion's license decides whether a paid license is needed for commercial use; check before monetising.
- Look: a row, grid or bar chart of 3D blocks that lift, pop and recolour (blue = looking at, coral = the key moment, green = final, grey = ignored), floating pointer labels, a small "aux" row for a set, counts or result. The camera drifts slowly. All values are drawn by the scene; the code panel and caption sit under it.
- Voice: Kokoro `af_heart`, speed 1.0, one WAV per segment (exact timings, no Whisper).
- Files: `dsa3d/episodes/<id>.json` is the only file written by hand per video (segments with text, viz, card, codeLine). The Java code on screen is read from `dsa-code/QNN<Name>.java` (the `class Solution` block; that file runs with asserts, `check.mjs` compiles and runs it). Limits: 13 lines, 52 characters a line, caption max 165 characters.
- Viz fields: `rows` (one row = array, several = grid), `bars`, `hi` (key "3" for a one-row array, "r,c" for a grid, "aN" for the aux row), `ptr`, `aux`. In a multi-row viz every key must be "r,c".
- Run (from `dsa3d/`): `node scripts/pipeline.mjs <id>` = voice, check, typecheck, render, QA, one frame per segment in `notes/qa/<id>/`. First `npm install` once. Render takes about 20 min per video (software-assisted WebGL, `--gl=angle`).
- Not committed: `dsa3d/node_modules`, `out/`, `public/audio/`, `notes/`. Committed: episodes, timings, source.
- Topics DSA 51-60 (LeetCode, none repeat 01-50 or the dsa-react-videos repo): 217 contains duplicate, 283 move zeroes, 11 container with most water, 169 majority element, 189 rotate array, 152 max product subarray, 242 valid anagram, 66 plus one, 240 search a 2D matrix II, 268 missing number. DSA 61-70 (Dec 22-23): 26 remove duplicates sorted, 88 merge sorted array, 122 stock II, 125 valid palindrome, 387 first unique character, 977 squares of sorted array, 392 is subsequence, 14 longest common prefix, 485 max consecutive ones, 724 find pivot index. DSA 71-80 (Dec 23, second agent): 35 search insert position, 69 sqrt x, 205 isomorphic strings, 219 contains duplicate II, 345 reverse vowels, 414 third maximum, 448 disappeared numbers, 566 reshape the matrix, 605 can place flowers, 643 max average subarray I. Episode scripts: `dsa3d/scripts/ep_NN.py` (helpers in `epgen.py`); a good way to scale is one subagent per 3-4 topics writing the Java file and the ep script, then `scripts/voice_all.sh` (voices into `timings/` without touching a running render) and `scripts/render_all.sh` / `chain.sh` (never run two pipelines at once: they share `src/generated/episode.json`). Code font is 28 px. Before picking new ones, check `metadata/all-videos.md` and `dsa-react-videos/sheet/a2z.json`.

## Install check (fresh PC)
Node 22+, FFmpeg on PATH, Python 3.12, the venv above, then `npx --yes hyperframes@0.9.26 --version` must work.
