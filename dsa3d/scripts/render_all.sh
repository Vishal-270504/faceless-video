#!/bin/bash
# Render every episode one after another (about 20 min each). Usage: bash scripts/render_all.sh [id ...]
cd "$(dirname "$0")/.."
ids=("$@"); [ ${#ids[@]} -eq 0 ] && ids=($(ls episodes | sed 's/\.json$//'))
for id in "${ids[@]}"; do node scripts/pipeline.mjs "$id" 2>&1 | grep -v -i "deprecat\|trace-dep" | tail -15; done
