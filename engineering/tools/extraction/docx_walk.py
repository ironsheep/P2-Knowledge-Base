#!/usr/bin/env python3
"""Walk a .docx in DOCUMENT ORDER, emitting paragraphs and tables.

Why this exists: a naive DOCX table walk iterates `//w:tbl` at the body level and
silently drops a table nested inside a table CELL. On the P2 Hardware Manual, 4 of
53 tables were nested that way -- and the pin drive ladder was in one of them. So
this walker recurses into cells and reports nesting depth.

It also preserves DOCUMENT ORDER (a paragraph between two tables stays between
them), which a two-pass "all paragraphs then all tables" extraction destroys.

QUESTION (the CLI)
    What does `word/document.xml` of this DOCX print, in order, and what does a
    capture of it look like when nothing is lost?

INPUTS
    docx                 the source .docx (only `word/document.xml` is read)
    --mark-superscript   write every superscript run as `^{text}`. A run is
                         superscript when its OWN `w:rPr` carries
                         `w:vertAlign w:val="superscript"`; adjacent superscript
                         runs are one token. Without it a footnote mark is joined
                         onto the text before it (`P61` + note 1 reads `P611`).
                         An exponent (`2^{n}`) is marked the same way: the walker
                         does not decide what a superscript means.

MODES (any combination; with none, the paragraph/table counts are printed)
    --digest             print a sha256 over the walk() items (see digest()).
    --text-out PATH      plain ordered text, in the form --text-form names.
    --text-form tagged   (default; the form of p2-hardware-manual-text.txt)
                         each paragraph on its own line, a
                         styled paragraph as `### [Style] text` after a blank
                         line, `[[IMAGE xN]]` after a paragraph holding N
                         drawings, each table as `[[TABLE n]] rows=R cols=C`
                         ... `[[/TABLE n]]` with cells joined ` | ` and a cell's
                         paragraphs joined ` / `, a nested table after its parent
                         as `[[NESTED TABLE n]]`, referenced from its cell as
                         `[[SEE TABLE n]]`. A merged cell (`w:gridSpan`) is
                         padded with empty cells right after it.
    --text-form banner   (the form of pasm2-manual-text.txt) each paragraph as
                         written, with no style marker; each table after a blank
                         line as `=== TABLE n ===` and its rows, cells joined
                         ` | `, each row's real cells first and empty cells after
                         them up to the table's grid width; a table holding any
                         multi-line cell is written cell by cell instead, a
                         one-line cell as `[tn rRcC] text` and a multi-line cell
                         as `--- table n rRcC ---` followed by its lines.
    --md-out PATH        Markdown (the form of complete-pasm2-manual-reference.md):
                         headings as `#` x (level+1), blank paragraphs dropped,
                         monospace paragraphs fenced, each table inline as
                         `**Table n**` and a pipe table padded as in the banner
                         text form, or cell by cell as `*rRcC:* text`, a
                         multi-line cell fenced.
    --tables-out PATH    tables only, each under `## Table n — R rows × C cols`
                         as a pipe table, nested ones marked as such, padded as
                         in the tagged text form.
    A cell's text in the banner and Markdown forms is walk_table()'s; the tagged
    and tables forms keep a cell's internal spacing (see cell_text()).

CONTROL
    walk() must yield the same items with the new flags off as it did before
    they existed: `--digest` on a DOCX is a fixed value for this code, and it
    must CHANGE when `--mark-superscript` is added on a document that has
    superscript runs (the Hardware Manual has 49). A digest that does not
    change means the flag marks nothing.
    Each capture form, rendered with --mark-superscript off, reproduces the
    capture on disk it is named after, apart from its header lines (`diff`):
    a form change that alters a capture shows there first.
    The marking itself is checked from outside, by
    `engineering/tools/validation/audit-docx-superscript-fusion.py`, which
    parses the XML on its own.
"""
import sys, zipfile, re
from xml.etree import ElementTree as ET

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'

def is_superscript_run(r):
    """True when this w:r's own w:rPr sets vertAlign superscript."""
    rpr = r.find(W+'rPr')
    if rpr is None: return False
    va = rpr.find(W+'vertAlign')
    return va is not None and va.get(W+'val') == 'superscript'

def _pieces(el, sup, out):
    """(text, superscript) for each w:t / w:tab / w:br / w:cr under el, in order."""
    for n in el:
        if n.tag == W+'r':
            _pieces(n, is_superscript_run(n), out)
        elif n.tag == W+'t':
            out.append((n.text or '', sup))
        elif n.tag == W+'tab':
            out.append(('\t', sup))
        elif n.tag in (W+'br', W+'cr'):
            out.append(('\n', sup))
        else:
            _pieces(n, sup, out)
    return out

def text_of(el, mark_superscript=False):
    """Concatenate w:t runs, honouring tabs and breaks."""
    if mark_superscript:
        out, tok = [], None
        for text, sup in _pieces(el, False, []):
            if sup:
                tok = (tok or '') + text
                continue
            if tok:
                out.append('^{' + tok + '}')
            tok = None
            out.append(text)
        if tok:
            out.append('^{' + tok + '}')
        return ''.join(out)
    out = []
    for n in el.iter():
        if n.tag == W+'t':
            out.append(n.text or '')
        elif n.tag == W+'tab':
            out.append('\t')
        elif n.tag in (W+'br', W+'cr'):
            out.append('\n')
    return ''.join(out)

def style_of(p):
    ps = p.find(W+'pPr')
    if ps is None: return ''
    s = ps.find(W+'pStyle')
    return (s.get(W+'val') or '') if s is not None else ''

def heading_level(style):
    m = re.match(r'(?:Heading|heading)(\d)', style or '')
    return int(m.group(1)) if m else None

def is_monospace(p):
    """A run in a monospace face is a code signal."""
    for r in p.iter(W+'rPr'):
        f = r.find(W+'rFonts')
        if f is not None:
            for a in ('ascii','hAnsi','cs'):
                v = f.get(W+a) or ''
                if any(k in v.lower() for k in ('courier','consolas','mono','lucida console')):
                    return True
    return False

def walk_table(tbl, depth=0, mark_superscript=False):
    """Yield ('table', rows, depth) for this table AND every table nested in a cell.

    Cell text KEEPS its internal newlines. This is not cosmetic: in the Silicon Doc
    one cell holds the entire PASM2 instruction encoding listing -- 636 lines,
    32,199 chars. Collapsing whitespace inside a cell (the obvious way to make a
    markdown row) destroys the most important reference content in the document and
    leaves it un-greppable line by line, while the table COUNT still reads 48/48.
    Callers decide how to render a multi-line cell; the walker must not decide for
    them by throwing the structure away.
    """
    rows, nested = [], []
    for tr in tbl.findall(W+'tr'):
        cells = []
        for tc in tr.findall(W+'tc'):
            # one entry per direct paragraph, newlines preserved between them
            ct = '\n'.join(text_of(p, mark_superscript).rstrip() for p in tc.findall(W+'p'))
            # collapse runs of spaces/tabs, but NEVER newlines
            ct = re.sub(r'[ \t]+', ' ', ct).strip()
            cells.append(ct)
            # a table INSIDE this cell -- the case a naive walk loses
            for inner in tc.findall(W+'tbl'):
                nested.append(inner)
        rows.append(cells)
    yield ('table', rows, depth)
    for inner in nested:
        yield from walk_table(inner, depth+1, mark_superscript)

def walk(docx, mark_superscript=False):
    z = zipfile.ZipFile(docx)
    root = ET.fromstring(z.read('word/document.xml'))
    body = root.find(W+'body')
    for child in body:
        if child.tag == W+'p':
            yield ('para', text_of(child, mark_superscript), style_of(child), is_monospace(child))
        elif child.tag == W+'tbl':
            yield from walk_table(child, 0, mark_superscript)

def digest(items):
    """sha256 over the repr of each walk() item, one per line, in order."""
    import hashlib
    h = hashlib.sha256()
    for item in items:
        h.update(repr(item).encode('utf-8'))
        h.update(b'\n')
    return h.hexdigest()

# ---------------------------------------------------------------------------
# Capture forms. These read the same XML as walk() but keep what a capture
# shows and walk() does not carry: a cell's paragraphs as written (spacing
# intact), where a nested table sits in its cell, merged-cell spans, and the
# drawings in a paragraph. walk() itself is not changed by them.
# ---------------------------------------------------------------------------

def _span(tc):
    pr = tc.find(W+'tcPr')
    g = pr.find(W+'gridSpan') if pr is not None else None
    try:
        return max(1, int(g.get(W+'val'))) if g is not None else 1
    except (TypeError, ValueError):
        return 1

def _number_tables(tbl, numbers):
    """Number this table and its nested tables in walk_table()'s order."""
    numbers[id(tbl)] = len(numbers) + 1
    for inner in [t for tr in tbl.findall(W+'tr') for tc in tr.findall(W+'tc')
                  for t in tc.findall(W+'tbl')]:
        _number_tables(inner, numbers)

def _full_table(tbl, depth, numbers, mark):
    """Yield ('table', number, depth, cols, rows); a cell is a list of parts,
    each ('p', text) or ('see', nested table number), in cell order, and the
    padding that follows a merged cell to fill its span is None."""
    rows, nested = [], []
    for tr in tbl.findall(W+'tr'):
        cells = []
        for tc in tr.findall(W+'tc'):
            parts = []
            for ch in tc:
                if ch.tag == W+'p':
                    parts.append(('p', text_of(ch, mark)))
                elif ch.tag == W+'tbl':
                    parts.append(('see', numbers[id(ch)]))
                    nested.append(ch)
            cells.append(parts)
            cells.extend(None for _ in range(_span(tc) - 1))
        rows.append(cells)
    cols = max((len(r) for r in rows), default=0)
    yield ('table', numbers[id(tbl)], depth, cols, rows)
    for inner in nested:
        yield from _full_table(inner, depth+1, numbers, mark)

def walk_full(docx, mark_superscript=False):
    """Document order, for the capture forms:
    ('para', text, style, monospace, drawings) and the tables of _full_table()."""
    root = ET.fromstring(zipfile.ZipFile(docx).read('word/document.xml'))
    body = root.find(W+'body')
    numbers = {}
    for child in body:
        if child.tag == W+'tbl':
            _number_tables(child, numbers)
    for child in body:
        if child.tag == W+'p':
            yield ('para', text_of(child, mark_superscript), style_of(child),
                   is_monospace(child), sum(1 for _ in child.iter(W+'drawing')))
        elif child.tag == W+'tbl':
            yield from _full_table(child, 0, numbers, mark_superscript)

def cell_text(parts):
    """A cell's non-blank lines (paragraphs, and lines broken inside one) joined
    ' / ', a nested table as [[SEE TABLE n]]; the joined cell is stripped at its
    ends only, so spacing inside it (aligned columns) is kept."""
    out = []
    for kind, v in parts or ():
        if kind == 'see':
            out.append(f'[[SEE TABLE {v}]]')
        else:
            out.extend(line for line in v.split('\n') if line.strip())
    return ' / '.join(out).strip()

def _row(cells):
    return ' | '.join(cell_text(c) for c in cells)

def render_text(items):
    lines = []
    for it in items:
        if it[0] == 'para':
            _, text, style, _mono, drawings = it
            s = text
            if style:
                t = text.rstrip()
                s = f'\n### [{style}]' + (f' {t}' if t else '')
            if drawings:
                s += f'\n[[IMAGE x{drawings}]]'
            lines.append(s)
        else:
            _, n, depth, cols, rows = it
            tag = 'NESTED TABLE' if depth else 'TABLE'
            block = [f'\n[[{tag} {n}]] rows={len(rows)} cols={cols}']
            block += [_row(r) for r in rows]
            block.append(f'[[/{tag} {n}]]\n')
            lines.append('\n'.join(block))
    return '\n'.join(lines)

def _pipe_table(rows, cols):
    if not rows:
        return []
    out = ['| ' + _row(rows[0]) + ' |', '|' + '---|' * cols]
    out += ['| ' + _row(r) + ' |' for r in rows[1:]]
    return out

# ---------------------------------------------------------------------------
# The banner forms (`=== TABLE n ===` text, `**Table n**` Markdown). A cell is
# written as walk_table() holds it: its paragraphs right-stripped and joined by
# newlines, spaces and tabs collapsed, the whole stripped. A table that holds
# any multi-line cell is written cell by cell, each real cell numbered in its
# row as walk_table() counts it (padding is not counted), so no line of a cell
# is joined onto another; any other table is written row by row, each row's
# real cells first and empty cells after them up to the table's grid width.
# ---------------------------------------------------------------------------

def _plain_cell(parts):
    if parts is None:
        return None
    ct = '\n'.join(v.rstrip() for kind, v in parts if kind == 'p')
    return re.sub(r'[ \t]+', ' ', ct).strip()

def _plain_rows(rows):
    """Each row as [(cell text or None for padding)]."""
    return [[_plain_cell(c) for c in r] for r in rows]

def _padded_at_end(row, cols):
    """The row's real cells in order, then empty cells up to cols."""
    real = [c for c in row if c is not None]
    return real + [''] * (cols - len(real))

def _multiline(rows):
    return any(c and '\n' in c for r in rows for c in r)

def _by_cell(rows):
    """(row number, cell number, text) for each non-empty real cell."""
    for ri, r in enumerate(rows, 1):
        for ci, c in enumerate([c for c in r if c is not None], 1):
            if c:
                yield ri, ci, c

def render_text_banner(items):
    lines = []
    for it in items:
        if it[0] == 'para':
            _, text, _style, _mono, drawings = it
            lines.append(text + (f'\n[[IMAGE x{drawings}]]' if drawings else ''))
            continue
        _, n, depth, cols, rows = it
        rows = _plain_rows(rows)
        tag = 'NESTED TABLE' if depth else 'TABLE'
        block = [f'\n=== {tag} {n} ===']
        if _multiline(rows):
            for ri, ci, c in _by_cell(rows):
                if '\n' in c:
                    block += [f'--- table {n} r{ri}c{ci} ---', c]
                else:
                    block.append(f'[t{n} r{ri}c{ci}] {c}')
        else:
            block += [' | '.join(_padded_at_end(r, cols)) for r in rows]
        lines.append('\n'.join(block))
    return '\n'.join(lines)

def render_md(items, header):
    """Headings as `#` x (level+1); a blank paragraph is dropped; a monospace
    paragraph is fenced, right-stripped; any other paragraph is stripped. An
    empty pipe-table cell is one space; a cell-by-cell table ends with a blank
    line more than a pipe table."""
    lines = list(header)
    for it in items:
        if it[0] == 'para':
            _, text, style, mono, drawings = it
            lvl = heading_level(style)
            if lvl:
                s = '\n' + '#' * min(lvl + 1, 6) + ' ' + text.strip() + '\n'
            elif not text.strip():
                s = None
            elif mono:
                s = '```\n' + text.rstrip() + '\n```'
            else:
                s = text.strip()
            if drawings:
                s = ('' if s is None else s + '\n') + f'[[IMAGE x{drawings}]]'
            if s is not None:
                lines.append(s)
            continue
        _, n, depth, cols, rows = it
        rows = _plain_rows(rows)
        head = f'**Table {n}**' + ('  _(nested inside a cell of another table)_' if depth else '')
        block = ['', head, '']
        if _multiline(rows):
            for ri, ci, c in _by_cell(rows):
                if '\n' in c:
                    block += [f'*r{ri}c{ci}:*', '```', c, '```', '']
                else:
                    block += [f'*r{ri}c{ci}:* {c}', '']
            block.append('')
        elif rows:
            row = lambda r: '| ' + ' | '.join(c or ' ' for c in _padded_at_end(r, cols)) + ' |'
            block += [row(rows[0]), '|' + '---|' * cols]
            block += [row(r) for r in rows[1:]]
            block.append('')
        lines.append('\n'.join(block))
    out = '\n'.join(lines)
    return out if out.endswith('\n') else out + '\n'

def _stem(docx_name):
    return docx_name[:-5] if docx_name.lower().endswith('.docx') else docx_name

def render_tables(items, docx_name, mark):
    tables = [it for it in items if it[0] == 'table']
    top = sum(1 for t in tables if t[2] == 0)
    out = [f'# {_stem(docx_name)} — All Tables, DOCX-extracted', '',
           f'Source: `{docx_name}` (`word/document.xml`).',
           f'{len(tables)} tables total ({top} top-level in body order; the remainder '
           f'are nested inside a cell and referenced as `[[SEE TABLE n]]`).']
    if mark:
        out.append('Superscript runs (footnote marks, exponents) are written `^{...}`.')
    out.append('')
    for _, n, depth, cols, rows in tables:
        nest = '  _(nested inside a cell of another table)_' if depth else ''
        out += [f'## Table {n} — {len(rows)} rows × {cols} cols{nest}', '']
        out += _pipe_table(rows, cols) + ['']
    return '\n'.join(out)

def _write(path, text):
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(text)
    print(f'  wrote           : {path}')

def main(argv):
    import argparse, os
    ap = argparse.ArgumentParser(description='Walk a .docx in document order.')
    ap.add_argument('docx')
    ap.add_argument('--digest', action='store_true',
                    help='print a sha256 over the walk() items')
    ap.add_argument('--mark-superscript', action='store_true',
                    help='write each superscript run as ^{text}')
    ap.add_argument('--text-out', metavar='PATH', help='plain ordered text')
    ap.add_argument('--text-form', choices=('tagged', 'banner'), default='tagged',
                    help='form of --text-out (default tagged)')
    ap.add_argument('--md-out', metavar='PATH', help='Markdown with inline tables')
    ap.add_argument('--tables-out', metavar='PATH', help='tables only, as Markdown')
    a = ap.parse_args(argv)
    mark = a.mark_superscript
    name = os.path.basename(a.docx)
    if a.digest:
        print(f"walk() sha256    : {digest(walk(a.docx, mark))}")
    outputs = a.text_out or a.md_out or a.tables_out
    if outputs:
        items = list(walk_full(a.docx, mark))
        note = ('' if not mark else
                ' Superscript runs are written ^{...}.')
        if a.text_out:
            body = (render_text_banner(items) if a.text_form == 'banner'
                    else render_text(items))
            _write(a.text_out, f'[[DOCX TEXT: {name}, word/document.xml, '
                               f'document order.{note}]]\n' + body)
        if a.md_out:
            header = [f'# {_stem(name)} — DOCX-extracted', '',
                      f'**Source:** `{name}` (`word/document.xml`), document order.'
                      + (' Superscript runs (footnote marks, exponents) are written `^{...}`.'
                         if mark else ''),
                      '']
            _write(a.md_out, render_md(items, header))
        if a.tables_out:
            _write(a.tables_out, render_tables(items, name, mark))
    if a.digest or outputs:
        return 0
    paras = tables = nested = mono = 0
    for item in walk(a.docx):
        if item[0] == 'para':
            paras += 1
            if item[3]: mono += 1
        else:
            tables += 1
            if item[2] > 0: nested += 1
    print(f"  paragraphs      : {paras:,}")
    print(f"  monospace paras : {mono:,}")
    print(f"  tables TOTAL    : {tables}")
    print(f"  of which NESTED : {nested}")
    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
