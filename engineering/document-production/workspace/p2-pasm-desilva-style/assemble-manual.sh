#!/bin/bash
# DeSilva PASM2 Tutorial - Assembly Script
# The master is one file, so assembling is a copy. The script exists so that
# this workspace is refreshed by the same command as every other manual's.

set -e

MASTER="../../manuals/p2-pasm-desilva-style/opus-master/COMPLETE-OPUS-MASTER.md"
OUTPUT="P2-PASM-deSilva-Style.md"

if [ ! -f "$MASTER" ]; then
    echo "ERROR: Source file $MASTER not found (run this from the workspace folder)"
    exit 1
fi

cp "$MASTER" "$OUTPUT"
echo "Wrote $OUTPUT ($(wc -l < "$OUTPUT") lines)."
echo "Done. Next: run latex-escape-all.sh, then stage CHANGED files to outbound."
