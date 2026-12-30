#!/bin/bash
# Privacy Guide for P2 Developers: assembly script.
# Joins the opus-master files (cover, then body) into the one markdown file that
# PDF Forge consumes.

set -e
cd "$(dirname "$0")"

OPUS_MASTER="../../manuals/ai-privacy-guide/opus-master"
OUTPUT="Claude-Code-Privacy-Guide-for-P2-Developers.md"
REQUIRED_FILES=("front-matter.md" "ai-privacy-guide-body.md")

for file in "${REQUIRED_FILES[@]}"; do
    if [ ! -f "$OPUS_MASTER/$file" ]; then
        echo "ERROR: missing $OPUS_MASTER/$file"
        exit 1
    fi
done

: > "$OUTPUT"
for file in "${REQUIRED_FILES[@]}"; do
    cat "$OPUS_MASTER/$file" >> "$OUTPUT"
    printf '\n\n' >> "$OUTPUT"
done

echo "Wrote $OUTPUT ($(wc -l < "$OUTPUT") lines from ${#REQUIRED_FILES[@]} files)."
echo "Next: run latex-escape-all.sh, then stage changed files to outbound."
