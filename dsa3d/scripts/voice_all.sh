#!/bin/bash
# Voice episodes (cached by text) into timings/ without touching src/generated. Usage: bash scripts/voice_all.sh [id ...]
cd "$(dirname "$0")/.."
ids=("$@"); [ ${#ids[@]} -eq 0 ] && ids=($(ls episodes | sed 's/\.json$//'))
for id in "${ids[@]}"; do ../.venv/Scripts/python.exe scripts/voice.py "$id" --no-gen | grep -E "^(OK|voiced)"; done
