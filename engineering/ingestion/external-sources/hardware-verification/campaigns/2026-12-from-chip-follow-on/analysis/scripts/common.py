import re

ROOT = "/workspaces/P2-Knowledge-Base/engineering/ingestion/external-sources/hardware-verification/campaigns/2026-12-from-chip-bench/bench/logs/"


def load(stamp):
    """Return [(line_no, text_after_timestamp)] of a log."""
    out = []
    with open(ROOT + "headless_261222-%s.log" % stamp) as f:
        for n, line in enumerate(f, 1):
            out.append((n, re.sub(r"^\[[^\]]*\] (Cog0  )?", "", line.rstrip("\n")).lstrip()))
    return out


def tail_check(lines, title):
    start = next(n for n, t in lines if t.startswith(title))
    end = next((n, t) for n, t in lines if "end of report" in t)
    said = int(re.search(r"(\d+) lines above", end[1]).group(1))
    got = sum(1 for n, t in lines if start <= n < end[0] and "  INIT " not in t)
    ok = any(t.startswith("=== END ===") for n, t in lines)
    print("tail: title L%d, closing L%d says %d, counted %d, END seen %s" % (start, end[0], said, got, ok))
