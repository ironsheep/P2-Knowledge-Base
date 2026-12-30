#!/usr/bin/env python3
"""Build a PDF Forge test request that renders exactly as production will.

The test daemon supplies its own defaults (documentclass, fontsize, papersize,
title, author, date) when a request does not set them. The production script
supplies none. documentclass=book alone makes pandoc raise every heading one
level, which changes heading sizes and moves every page break after them.

This derives the test request from the document's production request.json and
sends each default that production leaves unset as null, which the daemon omits.

    make-forge-test-request.py --slug P2AN004 --id P2AN004-test-v1
    make-forge-test-request.py --slug P2AN004 --id X --input Other.md --out r.json

Prints the JSON, or writes it to --out.
"""
import argparse
import json
import sys
from pathlib import Path

WORKSPACE = Path(__file__).resolve().parents[1] / "document-production" / "workspace"
DAEMON_DEFAULTS = ("title", "author", "date", "documentclass", "fontsize", "papersize")


def build(slug, request_id, override_input=None):
    source = WORKSPACE / slug / "request.json"
    documents = json.loads(source.read_text(encoding="utf-8"))["documents"]
    if override_input and len(documents) > 1:
        sys.exit(f"{slug}: --input needs a request with one document; this has {len(documents)}")

    tests = []
    for doc in documents:
        settings = {**doc.get("variables", {}), **doc.get("metadata", {})}
        metadata = {**{key: None for key in DAEMON_DEFAULTS}, **settings}
        name = override_input or doc["input"]
        template = doc["template"]
        if not template.endswith(".latex"):
            template += ".latex"
        tests.append({
            "name": Path(doc["output"]).stem,
            "input": name,
            "document": name,
            "template": template,
            "metadata": metadata,
            "lua_filters": doc.get("lua_filters", []),
            "pandoc_args": [a for a in doc.get("pandoc_args", [])
                            if not a.startswith("--pdf-engine")],
        })

    return {
        "format_type": "template_testing",
        "request_id": request_id,
        "template": tests[0]["template"],
        "metadata": tests[0]["metadata"],
        "tests": tests,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--slug", required=True, help="workspace folder name")
    parser.add_argument("--id", required=True, help="request id, e.g. <slug>-test-v1")
    parser.add_argument("--input", help="markdown name to render in place of the production input")
    parser.add_argument("--out", help="write here instead of printing")
    args = parser.parse_args()

    text = json.dumps(build(args.slug, args.id, args.input), indent=2, ensure_ascii=False) + "\n"
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
