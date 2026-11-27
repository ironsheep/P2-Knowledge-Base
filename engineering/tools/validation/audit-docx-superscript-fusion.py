#!/usr/bin/env python3
"""
audit-docx-superscript-fusion.py — did the capture keep every superscript apart?

QUESTION
    A Word document prints a footnote mark, a table note number or an exponent as
    a superscript RUN. A text capture that drops the run's formatting joins the
    superscript onto the text before it, and the result reads as a different
    value: the boot-pattern header `P61` with footnote 1 becomes `P611`, the smart
    pin mode `00100` with note 1 becomes `001001`, the register `INA` with note 1
    becomes `INA1`. Nothing in the capture shows that a join happened.

    For one DOCX and the captures made from it, this tool asks: is every
    superscript run of the document carried in the captures as a marked token
    `^{text}`, and does any capture still carry it fused?

INPUTS
    docx        the source .docx (only `word/document.xml` is read: the body the
                captures are made from; headers, footers and footnotes.xml are
                not)
    captures    one or more capture files made from that DOCX (plain text,
                Markdown, a tables file; any UTF-8 text)

WHAT IS A SUPERSCRIPT RUN
    A `w:r` whose OWN `w:rPr` carries `w:vertAlign w:val="superscript"`. A
    `w:rPr` inside a `w:pPr` is the formatting of the paragraph mark, not a run,
    and is not counted; that is why `word/document.xml` shows more `vertAlign`
    elements than there are superscript runs. A run whose printed text is empty
    (deleted text, an empty run) is counted as examined and reported as
    unprintable, since no capture can carry it.

METHOD
    Every paragraph of the body (top level, in table cells, in nested tables) is
    rebuilt from the XML, each superscript token written as `^{text}`; a token
    is one superscript run or several adjacent ones (Word splits a mark such as
    `1` + superscript space into two runs). For each token a window is taken
    from its own paragraph: up to CONTEXT characters before the token and after
    it, never crossing the paragraph. Whitespace is collapsed in the window and
    in each capture before comparing, since captures render tabs, breaks and
    cell joins differently. The superscript runs found this way are counted
    against every superscript run in the XML; a run outside the walked
    paragraphs (a text box) is reported as NOT WALKED and fails the check.

    marked    the window, with its `^{...}` tokens, occurs in a capture at least
              as many times as there are runs sharing that window (the most in
              any one capture; a table carried by two captures is not counted
              twice);
    fused     the window with every `^{...}` replaced by its bare text occurs in
              a capture. Each such occurrence is listed with file:line.

    The tool parses the XML itself and does not import the walker that makes
    the captures, so a walker that marks wrongly cannot agree with it by
    sharing code.

OUTPUT
    The number of `w:r` elements and of superscript runs examined, how many are
    marked, then every token not marked (its paragraph location, its text, its
    run count and its fused context) and every fused occurrence (file:line and
    the fused text).
    Exit 0: every printable run is marked and no capture carries one fused.
    Exit 1: any run unmarked or not walked, or any fused occurrence.
    Exit 2: the inputs could not be read.

CONTROL
    The Hardware Manual's 2026-08-24 capture (`p2-hardware-manual-text.txt` and
    `complete-tables-reference.md` in `engineering/ingestion/sources/
    p2-hardware-manual/`) was made with no superscript marking. On it this tool
    must exit 1 and list every run, among them `P611 | P601 | P591` (Boot
    Pattern), `INA1` / `INB2` (Special-Purpose Registers), `Pin Output1`, `OE2`
    and `ADC, Pin 1x 3` (Pin Mode) and the ten smart-pin mode values of the
    Smart Pin Modes table. A run that passes here has been seen in a capture as
    `^{...}`; nothing else counts.

USAGE
    python3 engineering/tools/validation/audit-docx-superscript-fusion.py \\
        <docx> <capture> [<capture> ...] [--context N]
"""
import argparse
import re
import sys
import zipfile
from xml.etree import ElementTree as ET

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
CONTEXT = 14


def is_superscript_run(r):
    rpr = r.find(W + 'rPr')
    if rpr is None:
        return False
    va = rpr.find(W + 'vertAlign')
    return va is not None and va.get(W + 'val') == 'superscript'


def run_text(r):
    out = []
    for n in r.iter():
        if n.tag == W + 't':
            out.append(n.text or '')
        elif n.tag == W + 'tab':
            out.append('\t')
        elif n.tag in (W + 'br', W + 'cr'):
            out.append('\n')
    return ''.join(out)


def paragraph_pieces(p):
    """Return [(text, is_superscript)] for every run of paragraph p, in order.

    Descends through hyperlinks, insertions, smart tags and fields, but not
    into a nested paragraph (a text box), which is walked as its own paragraph.
    """
    pieces = []

    def visit(el):
        for ch in el:
            if ch.tag == W + 'r':
                pieces.append((run_text(ch), is_superscript_run(ch)))
            elif ch.tag in (W + 'p', W + 'tbl', W + 'pPr', W + 'rPr'):
                continue
            else:
                visit(ch)
    visit(p)
    return pieces


def all_paragraphs(root):
    """Every w:p in the body, in document order, with a location label."""
    body = root.find(W + 'body')
    out = []
    counters = {'para': 0, 'table': 0}

    def walk_tbl(tbl, label):
        for ri, tr in enumerate(tbl.findall(W + 'tr'), 1):
            for ci, tc in enumerate(tr.findall(W + 'tc'), 1):
                for pi, p in enumerate(tc.findall(W + 'p'), 1):
                    out.append((f'{label} r{ri} c{ci} p{pi}', p))
                for inner in tc.findall(W + 'tbl'):
                    counters['table'] += 1
                    walk_tbl(inner, f"table {counters['table']} (nested)")

    for child in body:
        if child.tag == W + 'p':
            counters['para'] += 1
            out.append((f"body paragraph {counters['para']}", child))
        elif child.tag == W + 'tbl':
            counters['table'] += 1
            walk_tbl(child, f"table {counters['table']}")
    return out


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def normalized_with_lines(text):
    """Collapse whitespace runs to one space; keep the line of each char."""
    chars, lines = [], []
    line = 1
    pending_space = False
    for ch in text:
        if ch.isspace():
            if ch == '\n':
                line += 1
            pending_space = bool(chars)
            continue
        if pending_space:
            chars.append(' ')
            lines.append(line)
            pending_space = False
        chars.append(ch)
        lines.append(line)
    return ''.join(chars), lines


def find_all(hay, needle, at_start=False, at_end=False):
    """Every offset of needle in hay.

    A window that reaches its paragraph's start (at_start) or end (at_end) must
    meet a non-alphanumeric character there in the capture too, so that a whole
    short cell such as `001001` is not found inside `C00001001`.
    """
    hits, i = [], hay.find(needle)
    while i >= 0:
        j = i + len(needle)
        ok = True
        if at_start and i > 0 and hay[i - 1].isalnum():
            ok = False
        if at_end and j < len(hay) and hay[j].isalnum():
            ok = False
        if ok:
            hits.append(i)
        i = hay.find(needle, i + 1)
    return hits


def tokens_of(pieces):
    """Rebuild a paragraph with superscript marking.

    Adjacent superscript runs form ONE token (Word splits a run wherever its
    revision id changes, so `1` and a following superscript space, or `1` and
    `0` of a footnote 10, are separate runs printing one mark). Returns the
    marked text and [(start, end, token_text, run_count)].
    """
    marked, spans = '', []
    i = 0
    while i < len(pieces):
        text, sup = pieces[i]
        if not sup:
            marked += text
            i += 1
            continue
        j, tok = i, ''
        while j < len(pieces) and pieces[j][1]:
            tok += pieces[j][0]
            j += 1
        start = len(marked)
        if tok:
            marked += '^{' + tok + '}'
        spans.append((start, len(marked), tok, j - i))
        i = j
    return marked, spans


def main():
    ap = argparse.ArgumentParser(
        description='List DOCX superscript runs a capture does not carry as ^{...}.')
    ap.add_argument('docx')
    ap.add_argument('captures', nargs='+')
    ap.add_argument('--context', type=int, default=CONTEXT,
                    help=f'characters of context each side (default {CONTEXT})')
    args = ap.parse_args()

    try:
        root = ET.fromstring(zipfile.ZipFile(args.docx).read('word/document.xml'))
    except (OSError, KeyError, zipfile.BadZipFile, ET.ParseError) as exc:
        print(f'ERROR: cannot read {args.docx}: {exc}')
        return 2
    caps = []
    for path in args.captures:
        try:
            with open(path, encoding='utf-8') as fh:
                caps.append((path,) + normalized_with_lines(fh.read()))
        except OSError as exc:
            print(f'ERROR: cannot read {path}: {exc}')
            return 2

    total_runs = sum(1 for _ in root.iter(W + 'r'))
    total_sup = sum(1 for r in root.iter(W + 'r') if is_superscript_run(r))
    toks = []          # (location, window, fused, text, runs, at_start, at_end)
    unprintable = []   # (location, runs)
    for loc, p in all_paragraphs(root):
        pieces = paragraph_pieces(p)
        if not any(s for _, s in pieces):
            continue
        marked, spans = tokens_of(pieces)
        for s, e, text, n in spans:
            if not text:
                unprintable.append((loc, n))
                continue
            a = max(0, s - args.context)
            b = min(len(marked), e + args.context)
            raw = marked[a:b]
            win = norm(raw)
            fused = norm(re.sub(r'\^\{([^}]*)\}', r'\1', raw))
            toks.append((loc, win, fused, text, n,
                         a == 0 or not marked[:a].strip(),
                         b == len(marked) or not marked[b:].strip()))

    def key(t):
        """(marked window, at_start, at_end): tokens that must be found alike."""
        return (t[1], t[5], t[6])

    need = {}
    for t in toks:
        need[key(t)] = need.get(key(t), 0) + 1
    have = {k: max(len(find_all(c[1], k[0], k[1], k[2])) for c in caps)
            for k in need}

    unmarked = [t for t in toks if have[key(t)] < need[key(t)]]
    fused_hits = []
    seen = set()
    for loc, win, fused, text, n, s0, e0 in toks:
        if (fused, s0, e0) in seen:
            continue
        seen.add((fused, s0, e0))
        for path, hay, lines in caps:
            for i in find_all(hay, fused, s0, e0):
                fused_hits.append((path, lines[i], fused))

    runs_printable = sum(t[4] for t in toks)
    runs_unmarked = sum(t[4] for t in unmarked)
    examined = runs_printable + sum(n for _, n in unprintable)
    print(f'DOCX            : {args.docx}')
    for path in args.captures:
        print(f'capture         : {path}')
    print(f'w:r elements    : {total_runs:,}')
    print(f'superscript runs in XML   : {total_sup}')
    print(f'superscript runs examined : {examined}')
    if examined != total_sup:
        print(f'  NOT WALKED    : {total_sup - examined} (outside body paragraphs '
              f'and table cells, e.g. a text box)')
    print(f'  printable     : {runs_printable} runs in {len(toks)} tokens '
          f'(adjacent superscript runs form one token)')
    print(f'  unprintable   : {examined - runs_printable}')
    print(f'  marked        : {runs_printable - runs_unmarked} of {runs_printable} runs')
    print(f'  unmarked      : {runs_unmarked} runs in {len(unmarked)} tokens')
    print(f'fused occurrences in captures : {len(fused_hits)}')

    if unprintable:
        print('\nUNPRINTABLE superscript runs (no text to carry):')
        for loc, n in unprintable:
            print(f'  {loc} ({n} run(s))')
    if unmarked:
        print('\nUNMARKED tokens (location | token | runs | fused context):')
        for loc, win, fused, text, n, _, _ in unmarked:
            print(f'  {loc} | {text!r} | {n} | {fused}')
    if fused_hits:
        print('\nFUSED occurrences (file:line | fused context):')
        for path, line, fused in fused_hits:
            print(f'  {path}:{line} | {fused}')

    if unmarked or fused_hits or examined != total_sup:
        print('\nFAIL: superscript runs are not all carried as ^{...}.')
        return 1
    print('\nPASS: every printable superscript run is carried as ^{...}; '
          'none fused.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
