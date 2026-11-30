#!/usr/bin/env python3
"""
sweep-topic-matrix.py — which documents speak to which topic, and how many
document pairs does a pairwise conflict sweep have to read?

QUESTION
    A pairwise conflict sweep reads, for each topic, every document that
    speaks to it against every other. Before any comparison begins, this tool
    measures the size of that work: for each topic and each document's
    capture, how many lines hit the topic's keywords; for each topic, the k
    documents with at least `min_hits` hit lines and the pair count
    k(k-1)/2; and the total over the topics. A topic split into sub-topics
    in the topic file is also counted by sub-topic. The count is an
    indicator for sizing; it is not a reading of any passage.

INPUTS
    --topics PATH   the topic file (YAML): per topic, `any_case` and
                    `exact_case` keyword regexes and optional `exclude`
                    regexes and `subtopics`; the formal-set manifest; the
                    companion datasheets; the controls; the reach checks.
                    Default: sweep-topics/formal-set-topics.yaml beside this
                    script.
    CAPTURE ...     capture paths, each as PATH, LABEL=PATH, or
                    LABEL=PATH:START-END (a line range). Captures under one
                    label are one document and their hits are summed. A bare
                    PATH under engineering/ingestion/sources/<folder>/ takes
                    the folder name as its label.
    --formal-set    read the topic file's `formal_set` manifest (and its
                    companions and reach checks) instead of, or as well as,
                    the CAPTURE arguments.
    --show TOPIC[:LABEL]   also print every hit line for that topic (for one
                    document, or all), with the keyword that matched. TOPIC
                    is a topic number (`13`) or a sub-topic (`13a`); a
                    sub-topic prints exactly the lines its row of the splits
                    table counts (topic members only, within its `documents`
                    list if it has one). An unknown topic, sub-topic or
                    document label is a usage error, never an empty listing.
    --self-test     run the tool's own checks on the formal set and exit:
                    the --show parser (good and bad forms), every sub-topic's
                    --show listing against its splits count, a known passage
                    each listing must reach and a document each must not
                    list (the `self_test` block of the topic file).
    --marginal N    also print every hit line of every cell with 1 to N hit
                    lines: the cells where one stray line decides whether a
                    document is counted on a topic, for review.
    --groups LIST   also sum cells (documents x topics that speak), passages
                    and pairs, unsplit and with the splits applied, over topic
                    ranges, e.g. `1-5,6-10,11-14`: the sizes of a sweep that
                    divides the topics that way.
    --sections LIST comma-separated parts of the report to print: captures,
                    matrix, passages, pairs, splits, groups, companions,
                    marginal, show, reach, controls
                    (default: all). The controls always run, and set the exit
                    status, whether or not they are printed.
    --root PATH     repository root (default: the folder three levels above
                    the one holding this script).

    Before matching, every superscript mark `^{...}` that the DOCX captures
    write is removed, so `PLL^{1}` reads as `PLL`, and every line matching
    an `exclude_all` pattern is dropped (the count dropped is printed per
    capture). A line counts once per topic. Line numbers are those
    `grep -n` gives (lines are split on newlines only).

OUTPUT
    The captures read (path, line range, lines read, lines dropped); any
    capture that cannot be found, by name, and any document none of whose
    captures was found, which is left out of the matrix and every k rather
    than counted as silent; the topic x document matrix of hit counts; the
    same matrix in passages (hit lines no more than `passage_gap` lines
    apart counted as one passage, the unit a reader reads); per topic k, the
    documents that speak and those silent, and k(k-1)/2; the total,
    recomputed from the printed k values; the sub-topic splits, with any
    topic member that falls in no sub-topic named (a split may not drop a
    document); the companion-datasheet pairs; the reach checks; and the
    controls.

CONTROL
    The topic file's `controls` run on every invocation, whatever captures are
    given, and must hold:
      * a capture known to speak to topic 8 (the Silicon Doc's boot section,
        silicon-doc-text.txt) counts above 0 on it;
      * the Eval Board guide (p2-eval-board-text.txt, 0 lines matching
        cordic|qrotate|qvector when measured 2026-11-27) counts 0 on topic 9;
      * a second negative of the same kind (a document that cannot speak to
        a topic) counts 0 on it.
    A keyword list loose enough to hit the negatives, or too narrow to reach
    the positive, fails a control. The reach checks are a second control:
    each passage of each document-against-document erratum must have a hit
    on its topic within `reach_window` lines, or the topic could not re-find
    that conflict.

EXIT
    0 all controls and reach checks hold, every capture found, every split
    keeps every topic member; 2 a control or reach check failed, or a split
    dropped a document; 3 a capture could not be found (named in the
    output); 1 a usage or topic-file error.
"""

import argparse
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.stderr.write("sweep-topic-matrix.py: PyYAML is required\n")
    sys.exit(1)

SUPERSCRIPT = re.compile(r"\^\{[^}]*\}")
SOURCES_PREFIX = ("engineering", "ingestion", "sources")


class Topic:
    """One topic's (or sub-topic's, or companion topic's) compiled keywords."""

    def __init__(self, tid, spec):
        self.tid = tid
        self.name = spec.get("name", "")
        self.keywords = []
        for pat in spec.get("exact_case", []) or []:
            self.keywords.append((pat, re.compile(pat)))
        for pat in spec.get("any_case", []) or []:
            self.keywords.append((pat, re.compile(pat, re.IGNORECASE)))
        self.excludes = [re.compile(p, re.IGNORECASE) for p in spec.get("exclude", []) or []]
        self.documents = spec.get("documents")  # optional restriction (sub-topics)
        if not self.keywords:
            raise ValueError(f"topic {tid} has no keywords")

    def match(self, line):
        """Return the first keyword pattern that hits the line, or None."""
        for ex in self.excludes:
            if ex.search(line):
                return None
        for pat, rx in self.keywords:
            if rx.search(line):
                return pat
        return None


EXCLUDE_ALL = []  # compiled `exclude_all` patterns from the topic file


def read_lines(path, rng):
    """(line number, text) for each line read, superscript marks removed and
    `exclude_all` lines dropped; the count of lines read is len() before the
    drop, returned second."""
    text = path.read_text(encoding="utf-8", errors="replace")
    # Split on newlines only, so line numbers are the ones `grep -n` gives
    # (str.splitlines() also splits on form feeds and other separators).
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    lines = [ln[:-1] if ln.endswith("\r") else ln for ln in lines]
    start = 1
    if rng:
        start, end = rng
        lines = lines[start - 1:end]
    kept = []
    for i, ln in enumerate(lines):
        t = SUPERSCRIPT.sub("", ln)
        if any(rx.search(t) for rx in EXCLUDE_ALL):
            continue
        kept.append((start + i, t))
    return kept, len(lines)


def label_for(path):
    parts = path.parts
    for i in range(len(parts) - 3):
        if tuple(parts[i:i + 3]) == SOURCES_PREFIX and i + 3 < len(parts) - 1:
            return parts[i + 3]
    return path.stem


def parse_capture_arg(arg, root):
    label = None
    rng = None
    if "=" in arg and not Path(arg).exists():
        label, arg = arg.split("=", 1)
    m = re.match(r"^(.*):(\d+)-(\d+)$", arg)
    if m and not Path(arg).exists():
        arg, rng = m.group(1), (int(m.group(2)), int(m.group(3)))
    path = Path(arg)
    if not path.is_absolute():
        path = root / path
    return (label or label_for(path)), path, rng


def pairs(k):
    return k * (k - 1) // 2


SHOW_SPEC = re.compile(r"^(\d+)([a-z]?)(?::(.+))?$")


def parse_show(spec):
    """'13' -> (13, None, None); '13a:edge-mini-breakout' -> (13, 'a', 'edge-mini-breakout').
    Raises ValueError on any other form."""
    m = SHOW_SPEC.match(spec.strip())
    if not m:
        raise ValueError(f"--show {spec!r}: expected TOPIC, TOPIC:LABEL, SUBTOPIC or SUBTOPIC:LABEL "
                         f"(e.g. 13, 13a, 13a:edge-mini-breakout)")
    return int(m.group(1)), (m.group(2) or None), m.group(3)


def sub_hit_lines(content, hits, tid, st, min_hits):
    """label -> hit lines (lineno, path, pattern, text) of one sub-topic.

    A document is listed only if it is a member of the parent topic (a
    sub-topic lies inside its topic) and, when the sub-topic names a
    `documents` list, is in it. The splits table, the groups sum and --show
    all count through this one function, so they cannot disagree."""
    out = {}
    for label, lines in content.items():
        if st.documents and label not in st.documents:
            continue
        if hits[label][tid] < min_hits:
            continue
        hl = []
        for n, t, p in lines:
            pat = st.match(t)
            if pat:
                hl.append((n, p, pat, t))
        if len(hl) >= min_hits:
            out[label] = hl
    return out


class Sections:
    """stdout filter: prints only the report sections asked for."""

    def __init__(self, stream, wanted):
        self.stream = stream
        self.wanted = wanted
        self.current = None

    def write(self, text):
        if self.wanted is None or self.current in self.wanted:
            self.stream.write(text)

    def flush(self):
        self.stream.flush()


def main():
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("captures", nargs="*")
    ap.add_argument("--topics", default=str(here / "sweep-topics" / "formal-set-topics.yaml"))
    ap.add_argument("--formal-set", action="store_true")
    ap.add_argument("--show", action="append", default=[])
    ap.add_argument("--marginal", type=int, default=0)
    ap.add_argument("--groups", default="")
    ap.add_argument("--sections", default="")
    ap.add_argument("--root", default=str(here.parents[2]))
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        args.formal_set = True
        args.sections = "selftest,controls"

    out = Sections(sys.stdout, set(args.sections.split(",")) if args.sections else None)
    sys.stdout = out
    try:
        return run(args, here, out)
    finally:
        sys.stdout = out.stream


def run(args, here, out):
    root = Path(args.root).resolve()
    try:
        cfg = yaml.safe_load(Path(args.topics).read_text(encoding="utf-8"))
        topics = {int(t): Topic(int(t), s) for t, s in cfg["topics"].items()}
        subtopics = {}
        for t, s in cfg["topics"].items():
            for sid, ss in (s.get("subtopics") or {}).items():
                subtopics.setdefault(int(t), {})[str(sid)] = Topic(f"{t}{sid}", ss)
        EXCLUDE_ALL[:] = [re.compile(p) for p in cfg.get("exclude_all") or []]
    except (OSError, KeyError, ValueError, re.error, yaml.YAMLError) as exc:
        sys.stderr.write(f"topic file error: {exc}\n")
        return 1
    min_hits = int(cfg.get("min_hits", 1))
    threshold = int(cfg.get("split_threshold_pairs", 0))
    status_box = [0]  # set to 2 by a check that fails before the controls run
    tids = sorted(topics)

    # --- the documents to read ---------------------------------------------
    docs = {}  # label -> list of (path, range)
    if args.formal_set:
        for label, caps in (cfg.get("formal_set") or {}).items():
            for c in caps:
                p = Path(c["path"])
                docs.setdefault(label, []).append(
                    (p if p.is_absolute() else root / p, tuple(c["lines"]) if c.get("lines") else None))
    for arg in args.captures:
        label, path, rng = parse_capture_arg(arg, root)
        docs.setdefault(label, []).append((path, rng))
    if not docs:
        sys.stderr.write("no captures given (pass CAPTURE paths or --formal-set)\n")
        return 1

    missing = []
    content = {}  # label -> list of (lineno, text, path)
    read_log = []
    for label, caps in docs.items():
        content[label] = []
        for path, rng in caps:
            if not path.is_file():
                missing.append((label, path))
                continue
            lines, nread = read_lines(path, rng)
            content[label].extend((n, t, path) for n, t in lines)
            read_log.append((label, path, rng, nread, nread - len(lines)))

    def rel(p):
        try:
            return str(p.resolve().relative_to(root))
        except ValueError:
            return str(p)

    out.current = "captures"
    print("## Captures read\n")
    print("| Document | Capture | Lines read | Lines dropped by exclude_all |")
    print("|---|---|---:|---:|")
    for label, path, rng, n, dropped in read_log:
        r = f" (lines {rng[0]}-{rng[1]})" if rng else ""
        print(f"| {label} | `{rel(path)}`{r} | {n} | {dropped} |")
    if missing:  # always printed, whatever --sections asks for
        out.stream.write("\n## Captures NOT FOUND\n\n")
        for label, path in missing:
            out.stream.write(f"- {label}: `{rel(path)}` does not exist\n")
    # A document none of whose captures was found is not silent: it is unread.
    # It leaves the matrix and every k, and is named here.
    unread = [l for l in docs if not any(r[0] == l for r in read_log)]
    for label in unread:
        del docs[label]
        del content[label]
    if unread:
        out.stream.write(f"\nDocuments NOT READ (no capture found; not in the matrix): {', '.join(unread)}\n")
    show_specs = []
    for spec in args.show:
        try:
            tid, sid, lab = parse_show(spec)
        except ValueError as exc:
            sys.stderr.write(f"{exc}\n")
            return 1
        if tid not in topics:
            sys.stderr.write(f"--show {spec}: no topic {tid} (topics: {', '.join(map(str, sorted(topics)))})\n")
            return 1
        if sid and sid not in subtopics.get(tid, {}):
            have = ", ".join(f"{tid}{s}" for s in subtopics.get(tid, {})) or "none"
            sys.stderr.write(f"--show {spec}: topic {tid} has no sub-topic {sid} (sub-topics: {have})\n")
            return 1
        if lab and lab not in docs:
            sys.stderr.write(f"--show {spec}: no document labelled {lab!r} in this run\n")
            return 1
        show_specs.append((tid, sid, lab))

    print(f"\nDocuments read: {len(docs)}", end="")
    exp = cfg.get("expected_document_count")
    if args.formal_set and exp is not None:
        print(f" (formal set expects {exp}: {'equal' if len(docs) == exp else 'NOT EQUAL'})", end="")
    print()

    # --- the matrix -------------------------------------------------------
    hits = {label: {} for label in docs}
    hit_lines = {}  # (label, tid) -> list of (lineno, path, pattern, text)
    for label, lines in content.items():
        for tid in tids:
            hl = []
            for n, t, p in lines:
                pat = topics[tid].match(t)
                if pat:
                    hl.append((n, p, pat, t))
            hits[label][tid] = len(hl)
            hit_lines[(label, tid)] = hl

    out.current = "matrix"
    print("\n## Matrix: hit lines per topic and document\n")
    print("| Document | " + " | ".join(f"T{t}" for t in tids) + " |")
    print("|---|" + "---:|" * len(tids))
    for label in docs:
        print(f"| {label} | " + " | ".join(str(hits[label][t]) for t in tids) + " |")

    out.current = "pairs"
    gap = int(cfg.get("passage_gap", 3))

    def passages(hl):
        """Hit lines closer than `gap` lines (same capture) form one passage."""
        count, last = 0, None
        for n, p, _, _ in hl:
            if last is None or p != last[1] or n - last[0] > gap:
                count += 1
            last = (n, p)
        return count

    out.current = "passages"
    print(f"\n## Matrix: passages per topic and document (hit lines within {gap} lines merged)\n")
    print("| Document | " + " | ".join(f"T{t}" for t in tids) + " |")
    print("|---|" + "---:|" * len(tids))
    for label in docs:
        print(f"| {label} | " + " | ".join(str(passages(hit_lines[(label, t)])) for t in tids) + " |")

    out.current = "pairs"
    print("\n## Pairs per topic\n")
    print(f"A document speaks to a topic at {min_hits}+ hit line(s).\n")
    print("| Topic | Name | k | Documents that speak | Silent | k(k-1)/2 |")
    print("|---|---|---:|---|---|---:|")
    total = 0
    kvals = {}
    for tid in tids:
        speak = [l for l in docs if hits[l][tid] >= min_hits]
        silent = [l for l in docs if hits[l][tid] < min_hits]
        k = len(speak)
        kvals[tid] = k
        total += pairs(k)
        flag = " (above split threshold)" if threshold and pairs(k) > threshold else ""
        print(f"| {tid} | {topics[tid].name} | {k} | {', '.join(speak)} | "
              f"{', '.join(silent) or '—'} | {pairs(k)}{flag} |")
    recomputed = sum(pairs(k) for k in kvals.values())
    print(f"\n**Total pairs: {total}** "
          f"(recomputed from the k column: {' + '.join(str(pairs(kvals[t])) for t in tids)} = {recomputed})")

    unspoken = [l for l in docs if all(hits[l][t] < min_hits for t in tids)]
    print(f"\nDocuments that speak to no topic: {', '.join(unspoken) if unspoken else 'none'}")

    # --- sub-topic splits ------------------------------------------------------
    out.current = "splits"
    if subtopics:
        print("\n## Sub-topic splits\n")
        print("| Topic | Sub-topic | Name | k | Documents | k(k-1)/2 |")
        print("|---|---|---|---:|---|---:|")
        split_total = {}
        placed = {}  # tid -> set of labels that fall in at least one sub-topic
        for tid, subs in sorted(subtopics.items()):
            split_total[tid] = 0
            placed[tid] = set()
            for sid, st in subs.items():
                speak = []
                for label, hl in sub_hit_lines(content, hits, tid, st, min_hits).items():
                    speak.append(f"{label} ({len(hl)})")
                    placed[tid].add(label)
                k = len(speak)
                split_total[tid] += pairs(k)
                print(f"| {tid} | {sid} | {st.name} | {k} | {', '.join(speak) or '—'} | {pairs(k)} |")
        print()
        new_total = total
        for tid, st in split_total.items():
            members = [l for l in docs if hits[l][tid] >= min_hits]
            unplaced = [l for l in members if l not in placed[tid]]
            print(f"Topic {tid}: unsplit {pairs(kvals[tid])} pairs; split {st} pairs. "
                  f"Topic members in no sub-topic: {', '.join(unplaced) if unplaced else 'none'}.")
            if unplaced:
                status_box[0] = 2  # a split may not drop a document
            new_total += st - pairs(kvals[tid])
        print(f"\n**Total pairs with the splits applied: {new_total}**")

    # --- topic groups ----------------------------------------------------------
    out.current = "groups"
    if args.groups:
        split_pairs = {}
        for tid, subs in subtopics.items():
            s = 0
            for st in subs.values():
                s += pairs(len(sub_hit_lines(content, hits, tid, st, min_hits)))
            split_pairs[tid] = s
        print("\n## Topic groups: cells, passages and pairs summed\n")
        print("| Topics | Cells (documents x topics that speak) | Passages | Pairs, unsplit | Pairs, splits applied |")
        print("|---|---:|---:|---:|---:|")
        for grp in args.groups.split(","):
            lo, _, hi = grp.partition("-")
            span = [t for t in tids if int(lo) <= t <= int(hi or lo)]
            cells = sum(kvals[t] for t in span)
            psg = sum(passages(hit_lines[(l, t)]) for t in span for l in docs if hits[l][t] >= min_hits)
            unsplit = sum(pairs(kvals[t]) for t in span)
            split = sum(split_pairs.get(t, pairs(kvals[t])) for t in span)
            print(f"| {grp} | {cells} | {psg} | {unsplit} | {split} |")

    # --- companions -------------------------------------------------------------
    out.current = "companions"
    comp_cfg = cfg.get("companions") or {}
    comp_pairs = 0
    if args.formal_set and comp_cfg:
        print("\n## Companion datasheets (own-chip facts only)\n")
        rows = []
        for cname, c in comp_cfg.items():
            clines = []
            for cap in c.get("captures", []):
                p = Path(cap["path"])
                p = p if p.is_absolute() else root / p
                if not p.is_file():
                    missing.append((cname, p))
                    out.stream.write(f"- {cname}: capture `{rel(p)}` NOT FOUND\n")
                    continue
                got, nread = read_lines(p, tuple(cap["lines"]) if cap.get("lines") else None)
                clines.extend(got)
                print(f"- {cname} read from `{rel(p)}`: {nread} lines")
            board = c["board"]
            blines = [(n, t) for n, t, _ in content.get(board, [])]
            for tid, spec in (c.get("topics") or {}).items():
                ct = Topic(f"{cname}-{tid}", spec)
                ch = sum(1 for _, t in clines if ct.match(t))
                bh = sum(1 for _, t in blines if ct.match(t))
                pair = 1 if ch >= min_hits and bh >= min_hits else 0
                comp_pairs += pair
                rows.append(f"| {cname} | {board} | {tid} | {ch} | {bh} | {pair} |")
        print("\n| Companion | Board | Topic | Companion hits | Board hits | Pair |")
        print("|---|---|---|---:|---:|---:|")
        for r in rows:
            print(r)
        print(f"\nCompanion pairs: {comp_pairs}. "
              f"Formal pairs plus companion pairs: {total} + {comp_pairs} = {total + comp_pairs}")

    # --- marginal cells ---------------------------------------------------------
    out.current = "marginal"
    if args.marginal:
        print(f"\n## Marginal cells (1 to {args.marginal} hit lines): every hit line\n")
        for tid in tids:
            for label in docs:
                hl = hit_lines.get((label, tid), [])
                if 1 <= len(hl) <= args.marginal:
                    for n, p, pat, t in hl:
                        print(f"T{tid} {label}:{n}: {t.strip()[:150]}")

    # --- show -------------------------------------------------------------------
    out.current = "show"
    for tid, sid, lab in show_specs:
        if sid:
            listing = sub_hit_lines(content, hits, tid, subtopics[tid][sid], min_hits)
        else:
            listing = {l: hit_lines.get((l, tid), []) for l in docs}
        print(f"\n## Hit lines, topic {tid}{sid or ''}{' / ' + lab if lab else ''}\n")
        if lab and lab not in listing:
            print(f"({lab} does not speak to {tid}{sid or ''})")
        for label, hl in listing.items():
            if lab and label != lab:
                continue
            for n, p, pat, t in hl:
                print(f"{label}:{n}: [{pat}] {t.strip()[:160]}")

    status = status_box[0]

    # --- reach checks -------------------------------------------------------------
    out.current = "reach"
    window = int(cfg.get("reach_window", 2))
    if args.formal_set and cfg.get("reach_checks"):
        print(f"\n## Reach checks (a topic hit within {window} lines of each passage)\n")
        print("| Entry | Topic | Document | Passage found at | Nearest hit | Result |")
        print("|---|---|---|---|---|---|")
        for rc in cfg["reach_checks"]:
            tid = int(rc["topic"])
            for ps in rc["passages"]:
                label, needle = ps["doc"], ps["text"]
                lines = content.get(label)
                if lines is None:
                    print(f"| {rc['entry']} | {tid} | {label} | document not in the run | — | FAIL |")
                    status = 2
                    continue
                found = [(i, n) for i, (n, t, _) in enumerate(lines) if needle in t]
                if not found:
                    print(f"| {rc['entry']} | {tid} | {label} | text not found: `{needle}` | — | FAIL |")
                    status = 2
                    continue
                i, n = found[0]
                near = None
                for j in range(max(0, i - window), min(len(lines), i + window + 1)):
                    if topics[tid].match(lines[j][1]):
                        if near is None or abs(j - i) < abs(near - i):
                            near = j
                if near is None:
                    print(f"| {rc['entry']} | {tid} | {label} | :{n} | none | FAIL |")
                    status = 2
                else:
                    print(f"| {rc['entry']} | {tid} | {label} | :{n} | :{lines[near][0]} | PASS |")

    # --- controls -------------------------------------------------------------------
    out.current = "controls"
    print("\n## Controls\n")
    for ctl in cfg.get("controls") or []:
        p = Path(ctl["capture"])
        p = p if p.is_absolute() else root / p
        tid = int(ctl["topic"])
        if not p.is_file():
            print(f"- FAIL {ctl['name']}: capture `{rel(p)}` not found")
            status = 2
            continue
        n = sum(1 for _, t in read_lines(p, None)[0] if topics[tid].match(t))
        ok = n > 0 if ctl["expect"] == "positive" else n == 0
        want = "> 0" if ctl["expect"] == "positive" else "= 0"
        print(f"- {'PASS' if ok else 'FAIL'} {ctl['name']}: `{rel(p)}` topic {tid} = {n} (want {want})")
        if not ok:
            status = 2

    if args.self_test:
        out.current = "selftest"
        st_status = self_test(cfg, content, hits, topics, subtopics, min_hits, kvals)
        status = max(status, st_status)

    if missing and status == 0:
        status = 3
    return status


def self_test(cfg, content, hits, topics, subtopics, min_hits, kvals):
    """The tool's own checks; prints PASS/FAIL lines and returns 0 or 2."""
    print("\n## Self-test\n")
    fails = 0

    def report(ok, what):
        nonlocal fails
        print(f"- {'PASS' if ok else 'FAIL'} {what}")
        if not ok:
            fails += 1

    # 1. the --show parser: forms it must accept, forms it must refuse
    for spec, want in (("13", (13, None, None)), ("13a", (13, "a", None)),
                       ("13a:edge-mini-breakout", (13, "a", "edge-mini-breakout")),
                       ("8:silicon-doc", (8, None, "silicon-doc"))):
        try:
            got = parse_show(spec)
        except ValueError:
            got = "refused"
        report(got == want, f"parse_show({spec!r}) = {got} (want {want})")
    for spec in ("13A", "a13", "13ab", "", "13:", "8 a"):
        try:
            parse_show(spec)
            report(False, f"parse_show({spec!r}) accepted (want refused)")
        except ValueError:
            report(True, f"parse_show({spec!r}) refused")

    block = cfg.get("self_test") or {}
    if not block:
        report(False, "the topic file has no `self_test` block")
        return 2

    # 2. the split total, recomputed through sub_hit_lines, equals the recorded one
    total = sum(pairs(k) for k in kvals.values())
    for tid, subs in subtopics.items():
        total -= pairs(kvals[tid])
        total += sum(pairs(len(sub_hit_lines(content, hits, tid, st, min_hits))) for st in subs.values())
    want = block.get("split_total")
    report(total == want, f"split total through sub_hit_lines = {total} (recorded {want})")

    # 3. known passages each sub-topic listing must reach (positive), and
    #    documents it must not list (negative); a reach is a listed line within
    #    `window` lines of the line holding the text
    window = int(block.get("window", 0))
    for case in block.get("must_reach") or []:
        tid, sid, _ = parse_show(str(case["show"]))
        st = subtopics[tid][sid] if sid else topics[tid]
        if sid:
            listing = sub_hit_lines(content, hits, tid, st, min_hits).get(case["doc"], [])
        else:
            listing = [(n, p, None, t) for n, t, p in content.get(case["doc"], []) if topics[tid].match(t)]
        where = [n for n, t, _ in content.get(case["doc"], []) if case["text"] in t]
        if not where:
            report(False, f"{case['show']} {case['doc']}: text not found: {case['text']!r}")
            continue
        listed = [n for n, _, _, _ in listing]
        near = [m for m in listed if abs(m - where[0]) <= window]
        report(bool(near), f"{case['show']} reaches {case['doc']}:{where[0]} ({case['text']!r})"
                           f"{' at :' + str(near[0]) if near else ''}")
    for case in block.get("must_not_list") or []:
        tid, sid, _ = parse_show(str(case["show"]))
        listing = sub_hit_lines(content, hits, tid, subtopics[tid][sid], min_hits)
        report(case["doc"] not in listing, f"{case['show']} does not list {case['doc']}")

    print(f"\nSelf-test: {'CLEAN' if not fails else f'{fails} FAIL'}")
    return 2 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
