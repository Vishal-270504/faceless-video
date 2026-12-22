#!/bin/bash
# Voice every episode (cached by text), saving each timing file so checks can run without redoing voice.
cd "$(dirname "$0")/.."
for f in episodes/*.json; do id=$(basename "$f" .json); ../.venv/Scripts/python.exe scripts/voice.py "$id" | tail -1; mkdir -p timings; cp src/generated/episode.json "timings/$id.json"; done
