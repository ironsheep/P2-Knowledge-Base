"""Shared DOCX XML helpers for the capture audits in this folder.

Used by `audit-docx-superscript-fusion.py` and `audit-docx-run-join.py`. They parse
`word/document.xml` themselves (never through the extraction walker), so that a
capture made by the walker is checked by code that does not share its reading.

- `W`: the WordprocessingML namespace prefix.
- `located_paragraphs(root)`: every `w:p` of the body and of its table cells
  (nested tables included), in document order, with a location label.
- `normalized_with_lines(text)`: a capture's text with whitespace runs collapsed
  to one space, and the line number of each kept character.
"""

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'


def located_paragraphs(root):
    """[(label, w:p)] for body paragraphs and table-cell paragraphs, in order.

    Labels read `body paragraph N` or `table N r R c C p P`; a table nested in a
    cell is numbered in the same sequence and labelled `(nested)`.
    """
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

    for child in root.find(W + 'body'):
        if child.tag == W + 'p':
            counters['para'] += 1
            out.append((f"body paragraph {counters['para']}", child))
        elif child.tag == W + 'tbl':
            counters['table'] += 1
            walk_tbl(child, f"table {counters['table']}")
    return out


def normalized_with_lines(text):
    """Collapse whitespace runs to one space; keep the line of each character."""
    chars, lines = [], []
    line = 1
    pending = False
    for ch in text:
        if ch.isspace():
            if ch == '\n':
                line += 1
            pending = bool(chars)
            continue
        if pending:
            chars.append(' ')
            lines.append(line)
            pending = False
        chars.append(ch)
        lines.append(line)
    return ''.join(chars), lines
