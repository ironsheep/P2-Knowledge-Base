#!/usr/bin/env python3
"""
compile-source-examples.py — which of a source document's code examples compile,
and does the folder of example files hold every code block the DOCX prints?

QUESTION
    1. For a folder of `.spin2` example files cut from a Parallax document, which
       compile under pnut-ts as they stand, which are fragments (partial code that
       is not a program on its own), which compile only once a harness is put
       around them, and which are a defect (a complete-looking program the
       compiler rejects)?
    2. (with --from-docx) Does that folder hold exactly the code blocks the DOCX
       prints? A text capture carries no code-block marks, so the blocks are
       re-derived from `word/document.xml` and each is compared with its file.

INPUTS
    folder          directory of example files (`*.spin2`). Read only: every file
                    is copied into a temporary directory and compiled there,
                    because pnut-ts writes its output beside its input.
    --from-docx D   the source .docx. Its `word/document.xml` is parsed here:
                    every `w:p` of the body and of table cells (nested tables
                    included, `located_paragraphs`), the monospace test of
                    `engineering/tools/extraction/docx_walk.py` `is_monospace`
                    applied to each (walk() alone flags only body paragraphs and
                    gives table-cell text unflagged), and a block is a run of
                    consecutive monospace paragraphs inside one container (the
                    body, or one table: the cells of a table read in document
                    order, so a code column continued over several rows is one
                    block); an empty paragraph between two monospace paragraphs
                    does not end the block. Blocks of three or more paragraphs
                    with some text are compared with the files: first by
                    identical text (trailing blanks ignored), then each
                    remaining block with the most similar unpaired file
                    (similarity 0.6 or more, shown). A block with no file, a
                    file that differs from its block, and a file with no block
                    are listed as findings; a block hosted in a table cell is
                    listed under cell-hosted blocks. The rule is this tool's
                    reading of "three or more consecutive monospace
                    paragraphs"; where the folder was cut by another rule the
                    two counts differ and the record shows how.
    --judgements F  tab-separated file (`name`, `name,name` or `lo..hi`; class;
                    reading) giving the class of a non-compiling file after
                    its content was read. The record states the rule class and
                    the judged class for each, and echoes the file.
    --record PATH   the record to write (Markdown). Without it the record is
                    printed.
    --run-date D    date written in the record (default today, UTC).
    --debug-control NAME
                    the file of the folder that holds `debug()` and is the
                    positive control: the record must show it compiled with -d.
    --min-lines N   block size compared with the files (default 3).

HOW A FILE IS CLASSED (the rule is written in the record, with each reason)
    compiles        pnut-ts exits 0 on the file as it stands.
    needs harness   the file fails as it stands and compiles with one of: a
                    `PUB main()` appended (a CON-only block), a `{Spin2_v55}`
                    directive before it, both, its text inside `PUB main()`,
                    its text after a `CON` line, or (a block holding several
                    programs) each part alone. A judged `needs harness` is a
                    program that needs files or objects the document does not
                    carry.
    fragment        the file fails as it stands and does not begin with a block
                    keyword (CON VAR OBJ DAT PUB PRI) after comments, so it is
                    not a program on its own; or it begins with one but is
                    partial code that needs the rest of an object (the compiler
                    names an undeclared symbol or a missing object).
    defect          the file begins with a block keyword, declares what it uses,
                    and the compiler still rejects it: Parallax's example, as
                    printed, does not compile. A defect is a candidate only; it is
                    filed as an erratum when our own compile proves it.
    -d is added by this tool for any file that contains `debug(`, and the row
    says so.

CONTROL (both run inside the tool, on every run, and printed in the record)
    (a) the file named by --debug-control must appear in the record compiled
        with -d (the run fails if it does not hold `debug(` or is not found);
    (b) a deliberately broken copy of that file, made in the temporary
        directory (an unclosed parenthesis appended), must record `defect`.
        It is synthetic: no real block of a source is known not to compile when
        the tool is first used.
    The DOCX comparison has its own known instance in the record's
    findings section when the source holds one.

OUTPUT
    The record: one row per file (compiles / needs harness / fragment /
    defect, with whether -d was added and pnut-ts's message), the controls, the
    DOCX block reconciliation. Counts in the record's summary are counts of its
    rows. Exit 0: record written and both controls held. Exit 1: a control
    failed. Exit 2: inputs unreadable.
"""
import argparse
import datetime
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from xml.etree import ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'extraction'))

from docx_xml_common import W, located_paragraphs  # noqa: E402
from docx_walk import is_monospace, text_of  # noqa: E402

BLOCK_KW = re.compile(r'^(CON|VAR|OBJ|DAT|PUB|PRI)\b', re.I)
DEBUG_RE = re.compile(r'\bdebug\s*\(', re.I)
# compiler messages that say the code leans on declarations it does not carry
CONTEXT_MSG = re.compile(
    r'undefined|not defined|unknown|not found|expected a (?:method|variable|'
    r'symbol|constant|object)|unrecognized|does not exist|not declared|'
    r'Expected a unique|Cannot find|could not find|or STRUCT name|file not found', re.I)


# ---------------------------------------------------------------- DOCX blocks
def derive_blocks(docx):
    """[(first label, [lines], n_paragraphs)] for each run of consecutive
    monospace paragraphs in one container (the body, or one table cell)."""
    root = ET.fromstring(zipfile.ZipFile(docx).read('word/document.xml'))
    blocks = []
    cur = None
    cur_container = None
    gap = []          # blank non-monospace paragraphs seen since the last mono one
    for label, p in located_paragraphs(root):
        container = re.sub(r' r\d+ c\d+ p\d+$', '', label) \
            if label.startswith('table') else 'body'
        text = text_of(p)
        if is_monospace(p):
            if cur is None or container != cur_container:
                if cur is not None:
                    blocks.append(cur)
                cur = {'label': label, 'container': container, 'paras': []}
                cur_container = container
            else:
                cur['paras'].extend(gap)
            gap = []
            cur['paras'].append(text)
        elif cur is not None and container == cur_container and not text.strip():
            gap.append(text)      # an empty paragraph does not end a block
        else:
            if cur is not None:
                blocks.append(cur)
            cur = None
            cur_container = None
            gap = []
    if cur is not None:
        blocks.append(cur)
    for b in blocks:
        lines = []
        for t in b['paras']:
            lines.extend(t.split('\n'))
        while lines and not lines[-1].strip():
            lines.pop()
        while lines and not lines[0].strip():
            lines.pop(0)
        b['lines'] = [ln.rstrip() for ln in lines]
        b['cell'] = b['label'].startswith('table')
    return blocks


def norm(lines):
    return '\n'.join(ln.rstrip() for ln in lines).strip('\n')


def reconcile(blocks, files, min_lines):
    """Pair every block of min_lines or more with a file. Returns
    (rows, extra_files). rows: (ordinal, block, file or None, state)."""
    big = [b for b in blocks if len(b['paras']) >= min_lines and b['lines']]
    by_text = {}
    for name, text in files.items():
        by_text.setdefault(norm(text.split('\n')), []).append(name)
    used = set()
    rows = []
    pending = []
    for i, b in enumerate(big, 1):
        t = norm(b['lines'])
        cand = [n for n in by_text.get(t, []) if n not in used]
        if cand:
            used.add(cand[0])
            rows.append((i, b, cand[0], 'identical'))
        else:
            pending.append((i, b))
    rest = sorted(set(files) - used)
    # a block that is not identical to any file is paired with the most similar
    # unpaired file (line-wise similarity of at least 0.6), best pair first
    import difflib
    scored = []
    for i, b in pending:
        for n in rest:
            r = difflib.SequenceMatcher(
                None, [x.strip() for x in b['lines']],
                [x.strip() for x in files[n].rstrip('\n').split('\n')]).ratio()
            if r >= 0.6:
                scored.append((r, i, n))
    scored.sort(reverse=True)
    taken_b, taken_f, paired = set(), set(), {}
    for r, i, n in scored:
        if i in taken_b or n in taken_f:
            continue
        taken_b.add(i)
        taken_f.add(n)
        paired[i] = (n, r)
    rest = [n for n in rest if n not in taken_f]
    out = []
    for i, b in pending:
        if i in paired:
            n, r = paired[i]
            out.append((i, b, n, 'differs (similarity %.2f)' % r))
        else:
            out.append((i, b, None, 'no file'))
    rows.extend(out)
    rows.sort(key=lambda r: r[0])
    return rows, rest, len(big)


# --------------------------------------------------------------------- compile
def pnut(path, cwd, with_d):
    cmd = ['pnut-ts'] + (['-d'] if with_d else []) + [os.path.basename(path)]
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=120)
    out = (r.stdout or '') + (r.stderr or '')
    msgs = [ln for ln in out.splitlines()
            if ':error:' in ln or ':warning:' in ln or 'rror' in ln]
    msg = ' / '.join(m.replace(cwd + os.sep, '').replace('pnut-ts: ', '')
                     for m in msgs if not m.startswith('pnut-ts: * ')) or ''
    return r.returncode, msg


def first_code_line(text):
    for ln in text.split('\n'):
        s = ln.strip()
        if not s or s.startswith("'") or s.startswith('{'):
            continue
        return s
    return ''


def classify(name, text, tmp, with_d):
    """-> (class, message, reason)"""
    path = os.path.join(tmp, name)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(text)
    rc, msg = pnut(path, tmp, with_d)
    if rc == 0:
        return 'compiles', '', 'pnut-ts exit 0'
    # harnesses, each compiled in a copy that is removed with the temp dir
    body = text.rstrip('\n')
    directive = '{Spin2_v55}\n'
    variants = [
        ('a method after it (`PUB main()` appended)', body + '\n\nPUB main()\n  return\n'),
        ('a version directive before it (`{Spin2_v55}`)', directive + body + '\n'),
        ('a version directive before it and a method after it',
         directive + body + '\n\nPUB main()\n  return\n'),
        ('inside `PUB main()`', 'PUB main()\n' + '\n'.join('  ' + ln for ln in body.split('\n')) + '\n'),
        ('after a `CON` line', 'CON\n' + body + '\n'),
    ]
    for tag, wrapped in variants:
        hp = os.path.join(tmp, 'h_' + name)
        with open(hp, 'w', encoding='utf-8', newline='') as f:
            f.write(wrapped)
        hrc, _ = pnut(hp, tmp, with_d)
        if hrc == 0:
            return 'needs harness', msg, 'compiles with ' + tag
    # one block holding several programs: split at a column-0 CON that follows code
    lines = body.split('\n')
    cuts = [i for i, ln in enumerate(lines)
            if i > 0 and re.match(r'CON\b', ln) and any(
                re.match(r'(PUB|PRI|DAT|VAR|OBJ)\b', x) for x in lines[:i])]
    if cuts:
        parts, prev = [], 0
        for c in cuts + [len(lines)]:
            parts.append('\n'.join(lines[prev:c]).strip('\n') + '\n')
            prev = c
        res = []
        for k, part in enumerate(parts, 1):
            hp = os.path.join(tmp, 'p%d_%s' % (k, name))
            with open(hp, 'w', encoding='utf-8', newline='') as f:
                f.write(part)
            prc, pmsg = pnut(hp, tmp, with_d)
            res.append((prc == 0, pmsg))
        desc = '; '.join('part %d %s' % (k, 'compiles' if ok else 'fails (%s)' % m.replace('p%d_' % k, ''))
                         for k, (ok, m) in enumerate(res, 1))
        if all(ok for ok, _ in res):
            return 'needs harness', msg, 'the block holds %d programs; each compiles alone (%s)' % (len(parts), desc)
        msg = msg + ' | split: ' + desc
    first = first_code_line(text)
    if not BLOCK_KW.match(first):
        return 'fragment', msg, 'does not begin with a block keyword; not a program on its own'
    if CONTEXT_MSG.search(msg):
        return 'fragment', msg, 'begins with a block keyword; the compiler names a symbol, object, file or type the text does not declare'
    return 'defect', msg, 'begins with a block keyword and the compiler rejects it; no missing declaration is named'


def esc(s):
    return s.replace('|', '\\|').replace('\n', ' ')


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[1])
    ap.add_argument('folder')
    ap.add_argument('--from-docx')
    ap.add_argument('--record')
    ap.add_argument('--run-date', default=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d'))
    ap.add_argument('--debug-control', required=True)
    ap.add_argument('--min-lines', type=int, default=3)
    ap.add_argument('--judgements',
                    help='tab-separated file: `name`, `name,name` or `lo..hi`, class, reason. '
                         'Overrides the rule class of a non-compiling file with a reading of '
                         'its content; the record states both.')
    a = ap.parse_args()

    if not os.path.isdir(a.folder):
        print('not a folder: ' + a.folder, file=sys.stderr)
        return 2
    names = sorted(n for n in os.listdir(a.folder) if n.endswith('.spin2'))
    files = {}
    for n in names:
        with open(os.path.join(a.folder, n), encoding='utf-8', newline='') as f:
            files[n] = f.read()

    judged, applied, judged_lines = {}, set(), []
    if a.judgements:
        with open(a.judgements, encoding='utf-8') as f:
            for ln in f:
                ln = ln.rstrip('\n')
                if not ln.strip() or ln.startswith('#'):
                    continue
                spec, jcls, jreason = ln.split('\t', 2)
                judged_lines.append((spec, jcls, jreason))
                if '..' in spec:
                    lo, hi = spec.split('..')
                    sel = [n for n in names if lo <= n <= hi]
                else:
                    sel = [n for n in spec.split(',') if n in files]
                for n in sel:
                    judged[n] = (jcls, jreason)
    ver = subprocess.run(['pnut-ts', '--version'], capture_output=True, text=True).stdout.strip()
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        for n in names:
            with_d = bool(DEBUG_RE.search(files[n]))
            cls, msg, reason = classify(n, files[n], tmp, with_d)
            if n in judged and cls != 'compiles':
                jcls, jreason = judged[n]
                reason = 'judged %s (rule gave %s): %s' % (jcls, cls, jreason)
                cls = jcls
                applied.add(n)
            rows.append((n, len(files[n].rstrip('\n').split('\n')), cls, with_d, msg, reason))
        # controls
        ctl = a.debug_control
        ctl_ok_a = ctl in files and DEBUG_RE.search(files[ctl]) is not None
        ctl_row = next((r for r in rows if r[0] == ctl), None)
        ctl_ok_a = ctl_ok_a and ctl_row is not None and ctl_row[3] and ctl_row[2] == 'compiles'
        broken = files.get(ctl, '') + '\n  x := (1 +\n'
        bname = 'broken-' + ctl
        bcls, bmsg, breason = classify(bname, broken, tmp, True)
        ctl_ok_b = bcls == 'defect'

    docx_rows = docx_extra = None
    n_blocks = n_big = 0
    n_cell = 0
    if a.from_docx:
        blocks = derive_blocks(a.from_docx)
        n_blocks = len(blocks)
        docx_rows, docx_extra, n_big = reconcile(blocks, files, a.min_lines)
        n_cell = sum(1 for _i, b, _f, _s in docx_rows if b['cell'])

    L = []
    L.append('# Compile record — %s' % os.path.relpath(a.folder))
    L.append('')
    L.append('**Run date:** %s · **Compiler:** %s · **Tool:** `engineering/tools/validation/compile-source-examples.py`'
             % (a.run_date, ver))
    L.append('')
    L.append('Every file is copied into a temporary directory and compiled there; nothing is written into the source folder. '
             '`-d` is added for any file that contains `debug(`.')
    L.append('')
    counts = {}
    for r in rows:
        counts[r[2]] = counts.get(r[2], 0) + 1
    L.append('## Summary (counts of the rows below)')
    L.append('')
    L.append('| Class | Files |')
    L.append('|---|---:|')
    for c in ('compiles', 'needs harness', 'fragment', 'defect'):
        L.append('| %s | %d |' % (c, counts.get(c, 0)))
    L.append('| **rows** | **%d** |' % len(rows))
    L.append('')
    L.append('Files compiled with `-d`: %d.' % sum(1 for r in rows if r[3]))
    L.append('')
    L.append('## Controls')
    L.append('')
    dr = next((r for r in rows if r[0] == a.debug_control), None)
    L.append('- **(a) real example holding `debug()`:** `%s` — row below shows `-d: yes`, class `%s`. %s'
             % (a.debug_control, dr[2] if dr else 'n/a', 'HELD' if ctl_ok_a else 'FAILED'))
    L.append('- **(b) synthetic broken copy** of `%s` (an unclosed parenthesis appended, made in the temporary directory; '
             'synthetic because no real block of this source is known not to compile): class `%s`, `-d` added, message: %s. %s'
             % (a.debug_control, bcls, esc(bmsg), 'HELD' if ctl_ok_b else 'FAILED'))
    L.append('')
    L.append('## How a file is classed')
    L.append('')
    L.append('- **compiles** — pnut-ts exits 0 as the file stands.')
    L.append('- **needs harness** — fails as it stands and compiles with one of the harnesses listed below, or (judged) is a program that needs files or objects the document does not carry.')
    L.append('- **fragment** — fails and does not begin with a block keyword (CON VAR OBJ DAT PUB PRI), or begins with one but the compiler names a symbol or object the text does not declare. A fragment is classed, never counted as a failure.')
    L.append('- **defect** — begins with a block keyword and the compiler rejects it with no missing declaration named. A candidate only: filed as an erratum when our own compile proves it.')
    L.append('- Harnesses tried, in order, on a file that fails as it stands: a `PUB main()` appended; a `{Spin2_v55}` directive before it; both; the text inside `PUB main()`; the text after a `CON` line; and, for a block holding several programs, each part alone.')
    L.append('')
    if judged_lines:
        L.append('## Judgements applied to non-compiling files')
        L.append('')
        L.append('Read from `%s` (`--judgements`). ' % os.path.relpath(a.judgements)
                 + 'The rule above reads the compiler\'s message and the first line; it cannot read what the text is. Where the content was read, the class below overrides the rule class, and the row says so. A file that compiles as it stands is never overridden. A harness that compiles text which is not code (bare names read as enumerated constants) is overridden, and the reading says so.')
        L.append('')
        L.append('| Files | Class | Reading |')
        L.append('|---|---|---|')
        for spec, jcls, jreason in judged_lines:
            L.append('| %s | %s | %s |' % (spec.replace('.spin2', ''), jcls, esc(jreason)))
        L.append('')
        L.append('Files overridden: %d.' % len(applied))
        L.append('')
    if docx_rows is not None:
        L.append('## DOCX block reconciliation')
        L.append('')
        L.append('Blocks re-derived from `word/document.xml` of `%s`: every `w:p` of the body and of table cells, monospace test of `docx_walk.is_monospace`, a block being consecutive monospace paragraphs in one container.' % os.path.basename(a.from_docx))
        L.append('')
        L.append('- monospace blocks (any length): %d' % n_blocks)
        L.append('- blocks of %d or more paragraphs with text: %d (of them hosted in a table cell: %d)' % (a.min_lines, n_big, n_cell))
        L.append('- files in the folder: %d' % len(files))
        st = {}
        for r in docx_rows:
            k = 'no file' if r[3].startswith('no file') else r[3].split(' ')[0]
            st[k] = st.get(k, 0) + 1
        L.append('- block matched to a file, identical: %d; differs from its file: %d; no file: %d; files with no block: %d'
                 % (st.get('identical', 0), st.get('differs', 0), st.get('no file', 0), len(docx_extra)))
        L.append('')
        L.append('### Findings')
        L.append('')
        fnd = [r for r in docx_rows if r[3] != 'identical']
        if not fnd and not docx_extra:
            L.append('None: every block of %d or more lines has an identical file, and every file has a block.' % a.min_lines)
        for i, b, f, s in fnd:
            extra = ''
            if f:
                fl = [x.rstrip() for x in files[f].rstrip('\n').split('\n')]
                bl = b['lines']
                k = next((j for j in range(min(len(fl), len(bl))) if fl[j] != bl[j]), min(len(fl), len(bl)))
                extra = ' — %s (block %d lines, file %d lines; first difference at line %d: block `%s`, file `%s`)' % (
                    f, len(bl), len(fl), k + 1,
                    esc(bl[k][:40]) if k < len(bl) else '(ends)',
                    esc(fl[k][:40]) if k < len(fl) else '(ends)')
            L.append('- block %d (%s, %d lines, first line `%s`): **%s**%s' % (
                i, b['label'], len(b['lines']), esc(b['lines'][0][:60]), s, extra))
        for f in docx_extra:
            L.append('- file `%s`: **no block** of %d or more lines in the DOCX is identical to it' % (f, a.min_lines))
        L.append('')
        L.append('### Cell-hosted blocks')
        L.append('')
        L.append('| Block | Location | Lines | File | State |')
        L.append('|---:|---|---:|---|---|')
        for i, b, f, s in docx_rows:
            if b['cell']:
                L.append('| %d | %s | %d | %s | %s |' % (i, b['label'], len(b['lines']), f or '—', s))
        L.append('')
    L.append('## Rows')
    L.append('')
    L.append('| File | Lines | Class | -d | pnut-ts message | Reason |')
    L.append('|---|---:|---|---|---|---|')
    for n, nl, cls, wd, msg, reason in rows:
        L.append('| `%s` | %d | %s | %s | %s | %s |' % (n, nl, cls, 'yes' if wd else 'no', esc(msg), reason))
    L.append('')
    text = '\n'.join(L)
    if a.record:
        with open(a.record, 'w', encoding='utf-8') as f:
            f.write(text)
    else:
        print(text)
    print('rows=%d compiles=%d needs_harness=%d fragment=%d defect=%d control_a=%s control_b=%s' % (
        len(rows), counts.get('compiles', 0), counts.get('needs harness', 0),
        counts.get('fragment', 0), counts.get('defect', 0),
        'HELD' if ctl_ok_a else 'FAILED', 'HELD' if ctl_ok_b else 'FAILED'))
    return 0 if (ctl_ok_a and ctl_ok_b) else 1


if __name__ == '__main__':
    sys.exit(main())
