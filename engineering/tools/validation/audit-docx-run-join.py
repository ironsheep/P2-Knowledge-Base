#!/usr/bin/env python3
"""
audit-docx-run-join.py — does the capture show a separator the DOCX does not hold?

QUESTION
    A Word paragraph or table cell is stored as RUNS (`w:r`). Word starts a new
    run wherever formatting, a revision id or a spell-check mark changes, so a
    value such as `%01_11` can be stored as the runs `01_1` and `1`. A capture
    made by a walker that puts a separator between runs reads `01_1 1`: a value
    that does not exist, with nothing in the capture to say a join happened.
    The reverse also occurs: the DOCX holds a space at a run boundary and the
    capture shows the two words joined.

    For one DOCX and one capture made from it, this tool asks: at every run
    boundary inside a paragraph or cell, does the capture show a separator
    where the DOCX holds none, or no separator where the DOCX holds one?

INPUTS
    docx        the source .docx (only `word/document.xml` is read)
    capture     a text capture made from that DOCX, in document order (any
                UTF-8 text in which each paragraph's text is carried on one
                line or across consecutive lines, cells joined by ` | ` or
                tabs)
    --decode-entities   decode HTML entities in the capture (`&amp;` `&lt;`
                `&gt;` `&quot;` `&#NN;`) before comparing. The 2026-06-10
                capture of the Spin2 v55 document carries them; a capture
                made by docx_walk.py does not, and must not be decoded, since
                a literal `&amp;` in the document would be altered.
    --tokens PATH       also write the capture as a token stream, one token per
                line: the capture (entities decoded when --decode-entities is
                given) split on whitespace, with every token that is only a
                table pipe `|` dropped. Two captures of one DOCX are compared
                by diffing their streams.
    --report PATH       also write the hit list to PATH (the same rows that are
                printed; the printed list can be long).
    --strip-markers     with --tokens, also remove the structure markers the
                `docx_walk.py` text forms write around content: the
                `[[DOCX TEXT: ...]]` header line and `[[IMAGE xN]]` lines;
                from the tagged form the `### [Style]` prefix, `[[TABLE n]]
                rows=R cols=C` / `[[/TABLE n]]` lines (nested likewise) and
                `[[SEE TABLE n]]` references; from the banner form the
                `=== TABLE n ===` and `--- table n rRcC ---` lines and the
                `[tn rRcC] ` prefix of a cell. Nothing else is removed (the
                tagged form's ` / ` between a cell's paragraphs is content to
                this tool and stays as a token).

METHOD
    Every `w:p` of `word/document.xml` (body, table cells, nested tables, text
    boxes) is taken in document order. Its runs' printed text (`w:t`, tab,
    break) is concatenated and whitespace is collapsed, giving the visible
    characters and, between each two of them, a GAP: whether the DOCX holds
    whitespace there and whether a run boundary lies in it.
    The paragraph is then searched for in the capture (whitespace collapsed,
    entities decoded if asked), moving forward from where the previous
    paragraph matched. The search pattern is the paragraph's own text with a
    free optional space at every gap that holds a run boundary. The match
    shows, for each such gap, whether the capture has a space there:
      SEPARATOR   the DOCX holds no whitespace at the boundary, the capture
                  shows a space (the `01_1 1` case);
      JOIN        the DOCX holds whitespace at the boundary, the capture shows
                  none.
    A paragraph that cannot be found is reported as UNMATCHED and fails the
    run: a paragraph that cannot be located has not been checked. A paragraph
    found only before the current position (a nested table is written after
    its parent) is counted as matched out of order. A paragraph with no run
    boundary between visible characters cannot hold a hit and is counted, not
    searched.
    The tool parses the XML itself and does not import the walker that makes
    the captures.

OUTPUT
    The `w:p` elements counted in the XML, the paragraphs examined (the same
    number; every `w:p` falls in exactly one class: no visible text / no run
    boundary / matched / matched out of order / unmatched), the `w:r` elements
    and the run boundaries, then each hit: its number, capture line, the
    location in the DOCX, the token as the DOCX reads and as the capture
    reads, and the text before and after it.
    Exit 0: no hit and every paragraph with a boundary found.
    Exit 1: any hit or any unmatched paragraph.
    Exit 2: the inputs could not be read.

CONTROL
    `engineering/ingestion/sources/spin2-v55/spin2-v55-text.txt` (first
    produced 2026-06-10) was made by a walker that put a separator at run
    boundaries. Run with --decode-entities, this tool must exit 1 and list
    `01_1 1` (the DOCX reads `01_11`) at capture lines 1713 and 1738. A tool
    that does not list both has not been shown to detect the defect and is not
    to be trusted on any other capture. The paragraph count it prints must
    equal the number of `<w:p>` / `<w:p ` start tags in the unzipped
    `word/document.xml` (counted separately, `grep -o '<w:p[ >]'`).

USAGE
    python3 engineering/tools/validation/audit-docx-run-join.py \\
        <docx> <capture> [--decode-entities] [--tokens PATH [--strip-markers]]
"""
import argparse
import html
import os
import re
import sys
import zipfile
from xml.etree import ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx_xml_common import W, located_paragraphs, normalized_with_lines  # noqa: E402

CONTEXT = 24
ENTITY = re.compile(r'&(?:[A-Za-z][A-Za-z0-9]*|#[0-9]+|#[xX][0-9A-Fa-f]+);')


def decode_entities(text):
    return ENTITY.sub(lambda m: html.unescape(m.group(0)), text)


def run_text(el, out):
    """Printed text under el (w:t, tab, break), not entering a nested w:p."""
    for n in el:
        if n.tag == W + 't':
            out.append(n.text or '')
        elif n.tag == W + 'tab':
            out.append('\t')
        elif n.tag in (W + 'br', W + 'cr'):
            out.append('\n')
        elif n.tag == W + 'p':
            continue
        else:
            run_text(n, out)
    return out


def paragraph_runs(p):
    """One printed string per w:r of paragraph p, in order (nested w:p excluded)."""
    runs = []

    def visit(el):
        for ch in el:
            if ch.tag == W + 'r':
                runs.append(''.join(run_text(ch, [])))
            elif ch.tag in (W + 'p', W + 'pPr', W + 'tbl'):
                continue
            else:
                visit(ch)
    visit(p)
    return runs


def locations(root):
    """{id(w:p): label} for body paragraphs and table cells, in document order."""
    return {id(p): label for label, p in located_paragraphs(root)}


def shape(runs):
    """Visible characters and the gap before each one after the first.

    Returns (chars, gaps, boundaries): gaps[i] is (space, boundary) for the gap
    between chars[i] and chars[i + 1]: whether the DOCX holds whitespace there
    (any run of whitespace collapses to one) and whether a run boundary lies in
    it. boundaries counts every boundary between two runs of printed text.
    """
    raw, owner = '', []
    for k, t in enumerate(runs):
        raw += t
        owner.extend([k] * len(t))
    chars, gaps = [], []
    space = boundary = False
    boundaries = 0
    for i, ch in enumerate(raw):
        if i and owner[i] != owner[i - 1]:
            boundaries += 1
            if chars:
                boundary = True
        if ch.isspace():
            if chars:
                space = True
            continue
        if chars:
            gaps.append((space, boundary))
        space = boundary = False
        chars.append(ch)
    return chars, gaps, boundaries


def docx_text(chars, gaps):
    out = [chars[0]] if chars else []
    for i, (sp, _) in enumerate(gaps):
        out.append(' ' if sp else '')
        out.append(chars[i + 1])
    return ''.join(out)


def pattern_of(chars, gaps):
    """Regex for the paragraph, a capture group at every gap holding a boundary,
    and the gap index each group stands for."""
    parts, groups = [], []
    for i, ch in enumerate(chars):
        if i:
            sp, bd = gaps[i - 1]
            if bd:
                parts.append('( ?)')
                groups.append(i - 1)
            elif sp:
                parts.append(' ')
        parts.append(re.escape(ch))
    return re.compile(''.join(parts)), groups


def word_span(chars, gaps, g):
    """Indices [a, b] of the whitespace-delimited word(s) round gap g, running
    to the nearest gap that holds whitespace on each side."""
    a = g
    while a > 0 and not gaps[a - 1][0]:
        a -= 1
    b = g + 1
    while b < len(chars) - 1 and not gaps[b][0]:
        b += 1
    return a, b


def token_stream(text, strip):
    if strip:
        text = re.sub(r'\A\[\[DOCX TEXT:[^\n]*\n', '', text)
        text = re.sub(r'(?m)^### \[[^\]\n]*\] ?', '', text)
        text = re.sub(r'(?m)^\[\[/?(?:NESTED )?TABLE \d+\]\][^\n]*$', '', text)
        text = re.sub(r'(?m)^\[\[IMAGE x\d+\]\]$', '', text)
        text = re.sub(r'\[\[SEE TABLE \d+\]\]', '', text)
        text = re.sub(r'(?m)^=== (?:NESTED )?TABLE \d+ ===$', '', text)
        text = re.sub(r'(?m)^--- table \d+ r\d+c\d+ ---$', '', text)
        text = re.sub(r'(?m)^\[t\d+ r\d+c\d+\] ?', '', text)
    return [t for t in text.split() if t != '|']


def main():
    ap = argparse.ArgumentParser(
        description='List run boundaries where a capture shows a separator '
                    '(or a join) the DOCX does not hold.')
    ap.add_argument('docx')
    ap.add_argument('capture')
    ap.add_argument('--decode-entities', action='store_true')
    ap.add_argument('--tokens', metavar='PATH')
    ap.add_argument('--strip-markers', action='store_true')
    ap.add_argument('--report', metavar='PATH')
    args = ap.parse_args()

    try:
        root = ET.fromstring(zipfile.ZipFile(args.docx).read('word/document.xml'))
        with open(args.capture, encoding='utf-8') as fh:
            raw_capture = fh.read()
    except (OSError, KeyError, zipfile.BadZipFile, ET.ParseError) as exc:
        print(f'ERROR: cannot read inputs: {exc}')
        return 2
    capture = decode_entities(raw_capture) if args.decode_entities else raw_capture

    if args.tokens:
        toks = token_stream(capture, args.strip_markers)
        with open(args.tokens, 'w', encoding='utf-8') as fh:
            fh.write('\n'.join(toks) + '\n')

    hay, lines = normalized_with_lines(capture)
    labels = locations(root)

    paras = list(root.iter(W + 'p'))
    total_runs = sum(1 for _ in root.iter(W + 'r'))
    classes = {'empty': 0, 'single': 0, 'matched': 0, 'out_of_order': 0, 'unmatched': 0}
    boundaries_all = gaps_all = 0
    hits, unmatched = [], []
    cursor = 0
    for n, p in enumerate(paras, 1):
        chars, gaps, boundaries = shape(paragraph_runs(p))
        boundaries_all += boundaries
        if not chars:
            classes['empty'] += 1
            continue
        nb = sum(1 for g in gaps if g[1])
        gaps_all += nb
        if not nb:
            classes['single'] += 1
            continue
        pat, groups = pattern_of(chars, gaps)
        m = pat.search(hay, cursor)
        if m:
            classes['matched'] += 1
            cursor = m.end()
        else:
            m = pat.search(hay)
            if m:
                classes['out_of_order'] += 1
            else:
                classes['unmatched'] += 1
                unmatched.append((n, labels.get(id(p), 'unlabelled w:p'),
                                  docx_text(chars, gaps)[:70]))
                continue
        loc = labels.get(id(p), 'unlabelled w:p')
        text = docx_text(chars, gaps)
        # offset of each visible char in the docx text, to cut the token and its context
        offs, pos = [], 0
        for i in range(len(chars)):
            if i:
                pos += 1 if gaps[i - 1][0] else 0
            offs.append(pos)
            pos += 1
        # what the capture shows at each gap that holds a boundary
        shown = {g: m.group(k + 1) == ' ' for k, g in enumerate(groups)}
        words = {}
        for k, g in enumerate(groups):
            if shown[g] != gaps[g][0]:
                words.setdefault(word_span(chars, gaps, g), []).append(g)
        for (a, b), gs in words.items():
            docx_reads, cap_reads = chars[a], chars[a]
            for i in range(a, b):
                sp = gaps[i][0]
                docx_reads += (' ' if sp else '') + chars[i + 1]
                cap_reads += (' ' if shown.get(i, sp) else '') + chars[i + 1]
            ts, te = offs[a], offs[b] + 1
            at = m.start(groups.index(gs[0]) + 1)
            line = lines[min(max(at - 1, 0), len(lines) - 1)]
            kind = ('SEPARATOR' if any(shown[g] for g in gs) else 'JOIN')
            hits.append((kind, line, loc, n, docx_reads, cap_reads,
                         text[max(0, ts - CONTEXT):ts], text[te:te + CONTEXT], len(gs)))

    examined = sum(classes.values())
    print(f'DOCX            : {args.docx}')
    print(f'capture         : {args.capture}'
          f'{"  (entities decoded)" if args.decode_entities else ""}')
    print(f'w:p elements in word/document.xml (root.iter) : {len(paras):,}')
    print(f'paragraphs examined                           : {examined:,}'
          f'{"" if examined == len(paras) else "  MISMATCH"}')
    print(f'  no visible text                : {classes["empty"]:,}')
    print(f'  no run boundary in the text    : {classes["single"]:,}')
    print(f'  boundary, found in order       : {classes["matched"]:,}')
    print(f'  boundary, found out of order   : {classes["out_of_order"]:,}')
    print(f'  boundary, NOT FOUND            : {classes["unmatched"]:,}')
    print(f'w:r elements                     : {total_runs:,}')
    print(f'run boundaries between printed runs : {boundaries_all:,}'
          f' ({gaps_all:,} gaps between visible characters carry one)')
    sep = sum(1 for h in hits if h[0] == 'SEPARATOR')
    print(f'hits (tokens with a differing gap) : {len(hits)}'
          f' ({sep} with a separator the DOCX does not hold, {len(hits) - sep} with a join of a DOCX space;'
          f' {sum(h[8] for h in hits)} gaps)')
    if args.tokens:
        print(f'token stream                     : {args.tokens}')

    if hits:
        rows = ['HITS (n | kind | capture line | location | DOCX reads | capture reads | '
                'before | after | gaps in the token):']
        for i, (kind, line, loc, n, dr, cr, before, after, ng) in enumerate(hits, 1):
            rows.append(f'  {i} | {kind} | :{line} | {loc} (w:p {n}) | {dr!r} | {cr!r} | '
                        f'{before!r} | {after!r} | {ng}')
        print('\n' + '\n'.join(rows))
        if args.report:
            with open(args.report, 'w', encoding='utf-8') as fh:
                fh.write('\n'.join(rows) + '\n')
    if unmatched:
        print('\nNOT FOUND in the capture (w:p | location | text):')
        for n, loc, text in unmatched:
            print(f'  w:p {n} | {loc} | {text!r}')

    if hits or unmatched or examined != len(paras):
        print('\nFAIL: the capture differs from the DOCX at a run boundary, '
              'or a paragraph could not be checked.')
        return 1
    print('\nPASS: no run boundary shows a separator or a join the DOCX does not hold; '
          'every paragraph with a boundary was found.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
