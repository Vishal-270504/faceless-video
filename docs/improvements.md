# Improvement log (read before writing every new video)

Each video must be better than the one before it. After each render: open the contact sheet (`scripts/qa.py`), compare it with the beats, and add 2-3 concrete items below. The next script and visuals must apply every open item.

Categories: STORY (how the script hooks, explains and ends), EXPLAIN (how simple and clear the words are), VISUAL (what is shown while it's said), CRAFT (timing, sizes, readability).

## Open items (apply to the next video)
- VISUAL: min text size on screen 24 px (cards used 20 px labels; hard to read on a phone).
- VISUAL: show the broken state first and hold it for at least 2 seconds before the fix. The viewer must feel the problem.
- STORY: the hook must name the viewer's own moment ("you clicked login and...") in the first 3 seconds.
- EXPLAIN: one term per video. If a term appears (CORS, memo, IDOR), say what it means in plain words the first time.
- CRAFT: each visual change lands on the beat's start time, not a few seconds later. Check the contact sheet at each beat start.

## Done (applied in the video noted)
- Visuals on every beat, one consistent card, progress bar, kicker label (video 2 onward).
- Earlier captions and layout: captions at top 1080 px, inside the safe area (video 1).
- Beat times aligned to Whisper words with difflib (`beat_times.py`), so script/timing counts can differ (video 3).

## Video log
- 1 ux-5-states: text-only v1 rejected; v2 phone-screen visuals. Lesson: show states, not words.
- 2 ux-details: one app across five beats, Inter, progress bar. Lesson: keep one app, reuse it.
- 3 cors-failed-to-fetch: diagram + console line + config. Lesson: text 22 px in the labels is too small; the console line is the strongest visual, make it bigger.
- 4 react-typing-lag: counter-style grid + cost bars + fix rows. Lesson: the "parent state" idea needs a picture of the state living in the parent; add it.
- 5 dark-mode-react: broken state held for 7 s, then tokens table, then a light/dark cross-fade. Lesson: the broken state works; the tokens beat is the weakest (small text, no visual link to the components). Next: show one component switching by its token names.
- 6 idor-notes-app: URL hook, User B's request revealing User A's text, 404 vs 403 comparison, scoped query. Lesson: the delete beat lasts about 2 s, too short to read. Next: give it 3 s, or cut it. Labels overflowed ("owned by User A"): keep labels under 22 characters.
- 7 cache-invalidation: "still missing" hook, cache vs database counts, the X-Cache header, version bump, per-user scope. Lesson: strong chain of cause and effect. Keep it; the header beat needs a second line that says what HIT means in plain words.
- 8 clean-architecture-aspnet: conflict hook (5 vs 3), copies drifting, three-layer stack with highlights, bypass, one-line swap. Lesson: role captions overlapped the Repository box; the stack needs its own band under it. Always check the contact sheet on text-heavy beats.

## Open items from the latest loop (apply next)
- VISUAL (standing, every video): use the scene style in CLAUDE.md "Visual style": alternating dark/light full-frame scenes, grey headline with bold keyword in a blue selection box, ordinal kicker on points, big stat numbers, real UI panels, one coral accent.
- VISUAL: every beat with text must have its text 24 px or more and sit clear of other boxes (check the sheet).
- CRAFT: a beat shorter than 3 s gets at most one short phrase on screen.
- CRAFT: qa.py samples frames evenly, so some land mid-fade. Next: sample the middle of each beat from the beat times.
- STORY: each hook names a moment the viewer already had (done in 5-8). Keep doing it.

## Automated loop (every video)
1. Read this file. Apply every open item.
2. Write `input/<name>.txt` (110-125 words, 6-9 beats).
3. Write `video-project/<name>/visuals.html`, one visual per beat.
4. Run `.venv\Scripts\python scripts\pipeline.py <name>` (narration, beat times, build, lint, render, copy, QA sheet).
5. Read the sheet in `output\qa\<name>-sheet.png`. List what is wrong, what is weak, what is good.
6. Add 2-3 items to the video log and update the open items above. Then the next video starts from step 1.

## Videos 13-18 (added 2026-11-18)
- 13 auth-authentication: hook names the viewer's own moment (you type your password). First script was 133 words, cut to 111 so it sits in the 110-125 band. Lesson: check the word count before writing visuals.
- 14 auth-authorization: split from the auth video. Uses 403 per the source talk, but video 6 says 404 for other users' notes. Lesson: one consistent rule across videos; the note above is an open decision.
- 15 db-indexes: highlight bar scans six rows, then an index card, then before/after bars. Lesson: no invented timings; say "far faster" unless measured.
- 16 aspnet-controller-service-repo: one-box-to-three-box stack. Lesson: about 0.8 s with no card between two cards; chain the cards.
- 17 api-never-trust-client: the teller diagram's 28 px labels wrap in 230 px boxes. Lesson: give small diagram boxes 24 px text or fewer words.
- 18 api-cache-per-user: MISS and HIT flows side by side. Lesson: overlaps video 7 (cache-invalidation); decide whether to keep both.

## Open items from videos 13-18 (apply next)
- VISUAL: no blank gap longer than 0.5 s between cards; fade the next card in while the last one fades out.
- CRAFT: check the word count (110-125) from make_voice before writing visuals.
- STORY: one rule for status codes across the series (401 missing token, 403 or 404 for other users' data).

## Videos 19-28: UI/UX series (added 2026-11-19)
- 19 ux-tap-targets: dashed 44 pt box around the icon; the fix shows a tap ring. Lesson: a caption at y 618 was clipped by the card edge; keep captions above y 600.
- 20 ux-hover-only-actions: laptop row with a cursor reveals the icons; the phone shows the hidden icons as ghosts. Lesson: a left/top tween fails lint (gsap_non_transform_motion); use x/y.
- 21 ux-thumb-zone: easy/hard zone map on a phone, then a bottom action bar. Lesson: the dashed reach line has to connect the thumb to the button.
- 22 ux-button-labels: real dialog mockup; chips of verbs against words to avoid. Lesson: the delete example was dropped because ux-details already covered delete confirmation.
- 23 ux-one-primary-button: five identical buttons, then a hierarchy screen, then three screens with the same primary spot.
- 24 ux-contrast: real ratios (#999 on white is 2.8:1, #595959 is 7:1). Lesson: check the frames where the fail badge appears; they are the proof.
- 25 ux-autosave-notes: notes editor with a Saving, then Saved status line, plus a Save-only failure. Lesson: tween by element id, not nth-of-type.
- 26 ux-optimistic-update: double tap, instant state, spinner in the broken version, rollback. Lesson: the takeaway card faded after the question card started; fixed.
- 27 ux-search-as-you-type: ten request tiles for "pagination", then a debounce bar. Lesson: no invented timings; say "about 300 ms".
- 28 ux-focus-after-dialog: a focus ring moves across the buttons; dialog trap; Escape chip. Lesson: three left/top tweens failed lint; all converted to x/y before the first render.

## Open items from videos 19-28 (apply next)
- VISUAL: keep all text above y 600 inside the card (the card ends at 640).
- CRAFT: animate position with x/y, never left/top, in every new visuals file.
- CRAFT: word counts ran 119-145 for this batch; aim for 110-125 before writing visuals.
- STORY: every video ends with the takeaway sentence, then the question.

## Videos 29-38: frontend series, beginner to advanced (added 2026-11-19)
- 29 fe-what-is-dom (beginner, teal): browser tab, DOM tree diagram, source vs live. Lesson: the connector line must sit under the node centres.
- 30 fe-css-box-model (beginner, orange): dashed 300 box with the 342 box drawn over it. Lesson: the arithmetic card works; keep it as the centrepiece.
- 31 fe-flexbox-center (beginner, green): crosshair lines show horizontal and vertical centring. Lesson: a dashed parent makes the container obvious.
- 32 fe-async-await (intermediate, sky): timeline lanes show JavaScript running ahead of the network. Lesson: width tweens are layout properties; use scaleX (lint-safe).
- 33 fe-closures (intermediate, violet): scope boxes show outer and inner variables. Lesson: avoid nth-of-type selectors; give tweened lines an id.
- 34 fe-css-grid (intermediate, amber): overflow case, named areas, columns code, phone stack. Lesson: the overflow box is meant to be clipped; that is the point of the beat.
- 35 fe-react-keys (intermediate, pink): key tags beside each row; the wrong-row delete is the hook. Lesson: keep the on-screen code short enough to read on a phone.
- 36 fe-useeffect-cleanup (advanced, lime): the timer counter counts up via a GSAP innerText tween. Lesson: static numbers look dead; tween them.
- 37 fe-web-workers (advanced, ember): two lanes, one blocked, one worker. Lesson: the blocked bar is the visual; keep its colour distinct from the free lane.
- 38 fe-lazy-images (advanced, indigo): 40 tiles generated by a small loop in the script. Lesson: generated grids keep the markup short.

Backgrounds: every video uses a Pixabay clip (one per video, cached in output/bgcache, credited in its description). build_short.py places it blurred and darkened behind the visuals. Lesson: a 720p landscape clip is soft at full frame; blur and darken it.

## Open items from videos 29-38 (apply next)
- CRAFT: the narration runs 127-145 words; aim for 110-125 before writing visuals.
- STORY: each video has a different accent colour and a different visual idea; keep that.
- CINEMA: Pixabay clips are stock footage. A higher-quality generated background needs a paid HeyGen account or a local GPU, neither of which is set up.

## Batch 79-83 (60-90 s, scene style)
- 79 github-repos-for-developers: four repo cards, one per numbered beat. Lesson: the preview card at the start of the points beat works; keep every list item inside 1000 px.
- 80 ai-ml-explained: nested rings for AI / ML / deep learning. Lesson: the "1000s" stat overflowed its card at 140 px; stats must fit the card at 104 px or smaller.
- 81 ai-models-explained: number grid, before/after weights, token chips. Lesson: the chips read as a sentence only when laid out in one row.
- 82 typescript-vs-javascript: the code panels overflowed into the captions at 32 px. Lesson: code at 26 px max with at most 8 lines per card; check the sheet for any overflow below the card edge.
- 83 ui-vs-ux: phone mock, path with nodes, checkout example. Lesson: a visual must end at 1000 px; the first build had the path and cards running into the caption band.
- STANDING: the batch uses the 60-90 s target. Every beat needs at least one visual; the points beats are numbered.

## Batch 84-93: animation only, taste from the Downloads references (added 2026-11-28)
- Taste rule (CLAUDE.md "Visual style (taste updated 2026-11-28)"): no human on screen, animated UI cards or 3D blocks, one look per video, boxed caption keyword, top chip row, slide transitions.
- 84 ai-code-explain-it: three-question self-test. Lesson: a `bottom:` value is the distance from the bottom edge, so `bottom:780px` put the wave bars at y 1140 on top of the captions. Use `top:` for anything that must sit above y 1000.
- 85 claude-code-plugin-picks: coral accent variant. Lesson: the stat-free "shorter answers" bar works without invented numbers.
- 86 ai-website-look-generic: swap-the-name test beat is the strongest visual. Lesson: the phone-width frame did not show in the step-three sample; check that beat's frames first when reviewing.
- 87 hicks-law-too-many-options: a rotating decision timer carries Hick's Law. Lesson: the rule beats each show one screen and one label, so they read at phone size.
- 88 app-launch-legal-checklist: the record card overflowed its border. Lesson: size cards for the largest text line, then check the sheet.
- 89 ai-agent-keeps-going and 91 mobile-tab-bar-rules: both finished at 59 s, under the 60 s minimum. Lesson: a script at 2.9 words per second needs 180-215 words for 60-70 s. Adding a sentence moves every later beat, so update the scene start times with the new beat list.
- 90 app-idea-to-store-steps: seven-stage release strip. Lesson: a sample frame between two beats can catch an empty scene; keep at least 0.3 s of overlap.
- 92 claude-code-skills-to-try and 93 ai-repos-to-learn-2027: built from YouTube Shorts captions (yt-dlp, auto captions). Lesson: the captions are the content source; the wording and visuals are ours, and no product names or prices are repeated.
- Pipeline note: no stock backgrounds (no fetch_bg) for this batch, so no human appears in any frame.

## DSA series log (dsa-01 to dsa-10, Dec 2026)
Rules for this series: each video is up to 120 s (narration 65-72 s), one LeetCode pattern, the clue that signals it, the thinking steps, Java and Python core loops, and a visual that moves with the narration.

- dsa-01 two pointers (LeetCode 167): live pointers and a sum label per step. Lesson: a visible walk teaches more than a static array.
- dsa-02 sliding window (LeetCode 3): window grows, then slides past the repeated letter. Lesson: show the repeat in coral before the fix.
- dsa-03 prefix sum (LeetCode 303): prefix row builds slot by slot, then one subtraction is shown with real numbers.
- dsa-04 hash map (LeetCode 1): seen-map table fills in as the walk goes. Lesson: the map is the visual, so draw it.
- dsa-05 stack (LeetCode 20): push and pop on a stack column; the mismatch is the coral moment.
- dsa-06 binary search (LeetCode 704): left and right pointers jump to the middle; halving counts shown as rows.
- dsa-07 fast and slow (LeetCode 141): two markers on the list, step table (0,0) (1,2) (2,1) (3,3), meet at node 3.
- dsa-08 BFS (LeetCode 102): one timed scene, queue row and levels list fill round by round.
- dsa-09 backtracking (LeetCode 78): path chips grow, then the last one is undone and replaced.
- dsa-10 merge intervals (LeetCode 56): ranges re-sort by start, the overlap merges, the result list fills.

## Open items (apply next DSA video)
- VISUAL: draw the state the viewer must remember (map, queue, stack) as a box that changes, not as text.
- CRAFT: layout properties (top, left, width) snap to pixels and fail lint. Animate x and y, or switch boxes with opacity.
- CRAFT: check each frame against its beat with direct ffmpeg seeks (-ss before -i). The tile sampler misled us twice.
- EXPLAIN: keep the code shown to the core loop (6-8 lines) and point to the full file in dsa-code/ for the rest.

## DSA batch 2 (11-20), Dec 5
- Caption fix: Whisper hears "LeetCode" as "leak", "leak code" or "leak 215". build_short.py now rewrites all three. Re-check the older DSA 1, 3, 6, 7 and 10 captions before a re-upload.
- Narration: each script names the LeetCode number, shows the broken approach first, then the fix. Arithmetic in each example was checked by hand (dsa-16 fixed: 11 cents with 1, 2, 5 = 3 coins).
- Visuals: state is shown by changing text and fills in each beat (heap slots, DP table cells, reach bars, XOR accumulator, search table rows), not by static cards.
- Scene gaps: every visual had gaps of 0.5-1 s at scene joins; closed by extending durations. Run the gap check before every render.
- Open: DSA 15 formula text was too wide and wrapped into the rows below. Shrunk to 54 px and nowrap; check the frame on the next render.
- Open: no frame-by-frame QA on 12-20 beyond lint and audio checks. Do this before upload.
- Open: the reference YouTube Short (link from user) could not be viewed in this session; its animation level is not yet compared.

## DSA batch 3 (21-30), harder patterns, Dec 10
Level up: monotonic deque, two pointers with running maxes, 2D DP, union find, topological sort, Dijkstra, trie, Kadane, tree recursion, LRU cache. Every script names the broken approach, the reason the fix is correct, and the complexity.
- 21 sliding window max (LC 239): deque of indexes. Lesson: the new "5" box must sit in the deque row, not above it (fixed).
- 22 trapping rain water (LC 42): bars with blue water columns; pointers move on the lower side. Lesson: the water blocks are hidden until the walk reaches them.
- 23 longest common subsequence (LC 1143): a real DP table for abcde and ace, filled row by row (final cell 3). Script trimmed from 122 s to 114 s to stay under the 120 s cap.
- 24 number of provinces (LC 547): 3x3 link matrix, parent pointers, live group count. Lesson: the count only drops when two different roots merge.
- 25 course schedule (LC 207): indegree counts and a queue that changes as courses finish; the cycle example ends in No.
- 26 network delay (LC 743): SVG graph with distances filled in as the heap pops. Script is 117 s, at the limit.
- 27 trie (LC 208): vertical trie for apple and app, end flags appear after the path.
- 28 Kadane (LC 53): nine-number walk with current and best updated each step, best run boxed.
- 29 lowest common ancestor (LC 236): the tree from the script; 5 and 1 hit, 3 is the answer. Script is 120 s, at the limit.
- 30 LRU cache (LC 146): capacity-two walk of nine operations with the eviction shown; OrderedDict and LinkedHashMap named.

## Bug found in every code card (batch 2 and 3), fixed Dec 10
- The code cards use `white-space: pre` on the container. The whitespace between line spans became blank lines, so each code card showed only the first one or two lines before clipping. The fix: container `white-space: normal`, each line `white-space: pre`. Applied to visuals 11-30. Batch 2 videos 11-20 are being re-rendered with it.
- Lesson: check one frame at full size per code scene, not only the contact sheet, before calling a video done.

## Open items (apply next DSA video)
- CRAFT: keep each script at or under 115 s; 120 s is the hard cap for this series (23 and 29 were trimmed or sit at the edge).
- CRAFT: check a full-size frame of every code scene.
- VISUAL: the 22 water blocks and the 26 SVG graph need a frame check at each beat start.
- Open: batch 2 DSA 1, 3, 6, 7 and 10 captions were not re-checked for the LeetCode caption fix (leak/leak code/leak NNN).

## Quality gaps (Dec 16) and how to fix each one
Found while reviewing the DSA 01-30 and ARCH 01-40 batches. Apply every fix to every new short, and fix the old ones when they are re-rendered.
- GAP: the DSA rules were only in this log, not in CLAUDE.md, and the status list stopped at DSA 20. FIX: CLAUDE.md now has a "DSA series" section and the full status list through DSA 50.
- GAP: the scripts were checked by word count only. Nothing checked that the code on screen matches the narration. FIX: every DSA script names its LeetCode number, shows the broken approach, then the fix, and each code card shows the same function names the narration says.
- GAP: a code card with `white-space: pre` clipped in earlier batches, and no frame was checked at full size. FIX: check one full-size frame of every code scene at its beat start (ffmpeg -ss before -i), not only the contact sheet.
- GAP: a viewer on a phone reads a 26 px code line as noise. FIX: at most 8 code lines per card, each under 60 characters, and the line the narration names is highlighted in the same frame.
- GAP: a complexity claim ("O(n)") was said without a reason. FIX: each script gives one short reason for the complexity (one pass, one hash lookup per item).
- GAP: beginner terms (deque, monotonic, bucket, prefix) were used without a plain-words definition. FIX: define each new term once in the script, in the same sentence it first appears.
- GAP: a short ended on the question without a visual takeaway. FIX: the last visual is the rule-sized takeaway card, held for at least 3 s before the question beat.
- GAP: the DSA videos had no check that the video meets the 100-120 s target after render. FIX: run ffprobe on the render; a video shorter than 95 s or longer than 120 s is rebuilt before upload.

## Architecture batch ARCH 01-20 (Dec 2026, scene style, one diagram per beat)
Rules for this batch: one system diagram per video that changes with each beat (nodes highlight, packets move, bars fill), a chip row on top, one rule-sized takeaway, and a question at the end. Length 75-95 s. Each build lints with 0 errors.

Checked on the contact sheet so far:
- ARCH 01 request-journey: the four-node flow with packets reads well. Lesson: the lower third of most frames is empty; the diagram could sit lower or use more of the scene.
- ARCH 02 monolith-vs-microservices: one box splits into four services and back. Lesson: the "deploys alone" tags sit on the module edges, and the "network call" label crowds the boxes; move the tags inside the box and give the label room.

Not yet checked on the contact sheet (check each before upload):
- ARCH 03 to 20: the build and lint pass, and the layout was written against the beat times. Frame QA is still open for every one of these.

Open items for the next architecture pass (apply to the next video):
- VISUAL: place the diagram in the upper two-thirds and the panel text in the middle third; the bottom third is captions only.
- VISUAL: every diagram element that carries a label must be 26 px or larger; check the phone-size frame at each beat start.
- CRAFT: a diagram change must land on the beat's start time; check each frame at the beat start on the contact sheet.
- STORY: each hook names a moment the viewer already had (checkout is slow, the phone froze, the server moved).
- Note: the thumbnail text in the metadata may be misspelt by ChatGPT; check it before generating.

## DSA batch 4 (31-50), Dec 16-17 log

- Result: all 20 rendered at 1080x1920 with audio, 101-118 s each. Each lint run had 0 errors.
- Speaking rate: about 3 words per second (347 words took 115 s). Aim for 300-350 words so the render stays under 120 s. DSA 41 was 122.7 s at first and was cut to 117.5 s.
- Stat text: long phrases at 132 px wrapped and overlapped their note (DSA 34). The generator now shrinks long stats (96 px, 84 px).
- Code cards: a code line over 58 characters now fails the build instead of only warning. DSA 36's 59-character Java line was split in two.
- Lint: a `/* ... */` comment in a code card shows as literal text in HTML (DSA 37). Use `//` in code cards.
- Narration: a paragraph that holds a definition counts as its own beat. A ninth beat must be a full paragraph (DSA 41 gave 10 beats until it was merged).
- Renders can fail transiently (DSA 32 failed once, then rendered on a rerun). Rerun before debugging.
- Open: none for batch 4. Check the thumbnail text in the metadata; it may be misspelt by ChatGPT.

## React basics series (10 Shorts, Dec 18)
Beginner series, one React idea per beat, JavaScript and JSX on screen, 9 beats each. Topics: components, props, useState, events and inputs, show or hide, lists and keys, useEffect, sharing state, fetching data, a to-do app.
- Result: all 10 rendered at 1080x1920 with audio, 99.8-114.0 s (01 114.0, 02 111.8, 03 106.3, 04 107.5, 05 107.4, 06 101.9, 07 106.8, 08 99.8, 09 107.6, 10 103.1). Lint 0 errors on each.
- Lesson: the first narrations for 03-08 came out at 91-99 s. Adding one or two sentences per beat (teaching content, not filler) gave 100-108 s. Adding after the first voice run is cheap, but re-run `make_voice` for every edited script.
- Lesson: a code line of 51 characters failed the build guard (the ternary in 05). It is now split into a `const text` line.
- Lesson: a highlighted phrase that wrapped split its blue box across two lines ("a" / "function"). Highlights now use `white-space: nowrap`.
- Check: complete snippets were compiled with esbuild and rendered with react-dom/server, and the first screen matched the narration in all 16 cases (including `{count && ...}` printing a 0). Click behaviour was checked by reading the code only.
- VISUAL (open): the bottom third of most frames holds only captions. Make the UI cards taller, or move the code card lower, so the middle of the frame carries more of the visual.
- VISUAL (open): several beats are a single code card with a short note. Consider a second small UI state for each code beat.
- CRAFT (open): full-size frame check at each code scene start. Contact sheets were read for 01, 02, 03, 05, 07, 09 and 10; 04, 06 and 08 were not read at full size.
- Note: the thumbnail text in the metadata may be misspelt by ChatGPT.

## DSA 3D batch (51-60), Dec 22 log
- New template (user request): 3D blocks rendered with Remotion + three.js in `dsa3d/`. Intro (question and topic) about 30 s, Java line by line 40-55 s, then a trace of a small example and the complexity. Applies to every DSA Short from 51 on; 01-50 stay as they are.
- Measured: Kokoro `af_heart` speed 1.0, about 2.9 words a second. A 13-line solution fits in 40-55 s at 9-13 words a line. A 9-line solution (60 Missing Number) came out 5 s short and needed longer explanations, not filler: say why each line is there.
- Gotcha: in a multi-row viz every highlight key must be "r,c". "0" means row 0 only for one-row arrays.
- Open: no check yet that every highlight key exists in the viz (a wrong key is silently ignored). Look at one frame per segment (`notes/qa/<id>/`) before upload.
- Open: first render of the project takes minutes (bundling); later renders are about 20 min a video.

## DSA 3D batch 3 (71-80), Dec 23 log (second, isolated agent)
- Caption limit bites first: each text must be at most 160 characters (about 25-27 words), so an intro of 3 segments tops out near 80 words (about 28-29 s). Write intro sentences with short words and fill each to about 150 characters; 72-75 words fails the 28 s floor.
- Code section: 140-145 words landed in 40-55 s. 160 words hit the 55 s ceiling. Trace 64-80 words is fine.
- Long LeetCode method names (containsNearbyDuplicate) overflow 52 characters: drop `public`, shorten params, or split `if (...)` and its statement over two lines (13 lines is still allowed). Method bodies with swaps did not fit, so reverse vowels uses a stack.
- Pointer labels on the back row of a 2-row viz (grid or two strings) are clipped at the top of the canvas. For multi-row viz use highlights and the aux row only, no `ptr`. Re-rendered 73 and 78 for this.
- voice.py loads Kokoro on every run (about 1 min); a small wrapper that imports voice and calls main() per id voices a whole batch in one process. Voicing is slow (2 min a video) while another render hogs the CPU; renders took 5-8 min each.
- Lowercase l in the cube font looks like a capital I (hello shows as heIIo); prefer examples without double l.

## React basics 11-20 (Dec 24, 3D engine `react3d/`)
Continuation series for students, rendered with Remotion + three.js (a sibling of `dsa3d/`), not HyperFrames. Topics: Vite setup, children and fragments, useRef vs useState, controlled vs uncontrolled forms, derived state, useEffect pitfalls, useContext vs prop drilling, useReducer vs useState, custom hooks (useLocalStorage), React Router.
- Switch of plan mid-run: the first HyperFrames attempt (11 and 12 voiced and built) was discarded when the user asked for 3D on every new video. Narration was kept, but re-cut into 16-20 short segments per video (one WAV per segment, exact timings, no Whisper).
- Engine: `react3d/src/Scene3D.tsx` got a block mode (`blocks`, `links`, `plats`) next to the old array mode. A segment keeps the previous scene when it has no viz, and keeps the previous card or code panel when it has none (carry-over in `Episode.tsx` and `check.mjs`).
- Bands (`check.mjs`): hook 20-32, explain 38-62, example 14-38, wrap 8-20, total 100-120 s. Most first drafts missed a band by moving a sentence: change a segment's section label and rerun `voice.py <id> --no-gen` (cached WAVs, a few seconds). Do not re-voice.
- Bug found in review: block ids and platform React keys shared a namespace (`p1` block vs platform 1), so a stale block stayed on screen in 17. Keys are now prefixed (`blk-`, `plat`). Rule: look at the contact sheet of every video, not only the first.
- Bug found by the checker: the useLocalStorage line was 53 characters (limit 50); the variable was renamed to `v`. Labels longer than about 9 characters are clipped on platform labels; use short words.
- Camera: fit by width and by depth (a vertical chain of 4 blocks was cut off with the width-only fit). Canvas is 980 px tall; code and card panels sit under the caption.
- Verified: every snippet was compiled and rendered once with esbuild + react-dom/server (react-router for 20); the broken fragment example in 12 really fails to compile; the reducer, FormData, ref and context outputs matched the narration.
- Result: all 10 rendered at 1080x1920 with audio, 104.3-116.0 s (11 116.0, 12 115.3, 13 111.0, 14 114.2, 15 109.9, 16 115.8, 17 104.3, 18 110.1, 19 114.0, 20 111.6). Contact sheets read for all 10; 11, 12, 17 and 19 were re-rendered after fixes. Not pushed (user paused pushes while the repo is restructured).
- Render time: about 8-12 minutes a video with `--gl=angle --concurrency=4` while another Remotion render was running. Voicing was the slow part when run alongside a render (about 3 minutes per video).
- Open: scenes with a single block (the `useRef` box) look big and empty; add a small second element. The lower third of the frame still holds only text cards for most no-code beats.


## React basics 21-30 (Dec 24)
### Topics
21 updating objects and lists in state (mutate vs copy), 22 updater functions and batching, 23 useMemo vs useCallback, 24 React.memo, 25 reset state with key, 26 lazy and Suspense, 27 Strict Mode double effects, 28 render vs commit (virtual DOM), 29 debounce a search box (vs throttle), 30 event handler vs useEffect.

### Applied
- Each video opens on the broken or painful case and names the viewer's moment.
- Every scene has at least two blocks (last batch's single-block scenes looked empty).
- Chip reads "React NN / 30" for 21-30 (react3d/src/Episode.tsx).
- Code ligatures turned off: `!==`, `===` and `=>` were drawn as single symbols, which confuses beginners.
- On-screen snippets were run from the episode JSON itself (jsdom + React 18, esbuild), including the behaviour the narration claims (1 vs 3, memo skip, key reset, lazy chunk, Strict Mode double run, debounce).

### Lessons
- Kokoro `af_heart` reads short sentences faster: 16 segments / 260 words came out at 88-98 s. Plan 19-21 segments (320-340 words) before voicing; in react-23 the hook also needed its own extra segment to reach 20 s.
- Takeaway beats must not keep a leftover "broken" scene (24 and 26 were re-rendered for this). A link drawn in `dim` with flow shows a floating cube; drop the link instead.
- Open: the lower third of card beats is still mostly empty; in 21 the takeaway still sits over the "same box" bug scene.
- Open: QA was one frame per segment (at 80% of the segment) on contact sheets; no video was watched through or listened to.


## DSA 81-90 (Dec 24, 3D template)
### Topics (LeetCode, none repeat DSA 01-80)
81 153 find minimum in rotated sorted array, 82 74 search a 2D matrix, 83 228 summary ranges, 84 48 rotate image, 85 118 Pascal's triangle, 86 1047 remove all adjacent duplicates, 87 383 ransom note, 88 202 happy number, 89 905 sort array by parity, 90 349 intersection of two arrays.

### Improvement log
- Bands: at the usual 120-150 character captions, a first draft lands at 90-97 s with a code section of 36-40 s. Write 140-160 words of code narration and 70-80 of trace before voicing.
- A closing brace on its own line still needs covering: give the previous code segment an upTo that reaches it (check.mjs "never explained").
- The aux row's side label was cut off when the rows above were narrow or there were several rows. `Scene3D.tsx` now widens the camera fit when `aux` is present (this changes framing for any later re-render with an aux row).
- Multi-row viz of 5 rows (Pascal) has no room for an aux row: show the values in the trace strip instead.
- Two pointer labels on one block hide each other: merge them into one label ("lo,mid", "w,r").
- A header pattern name of about 28 characters wraps the top chip in the code section: keep pattern names under 25 characters.
- Never copy a file into `src/generated/episode.json` (for a still, say) while a pipeline is queued or running: the next render can bundle the wrong episode.
- Open: the lower part of the frame is empty while the first code lines are shown (same as earlier 3D batches).
