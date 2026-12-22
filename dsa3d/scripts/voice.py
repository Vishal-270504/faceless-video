"""Episode JSON -> one narration WAV per segment (Kokoro, local) -> timed episode for Remotion.

Usage:  python scripts/voice.py <episode-id>
Reads:  episodes/<id>.json
Writes: public/audio/<id>/<segment-id>.wav   (cached by text, voice and speed)
        src/generated/episode.json           (the episode plus startSec/durSec per segment)
Segments run one after another with GAP_SEC of silence (keep in sync with src/theme.ts and check.mjs).
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parent.parent
RATE = 24000
GAP_SEC = 0.25


def key_of(text, voice, speed):
    return hashlib.sha1(f"{text}|{voice}|{speed}".encode("utf-8")).hexdigest()


def main():
    ep_id = sys.argv[1]
    ep = json.loads((ROOT / "episodes" / f"{ep_id}.json").read_text(encoding="utf-8"))
    voice, speed = ep["voice"]["name"], float(ep["voice"]["speed"])
    out = ROOT / "public" / "audio" / ep_id
    out.mkdir(parents=True, exist_ok=True)

    todo = []
    for sec in ep["sections"]:
        for seg in sec["segments"]:
            wav, stamp, key = out / f"{seg['id']}.wav", out / f"{seg['id']}.key", key_of(seg["text"], voice, speed)
            if not (wav.exists() and stamp.exists() and stamp.read_text() == key):
                todo.append((seg, wav, stamp, key))
    if todo:
        from kokoro import KPipeline  # slow import, only when something is new

        pipe = KPipeline(lang_code="a")
        for seg, wav, stamp, key in todo:
            chunks = [a for _, _, a in pipe(seg["text"], voice=voice, speed=speed, split_pattern=r"\n+")]
            audio = np.concatenate(chunks)
            sf.write(wav, audio, RATE)
            stamp.write_text(key)
            print(f"voiced {seg['id']} {len(audio) / RATE:.2f}s")
    else:
        print("all segments cached")

    t = 0.0
    for sec in ep["sections"]:
        for seg in sec["segments"]:
            info = sf.info(out / f"{seg['id']}.wav")
            seg["audio"] = f"audio/{ep_id}/{seg['id']}.wav"
            seg["startSec"] = round(t, 3)
            seg["durSec"] = round(info.frames / info.samplerate, 3)
            t += seg["durSec"] + GAP_SEC
    ep["totalSec"] = round(t - GAP_SEC, 3)
    # Code on screen = the Solution class in the verified Java file (single source of truth).
    java = (ROOT.parent / "dsa-code" / ep["javaFile"]).read_text(encoding="utf-8").splitlines()
    start = next(i for i, l in enumerate(java) if l.startswith("class Solution"))
    end = next(i for i in range(start, len(java)) if java[i] == "}")
    ep["code"] = {"lines": java[start : end + 1]}
    (ROOT / "timings").mkdir(exist_ok=True)
    (ROOT / "timings" / f"{ep_id}.json").write_text(json.dumps(ep, indent=1), encoding="utf-8")
    if "--no-gen" not in sys.argv:  # --no-gen: safe to run while another episode is rendering
        (ROOT / "src" / "generated" / "episode.json").write_text(json.dumps(ep, indent=1), encoding="utf-8")
    print(f"OK | {ep_id} | {ep['totalSec']:.1f}s | {sum(len(s['segments']) for s in ep['sections'])} segments")


if __name__ == "__main__":
    main()
