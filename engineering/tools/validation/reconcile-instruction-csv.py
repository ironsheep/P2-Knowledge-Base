#!/usr/bin/env python3
"""reconcile-instruction-csv.py - row-level reconciliation of the instruction CSV.

QUESTION
    For every instruction row of the Parallax instruction spreadsheet export
    ("P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv"), does each of the two
    other Parallax documents that carry the same instruction agree with it on
    (1) the encoding bits, (2) the operand forms and (3) the flag effects
    (also, as secondary checks, the clocks and the description wording of the
    flag clauses)?  Every CSV row is reported MATCHED (a counterpart exists in
    every document expected to carry it) or UNMATCHED (with the reason); every
    disagreement is listed with the line of each document, in that document's own
    terms, so a reviewer can write the SOURCE-ERRATA entry from it.  No document is
    evidence about another: the CSV is the subject, the other two are independent
    witnesses.

INPUTS (three ingested captures, never edited)
    --csv      the instruction CSV, parsed with the csv module (the header cell and
               the description cells span several physical lines, so rows are
               counted by record; the CSV line printed is the line the record
               starts on).  Instruction rows = every record after the header.
    --silicon  sources/silicon-doc/silicon-doc-text.txt, the 2026-08-26 DOCX
               capture.  Witness rows: every line starting "EEEE <7> <3> <9> <9>"
               (the main list under "instructions" and the branch / FIFO / hub
               overview sections), the "instruction aliases" list (turned into an
               encoding with the document's own base row, PTR table and INA/INB
               addresses), the "MODCZ constants" list, the encoding-key table
               (Table 6) and the branch sentence that states the R bit.
    --pasm2    the PASM2 Manual capture named current by
               sources/pasm2-manual/SUPERSEDED-BY-<run date>-REEXTRACTION.md
               (banner form, superscript runs written ^{...}).  Witness rows: the
               opcode tables of the master table (each row aligned to the syntax
               line above the table), the IF_x condition table, the MODC/MODZ/MODCZ
               modifier table, the "IN BRIEF" summary tables (operand form, clocks,
               description) and the "R: Relative flag" legend.  A ^{...} run is a
               footnote mark and is removed before a value is compared.  The tool
               refuses a capture that is not in banner form (the old capture fused
               the footnote digit into the value).

    Not read: p2-documentation.txt, instruction-encodings-for-verification.md
    (superseded PDF-era capture and a file built from it), the old PASM2 text,
    extracted-instruction-tables.json, pasm2-manual-narrative.txt.  Served YAML
    (deliverables/ai/P2) is read only with --served-yaml, to find whether a
    disagreeing encoding reached it; it is never written.

NORMALISATION (applied to all three sources before operand forms are compared;
every other difference is reported)
    Dest/Src/Addr/Num -> D/S/A/N;  {#}X, X/# and X/#rel9 -> X/#;  {#}S/P, S/#/PTRx ->
    S/#/P;  | and / are the same alternative separator;  AUGS/AUGD operand -> #n;
    CModifier/ZModifier -> c/z;  the Silicon Doc's "register" in CALLD/LOC ->
    PA/PB/PTRA/PTRB;  its "{D}" makes two forms (with D: L=0; without D: L=1, D=0).
    Encoding bits are compared case-insensitively, field by field; for AUGS/AUGD
    only the leading 5 bits are fixed, the rest are the augment value in any letter.

CLASSIFICATION
    A CSV row is matched when every document expected to carry its class has a
    counterpart: instruction rows - Silicon Doc (row or alias line) and the PASM2
    opcode tables; instruction-prefix rows - the PASM2 condition table (the Silicon
    Doc defers to the spreadsheet); MODCZ operand rows - the Silicon Doc constants
    and the PASM2 modifier table.  Matched rows may still carry disagreements.
    An Alias-column row is matched once, against its own alias line or table row,
    and shares an encoding with its primary by design: never a conflict.

OUTPUT / EXIT
    stdout: parsed row count, matched, unmatched, their sum, the control, the
    disagreement tally.  --out FILE: the full report.  Exit 0: counts reconcile
    and the control reproduced.  Exit 1: counts do not add up or the control failed
    (the join is broken).  Exit 2: an input is missing or is the wrong capture.

CONTROL (real material, every run; it must be able to fail)
    The errata register already holds two disagreements with the CSV as a witness:
      E-026  the Silicon Doc's key table gives R as 0 = relative, 1 = absolute; its
             branch text (R=1 relative), the CSV and the PASM2 Manual say the
             opposite.
      E-027  the Silicon Doc prints LOCKREL as "1101011 00L ... 000000111"; the CSV
             gives C0L.
    The run must list both among its disagreements, at the Silicon Doc lines that
    carry them (found by scanning the Silicon Doc directly, not through the join).
    --break-join mnemonic (nothing joins) and --break-join shift (each CSV row joins
    its neighbour's mnemonic) must each make the control FAIL.

This tool reads only; it writes no file except the --out report.
"""
import argparse
import csv
import glob
import os
import re
import sys
from collections import OrderedDict, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
SRC = os.path.join(ROOT, 'engineering', 'ingestion', 'sources')
DEF_CSV = os.path.join(SRC, 'p2-instructions-csv',
                       'P2 Instructions v35 - Rev B_C Silicon - Sheet1.csv')
DEF_SD = os.path.join(SRC, 'silicon-doc', 'silicon-doc-text.txt')
DEF_PASM = os.path.join(SRC, 'pasm2-manual', 'pasm2-manual-text-2026-11-27.txt')
DEF_YAML = os.path.join(ROOT, 'deliverables', 'ai', 'P2')

SUP_RE = re.compile(r'\^\{[^}]*\}')


def strip_sup(s):
    """A superscript run ^{...} is a footnote mark, never part of the value."""
    return SUP_RE.sub('', s)


def read_lines(path):
    with open(path, encoding='utf-8') as f:
        return f.read().split('\n')


class Row(object):
    pass


# --------------------------------------------------------------------------
# syntax / operand normalisation
# --------------------------------------------------------------------------
FXTOK = r'(?:WCZ|WC|WZ|ANDC|ANDZ|ORC|ORZ|XORC|XORZ)'
FX_RE = re.compile(r'(?:^|\s)(\{)?\s*(' + FXTOK + r'(?:\s*[/|]\s*' + FXTOK +
                   r')*)\s*(\})?\s*$')


def canon_tok(tok, mn):
    t = tok.strip().replace('|', '/')
    t = re.sub(r'\bDest\b', 'D', t)
    t = re.sub(r'\bSrc\b', 'S', t)
    t = re.sub(r'\bAddr\b', 'A', t)
    t = re.sub(r'\bNum\b', 'N', t)
    t = re.sub(r'\{#\}(\w+)', r'\1/#', t)
    t = t.replace('/#rel9', '/#').replace('/PTRx', '/P')
    t = re.sub(r'\bPTRx\b', 'P', t)
    if mn in ('AUGS', 'AUGD'):
        t = '#n'
    if t == 'CModifier':
        t = 'c'
    if t == 'ZModifier':
        t = 'z'
    if t == 'register' and mn in ('CALLD', 'LOC'):
        t = 'PA/PB/PTRA/PTRB'
    return t


def norm_syntax(text):
    """-> (mnemonic, [operand tokens], fx) ; fx like 'opt:WC/WZ/WCZ' or ''."""
    t = ' '.join(text.replace('\t', ' ').split())
    if not t:
        return None
    parts = t.split(' ', 1)
    mn = parts[0]
    rest = parts[1] if len(parts) > 1 else ''
    fx = ''
    m = FX_RE.search(rest) if rest else None
    if m:
        alts = re.split(r'\s*[/|]\s*', m.group(2))
        fx = ('opt:' if m.group(1) else 'req:') + '/'.join(alts)
        rest = rest[:m.start()]
    toks = [canon_tok(x, mn) for x in rest.split(',')] if rest.strip() else []
    toks = [x for x in toks if x]
    return mn, toks, fx


def form_str(mn, toks, fx):
    return (mn + ' ' + ','.join(toks) + (' ' + fx if fx else '')).strip()


def bits_equal(a, b, mn):
    if a is None or b is None:
        return False
    if mn in ('AUGS', 'AUGD'):
        return a[:5] == b[:5] and all(c.isalpha() for c in a[5:]) and all(c.isalpha() for c in b[5:])
    return a == b


def hamming(a, b):
    return sum(1 for x, y in zip(a, b) if x != y) + abs(len(a) - len(b))


def bitdiff(a, b):
    """Field-wise description of where two 28-char patterns differ."""
    names = [('INSTR', 0, 7), ('FX', 7, 10), ('DEST', 10, 19), ('SRC', 19, 28)]
    out = []
    for n, s, e in names:
        if a[s:e] != b[s:e]:
            out.append('%s %s vs %s' % (n, a[s:e].upper(), b[s:e].upper()))
    return '; '.join(out)


# --------------------------------------------------------------------------
# CSV
# --------------------------------------------------------------------------
def parse_csv(path):
    rows = []
    stray = []
    with open(path, newline='', encoding='utf-8') as f:
        rd = csv.reader(f)
        prev = 0
        header = None
        for rec in rd:
            start = prev + 1
            prev = rd.line_num
            if header is None:
                header = rec
                continue
            if not rec or not rec[0].strip().isdigit():
                stray.append((start, rec[:2]))
                continue
            r = Row()
            r.line = start
            r.order = int(rec[0])
            r.group = rec[2]
            r.enc_raw = rec[3]
            r.alias = rec[4].strip() == 'alias'
            r.desc = ' '.join(rec[5].split())
            r.shield = rec[6]
            r.clk = rec[7:11]
            r.syntax = ' '.join(rec[1].split())
            r.toks = []
            r.fx = ''
            r.form = None
            if r.group == 'Instruction Prefix':
                r.kind = 'prefix'
                r.mn = '' if r.syntax.startswith('<inst>') else r.syntax.split(' ')[0]
                r.bits = r.enc_raw.split()[0]
            elif r.group == 'MODCZ Operand':
                r.kind = 'modcz'
                r.mn = r.syntax
                r.bits = r.enc_raw.split('=')[-1].strip()
            else:
                r.kind = 'inst'
                ns = norm_syntax(r.syntax)
                r.mn, r.toks, r.fx = ns
                r.form = form_str(*ns)
                p = r.enc_raw.split()
                # NOP is the one row whose condition nibble is printed 0000, not EEEE
                r.bits = ''.join(p[1:5]).lower() if p and p[0] in ('EEEE', '0000') and len(p) == 5 else None
            rows.append(r)
    return header, rows, stray


# --------------------------------------------------------------------------
# Silicon Doc
# --------------------------------------------------------------------------
SD_ROW = re.compile(r'^EEEE\s+([01A-Za-z]{7})\s+([01A-Za-z]{3})\s+([01A-Za-z]{9})\s+([01A-Za-z]{9})\s+(.*\S)\s*$')
SD_PARAM = ('Jevent', 'JNevent')


def sd_forms(mn, toks, fx, bits):
    """One Silicon Doc line may stand for two forms ('{D}' optional operand)."""
    if '{D}' not in toks:
        return [(mn, toks, fx, bits)]
    i = toks.index('{D}')
    with_d = bits[:9] + '0' + bits[10:] if bits[9] == 'l' else bits
    no_d = bits[:9] + '1' + '000000000' + bits[19:] if bits[9] == 'l' else bits
    return [(mn, toks[:i] + ['D'] + toks[i + 1:], fx, with_d),
            (mn, toks[:i] + toks[i + 1:], fx, no_d)]


def parse_sd(L):
    rows = []
    for i, l in enumerate(L, 1):
        m = SD_ROW.match(l)
        if not m:
            continue
        r = Row()
        r.line = i
        r.bits = ''.join(m.groups()[:4]).lower()
        r.text = m.group(5)
        ns = norm_syntax(r.text)
        r.mn = ns[0]
        r.forms = sd_forms(ns[0], ns[1], ns[2], r.bits)
        rows.append(r)
    aliases = []
    mc = {}
    sec = None
    for i, l in enumerate(L, 1):
        if l.strip() == 'instruction aliases':
            sec = 'alias'
            continue
        if l.strip() == 'MODCZ constants':
            sec = 'modcz'
            continue
        if l.strip() == 'notes':
            sec = None
        if sec == 'alias' and ' = ' in l:
            lhs, rhs = l.split(' = ', 1)
            aliases.append((i, lhs.strip(), rhs.strip()))
        if sec == 'modcz':
            m = re.match(r'^(_[A-Z0-9_]+) = %([01]{4})\s*$', l)
            if m:
                mc[m.group(1)] = (i, m.group(2))
    syms = {}
    for i, l in enumerate(L, 1):
        m = re.match(r'^\$([0-9A-F]{3})\s+(INA|INB)\b', l)
        if m:
            syms[m.group(2)] = int(m.group(1), 16)
    ptr = {}
    for i, l in enumerate(L, 1):
        m = re.match(r'^\s+([01]{9})\s+(--PTR[AB]|PTR[AB]\+\+|\+\+PTR[AB]|PTR[AB]--)\s', l)
        if m:
            ptr[m.group(2)] = m.group(1)
    key = {}
    for i, l in enumerate(L, 1):
        m = re.match(r'^\[t6 r(\d+)c1\] (\S+)$', l)
        if m and m.group(2) in ('C', 'Z', 'I', 'L', 'R'):
            cur = {'lines': {}}
            key[m.group(2)] = cur
            for j in range(i, min(i + 6, len(L))):
                mm = re.match(r'^([01]): (.*)$', L[j])
                if mm:
                    cur['lines'][mm.group(1)] = (j + 1, mm.group(2))
    rtext = None
    for i, l in enumerate(L, 1):
        if 'Their addresses can be either relative to the program counter (R=' in l:
            m = re.search(r'relative to the program counter \(R=(\d)\)', l)
            rtext = (i, m.group(1))
    return rows, aliases, mc, syms, ptr, key, rtext


def alias_encoding(lhs, rhs, base_rows, syms, ptr):
    """The 28-bit pattern an alias line stands for, from the Silicon Doc's own base
    row, PTR table and INA/INB addresses.  -> (bits, why)."""
    rhs0 = re.sub(r'\s*\(.*\)\s*$', '', rhs)
    mh = re.match(r'^\$([0-9A-Fa-f]{8})$', rhs0)
    if mh:
        return format(int(mh.group(1), 16), '032b')[4:], 'literal word'
    m = re.match(r'^(\w+)\s*(.*)$', rhs0)
    if not m:
        return None, 'unparsed expansion'
    bmn = m.group(1)
    rest = m.group(2).strip()
    fxw = None
    fxm = re.search(r'(?:^|\s)(\{?)(WCZ|WC|WZ)(\}?)\s*$', rest)
    if fxm:
        fxw = (fxm.group(1) == '{', fxm.group(2))
        rest = rest[:fxm.start()].strip()
    base = None
    for r in base_rows:
        if r.mn == bmn:
            base = r
            break
    if base is None:
        return None, 'no base row for %s' % bmn
    b = base.bits
    instr, fx, dd, ss = b[0:7], list(b[7:10]), b[10:19], b[19:28]
    ops = [x.strip() for x in rest.split(',')] if rest else []
    lhs_ops = lhs.split(None, 1)[1] if ' ' in lhs else ''
    own = [x.strip() for x in lhs_ops.split(',')] if lhs_ops else []

    def setimm(letter, v):
        for k, c in enumerate(fx):
            if c == letter:
                fx[k] = str(v)

    def val(tok, width):
        tok = tok.strip()
        if tok in ptr:
            return ptr[tok], 1
        imm = 0
        if tok.startswith('#'):
            imm = 1
            tok = tok[1:]
        if tok.startswith('$'):
            v = int(tok[1:], 16)
        elif tok.startswith('%'):
            v = int(tok[1:].replace('_', ''), 2)
        elif tok in syms:
            v = syms[tok]
        elif re.match(r'^\d+$', tok):
            v = int(tok)
        else:
            return None, imm
        return format(v, '0%db' % width), imm

    if bmn == 'MODCZ':
        if len(ops) == 2 and ops[1] == '0':
            dd = dd.replace('zzzz', '0000')
        if len(ops) == 2 and ops[0] == '0':
            dd = dd.replace('cccc', '0000')
    else:
        if len(ops) >= 1 and ops[0] not in own:
            v, imm = val(ops[0], 9)
            if v is None:
                return None, 'operand %s not evaluated' % ops[0]
            dd = v
            setimm('l', imm)
        if len(ops) >= 2:
            t = ops[1]
            if t == 'register' and ops[0] == 'register':
                ss = 'ddddddddd'
                setimm('i', 0)
            elif t not in own:
                v, imm = val(t, 9)
                if v is None:
                    return None, 'operand %s not evaluated' % t
                ss = v
                setimm('i', imm)
        if len(ops) >= 3:
            instr = instr.replace('n', '0')
            fx = ['0' if c == 'n' else c for c in fx]
    fxs = ''.join(fx)
    if fxw:
        braced, w = fxw
        if w == 'WCZ' and not braced:
            fxs = '11' + fxs[2]
        elif w == 'WC':
            fxs = (fxs[0] + '0' + fxs[2]) if braced else ('10' + fxs[2])
        elif w == 'WZ':
            fxs = ('0' + fxs[1] + fxs[2]) if braced else ('01' + fxs[2])
    return (instr + fxs + dd + ss).lower(), 'from %s row :%d' % (bmn, base.line)


# --------------------------------------------------------------------------
# PASM2 Manual
# --------------------------------------------------------------------------
HDR = 'COND | INSTR | FX | DEST | SRC | Write | C Flag | Z Flag | Clocks'
ROW_RE = re.compile(r'^[01A-Za-z]{4} \| [01A-Za-z]{7} \| ')
CAT_RE = re.compile(r'^[A-Za-z/&() ,-]+?(Instruction|Directive)s?\s+-\s')


def parse_pasm(L):
    master_start = brief_start = None
    for i, l in enumerate(L):
        if l.strip() == 'Propeller Assembly Instruction Master Table' and master_start is None:
            master_start = i
        if l.startswith('PROPELLER 2 ASSEMBLY LANGUAGE (PASM2) IN BRIEF'):
            brief_start = i
    entries = []
    prev = master_start
    tabs = [i for i, l in enumerate(L) if l.strip() == HDR and master_start < i < brief_start]
    for t in tabs:
        j = t
        found = None
        while j > prev:
            if CAT_RE.match(L[j]):
                found = j
                break
            j -= 1
        rows = []
        k = t + 1
        while k < len(L) and ROW_RE.match(L[k]):
            cells = [c.strip() for c in L[k].split(' | ')]
            if len(cells) >= 9:
                # a Z-flag cell may itself contain " | " ("(D = 0) | (S = 0)"): the
                # columns are the first seven, the last, and everything between
                cl = [strip_sup(c).strip() for c in cells[:7]]
                zf = strip_sup(' | '.join(cells[7:-1])).strip()
                rows.append({'line': k + 1, 'bits': (cl[1] + cl[2] + cl[3] + cl[4]).lower(),
                             'cflag': cl[6], 'zflag': zf, 'clocks': strip_sup(cells[-1]).strip(),
                             'sup': bool(SUP_RE.search(L[k])), 'raw_clocks': cells[-1]})
            k += 1
        syn = []
        if found is not None:
            for x in range(found + 1, t):
                if L[x].startswith('Result'):
                    break
                ms = re.match(r'^\s*([A-Z][A-Z0-9_]*)\b', L[x])
                if ms and ms.group(1) not in ('WC', 'WZ', 'WCZ', 'DAT', 'PUB', 'PRI', 'CON', 'VAR', 'OBJ'):
                    syn.append({'line': x + 1, 'text': ' '.join(L[x].split()), 'ns': norm_syntax(L[x])})
        entries.append({'table_line': t + 1, 'syn': syn, 'rows': rows, 'aligned': len(syn) == len(rows),
                        'title': L[found - 2].strip() if found is not None else None})
        prev = t
    cond = OrderedDict()
    mods = OrderedDict()
    region = None
    for i, l in enumerate(L, 1):
        if l.startswith('Conditions ( IF_x )'):
            region = 'cond'
            continue
        if l.startswith('Modifier Symbols (for MODC'):
            region = 'mods'
            continue
        if l.startswith('Note that for every Condition') or l.startswith('^{1}\tUse Modifier'):
            region = None
        if region:
            m = re.match(r'^(\S*) \| %([01]{4}) \| (.*)$', l)
            if m:
                (cond if region == 'cond' else mods).setdefault(m.group(1), []).append((i, m.group(2)))
    cells = OrderedDict()
    cur = None
    for i in range(brief_start, len(L)):
        l = L[i]
        if l.startswith('PROPELLER 2 RESERVED WORDS'):
            break
        m = re.match(r'^\[t(\d+) r(\d+)c(\d+)\] ?(.*)$', l)
        m2 = re.match(r'^--- table (\d+) r(\d+)c(\d+) ---$', l)
        if m:
            cur = (int(m.group(1)), int(m.group(2)), int(m.group(3)))
            cells[cur] = [i + 1, m.group(4)]
        elif m2:
            cur = (int(m2.group(1)), int(m2.group(2)), int(m2.group(3)))
            cells[cur] = [i + 1, '']
        elif l.startswith('=== TABLE'):
            cur = None
        elif cur and l.strip() and not cells[cur][1]:
            cells[cur][1] = l.strip()
    rowkeys = OrderedDict()
    for (t, r, c), (ln, txt) in cells.items():
        rowkeys.setdefault((t, r), {})[c] = (ln, txt)
    brief = []
    for (t, r), d in rowkeys.items():
        if 1 in d and 2 in d and 3 in d and d[1][1].strip():
            ns = norm_syntax(d[1][1])
            if ns is None:
                continue
            brief.append({'line': d[1][0], 'text': ' '.join(d[1][1].split()), 'ns': ns,
                          'desc': ' '.join(d[2][1].split()), 'dline': d[2][0],
                          'clocks': strip_sup(d[3][1]).strip(), 'cline': d[3][0]})
    rleg = None
    for i, l in enumerate(L, 1):
        m = re.match(r'^R: Relative flag\.\s*(\d) = address is relative', l)
        if m:
            rleg = (i, m.group(1))
    return entries, cond, mods, brief, rleg


# --------------------------------------------------------------------------
# clocks
# --------------------------------------------------------------------------
def clk_norm(s):
    s = strip_sup(s)
    s = s.replace('–', '..').replace('—', '..').replace('...', '..')
    return s.replace('*', '').replace(' ', '').lower()


def csv_clocks(r):
    a = clk_norm(r.clk[0])
    b = clk_norm(r.clk[1])
    if b in ('same', ''):
        b = a
    return a, b


def man_clocks(txt):
    t = clk_norm(txt)
    a, b = t.split('/', 1) if '/' in t else (t, t)
    if b == 'same':
        b = a
    return a, b


# --------------------------------------------------------------------------
# reconcile
# --------------------------------------------------------------------------
def run(args):
    for p in (args.csv, args.silicon, args.pasm2):
        if not os.path.isfile(p):
            print('missing input: %s' % p)
            return 2
    L_sd = read_lines(args.silicon)
    L_pa = read_lines(args.pasm2)
    if not any('EEEE 0000000 CZI DDDDDDDDD SSSSSSSSS ROR' in l for l in L_sd):
        print('not the Silicon Doc capture: no ROR encoding row in %s' % args.silicon)
        return 2
    if not L_pa[0].startswith('[[DOCX TEXT:') or 'Superscript runs are written' not in L_pa[0]:
        print('not the banner-form PASM2 capture (the old capture fused footnote digits): %s' % args.pasm2)
        return 2

    header, rows, stray = parse_csv(args.csv)
    sd_rows, sd_alias, sd_mc, sd_syms, sd_ptr, sd_key, sd_rtext = parse_sd(L_sd)
    entries, p_cond, p_mods, p_brief, p_rleg = parse_pasm(L_pa)

    sd_by = defaultdict(list)       # mn -> [(mn,toks,fx,bits,row)]
    for r in sd_rows:
        if r.mn in SD_PARAM:
            continue
        for f in r.forms:
            sd_by[r.mn].append((f[0], f[1], f[2], f[3], r))
    sd_param = [r for r in sd_rows if r.mn in SD_PARAM]
    sd_alias_by = defaultdict(list)
    for i, lhs, rhs in sd_alias:
        sd_alias_by[lhs.split()[0]].append((i, lhs, rhs))
    base_rows = [r for r in sd_rows if r.line >= 5004]
    man_by = defaultdict(list)      # mn -> [(mn,toks,fx,bits,(row,syn,entry))]
    for e in entries:
        for idx, row in enumerate(e['rows']):
            targets = [e['syn'][idx]] if e['aligned'] else e['syn']
            for s in targets:
                if s['ns'] is None:
                    continue
                man_by[s['ns'][0]].append((s['ns'][0], s['ns'][1], s['ns'][2], row['bits'], (row, s, e)))
    brief_by = defaultdict(list)
    for b in p_brief:
        brief_by[b['ns'][0]].append((b['ns'][0], b['ns'][1], b['ns'][2], None, b))

    inst = [r for r in rows if r.kind == 'inst']
    shift = {}
    if args.break_join == 'shift':
        for i, r in enumerate(inst):
            shift[r.order] = inst[(i + 1) % len(inst)].mn

    def jmn(r):
        """The mnemonic a CSV row joins on (the control breaks exactly this)."""
        if args.break_join == 'mnemonic':
            return r.mn + '__x'
        if args.break_join == 'shift':
            return shift.get(r.order, r.mn)
        return r.mn

    csv_bits_by = defaultdict(list)
    for r in inst:
        csv_bits_by[r.mn].append(r.bits)

    dis = []
    claimed_sd = set()
    claimed_man = set()

    def add_dis(kind, r, witness, wline, csv_text, w_text, note=''):
        dis.append({'kind': kind, 'order': r.order, 'csvline': r.line, 'mn': r.mn if r.mn else '(no condition)',
                    'witness': witness, 'wline': wline, 'csv': csv_text, 'w': w_text, 'note': note,
                    'syntax': r.syntax})

    recs = []
    desc_diff = []
    desc_same = 0
    aliasmatched = 0
    probe = {'sup_matched': 0, 'sup_agree': 0, 'sup_in_clocks': 0, 'sup_clocks_agree': 0}
    probe['sup_rows'] = sum(1 for e in entries for row in e['rows'] if row['sup'])
    for r in rows:
        rec = {'r': r, 'sd': None, 'man': None, 'brief': None, 'reasons': []}
        recs.append(rec)
        if r.kind == 'inst':
            mn = jmn(r)
            form = (r.mn, r.toks, r.fx)
            cands = sd_by.get(mn, [])
            use_alias = mn in sd_alias_by and (r.alias or not cands)
            if use_alias:
                options = sd_alias_by[mn]
                pick = None
                for (ln, lhs, rhs) in options:
                    lops = len(lhs.split(None, 1)[1].split(',')) if ' ' in lhs else 0
                    bits, why = alias_encoding(lhs, rhs, base_rows, sd_syms, sd_ptr)
                    if lops == len(r.toks) and (pick is None):
                        pick = (ln, lhs, rhs, bits, why)
                if pick is None:
                    ln, lhs, rhs = options[0]
                    bits, why = alias_encoding(lhs, rhs, base_rows, sd_syms, sd_ptr)
                    pick = (ln, lhs, rhs, bits, why)
                ln, lhs, rhs, bits, why = pick
                if bits is None:
                    rec['sd'] = ('alias-uncomputed', ln, '%s = %s' % (lhs, rhs), why)
                else:
                    rec['sd'] = ('alias', ln, '%s = %s' % (lhs, rhs), bits)
                    if bits_equal(bits, r.bits, r.mn):
                        if r.alias:
                            aliasmatched += 1
                    else:
                        add_dis('encoding', r, 'Silicon Doc (alias list)', ln, r.bits, bits,
                                'alias `%s = %s` (%s) gives %s' % (lhs, rhs, why, bitdiff(r.bits, bits)))
            elif cands:
                eq = [c for c in cands if bits_equal(c[3], r.bits, r.mn)]
                if eq:
                    rec['sd'] = ('rows', [c[4] for c in eq])
                    for c in eq:
                        claimed_sd.add(c[4].line)
                    if not any(c[1] == r.toks and c[2] == r.fx for c in eq):
                        c = eq[0]
                        add_dis('form', r, 'Silicon Doc', c[4].line, r.form, form_str(c[0], c[1], c[2]),
                                'row text `%s`' % c[4].text)
                else:
                    near = min(cands, key=lambda c: hamming(c[3], r.bits))
                    rec['sd'] = ('rows', [near[4]])
                    add_dis('encoding', r, 'Silicon Doc', near[4].line, r.bits, near[3],
                            bitdiff(r.bits, near[3]) + '; Silicon Doc row `%s`' % near[4].text)
            # parametric J-event rows as a second Silicon Doc witness
            if r.group == 'Events - Branch' and args.break_join == 'none':
                want = 'JNevent' if r.mn.startswith('JN') else 'Jevent'
                for p in sd_param:
                    if p.mn == want:
                        ok = all(pc in 'vV' or pc == rc for pc, rc in zip(p.bits, r.bits))
                        if not ok:
                            add_dis('encoding', r, 'Silicon Doc (%s pattern)' % want, p.line, r.bits, p.bits,
                                    bitdiff(r.bits, p.bits))
            mc = man_by.get(mn, [])
            if mc:
                eq = [c for c in mc if bits_equal(c[3], r.bits, r.mn)]
                if eq:
                    rec['man'] = eq
                    for c in eq:
                        claimed_man.add(c[4][0]['line'])
                    c0 = eq[0]
                    if not any(c[1] == r.toks and c[2] == r.fx for c in eq):
                        add_dis('form', r, 'PASM2 Manual (syntax line above the opcode table)', c0[4][1]['line'],
                                r.form, form_str(c0[0], c0[1], c0[2]), '')
                    if not any(man_clocks(c[4][0]['clocks']) == csv_clocks(r) for c in eq):
                        add_dis('clocks', r, 'PASM2 Manual (opcode table)', c0[4][0]['line'],
                                '%s / %s' % csv_clocks(r), c0[4][0]['clocks'], 'footnote marks removed')
                    for c in eq:
                        if c[4][0]['sup']:
                            probe['sup_matched'] += 1
                            if man_clocks(c[4][0]['clocks']) == csv_clocks(r) and \
                                    bits_equal(c[3], r.bits, r.mn):
                                probe['sup_agree'] += 1
                            if SUP_RE.search(c[4][0]['raw_clocks']):
                                probe['sup_in_clocks'] += 1
                                if man_clocks(c[4][0]['clocks']) == csv_clocks(r):
                                    probe['sup_clocks_agree'] += 1
                else:
                    near = min(mc, key=lambda c: hamming(c[3], r.bits))
                    rec['man'] = [near]
                    row, s, e = near[4]
                    add_dis('encoding', r, 'PASM2 Manual (opcode table)', row['line'], r.bits, near[3],
                            bitdiff(r.bits, near[3]) + '; syntax line :%d `%s`; table %s' % (
                                s['line'], s['text'], 'aligned row-for-row with its syntax lines' if e['aligned'] else 'not aligned'))
            bc = brief_by.get(mn, [])
            if bc:
                eqf = [c for c in bc if c[1] == r.toks and c[2] == r.fx]
                rec['brief'] = eqf or bc
                if not eqf:
                    add_dis('form', r, 'PASM2 Manual (IN BRIEF)', bc[0][4]['line'], r.form,
                            '; '.join(form_str(c[0], c[1], c[2]) for c in bc), 'row texts: ' + ' | '.join(c[4]['text'] for c in bc))
                else:
                    b = eqf[0][4]
                    if man_clocks(b['clocks']) != csv_clocks(r):
                        add_dis('clocks', r, 'PASM2 Manual (IN BRIEF)', b['cline'], '%s / %s' % csv_clocks(r),
                                b['clocks'], 'footnote marks removed')
                    if b['desc'] == r.desc:
                        desc_same += 1
                    else:
                        desc_diff.append((r, b))
        elif r.kind == 'prefix':
            occ = p_cond.get(r.mn)
            if occ:
                rec['man'] = ('cond', occ)
                if len(set(b for _, b in occ)) > 1 or occ[0][1] != r.bits:
                    add_dis('encoding', r, 'PASM2 Manual (condition table)', occ[0][0], r.bits, occ[0][1], 'COND bits')
        elif r.kind == 'modcz':
            occ = p_mods.get(r.mn)
            if occ:
                rec['man'] = ('mods', occ)
                if occ[0][1] != r.bits:
                    add_dis('encoding', r, 'PASM2 Manual (modifier table)', occ[0][0], r.bits, occ[0][1], 'cccc/zzzz bits')
            sd = sd_mc.get(r.mn) if args.break_join == 'none' else None
            if sd:
                rec['sd'] = ('mc', sd)
                if sd[1] != r.bits:
                    add_dis('encoding', r, 'Silicon Doc (MODCZ constants)', sd[0], r.bits, sd[1], 'cccc/zzzz bits')

    # alias rows share an encoding with their primary row in the CSV itself
    alias_inconsistent = []
    last_primary = None
    for r in rows:
        if r.kind in ('prefix', 'modcz') and not r.alias:
            last_primary = r
        elif r.kind in ('prefix', 'modcz') and r.alias and last_primary is not None:
            if r.bits != last_primary.bits:
                alias_inconsistent.append((r, last_primary))

    # encodings shared by rows that are not marked alias (a design fact, not a conflict)
    byenc = defaultdict(list)
    for r in inst:
        byenc[r.bits].append(r)
    shared = [v for v in byenc.values() if len(set(x.mn for x in v)) > 1 and sum(1 for x in v if not x.alias) > 1]

    # ---- legend (E-026 class), read through the same join
    csv_r = None
    for r in inst:
        if jmn(r) in ('JMP', 'CALL', 'CALLA', 'CALLB', 'CALLD', 'LOC'):
            m = re.search(r'If R = (\d)', r.desc)
            if m:
                csv_r = (r, m.group(1))
                break
    sd_r = None
    if 'R' in sd_key:
        for bit, (ln, txt) in sd_key['R']['lines'].items():
            if 'relative' in txt:
                sd_r = (ln, bit, txt)
    if csv_r and sd_r and sd_rtext and p_rleg:
        c = csv_r[1]
        base = {'kind': 'legend', 'order': csv_r[0].order, 'csvline': csv_r[0].line, 'mn': 'R', 'syntax': 'R bit'}
        if sd_r[1] != c:
            d = dict(base)
            d.update({'witness': 'Silicon Doc (key table)', 'wline': sd_r[0], 'csv': 'R=%s is relative' % c,
                      'w': 'R=%s is relative ("%s")' % (sd_r[1], sd_r[2]),
                      'note': 'CSV row %d "If R = %s ..."; the same Silicon Doc :%d (R=%s relative) and the PASM2 Manual :%d (R=%s relative) agree with the CSV' % (
                          csv_r[0].order, c, sd_rtext[0], sd_rtext[1], p_rleg[0], p_rleg[1])})
            dis.append(d)
        if sd_rtext[1] != c:
            d = dict(base)
            d.update({'witness': 'Silicon Doc (branch text)', 'wline': sd_rtext[0], 'csv': 'R=%s' % c, 'w': 'R=%s' % sd_rtext[1], 'note': ''})
            dis.append(d)
        if p_rleg[1] != c:
            d = dict(base)
            d.update({'witness': 'PASM2 Manual (legend)', 'wline': p_rleg[0], 'csv': 'R=%s' % c, 'w': 'R=%s' % p_rleg[1], 'note': ''})
            dis.append(d)

    # ---- matched / unmatched
    matched, unmatched = [], []
    for rec in recs:
        r = rec['r']
        why = []
        if r.kind == 'inst':
            if rec['sd'] is None:
                why.append('Silicon Doc: no row or alias line for %s' % r.mn)
            elif rec['sd'][0] == 'alias-uncomputed':
                why.append('Silicon Doc: alias line :%d `%s` not computable (%s)' % (rec['sd'][1], rec['sd'][2], rec['sd'][3]))
            if rec['man'] is None:
                if rec['brief']:
                    why.append('PASM2 Manual: no opcode table for %s (IN BRIEF lists it at :%d)' % (r.mn, rec['brief'][0][4]['line']))
                else:
                    why.append('PASM2 Manual: not in the opcode tables or IN BRIEF')
        elif r.kind == 'prefix':
            if rec['man'] is None:
                why.append('PASM2 Manual: %s not in the condition table' % (r.mn or '(blank condition)'))
        else:
            if rec['man'] is None:
                why.append('PASM2 Manual: %s not in the modifier table' % r.mn)
            if rec['sd'] is None:
                why.append('Silicon Doc: %s not in the MODCZ constants' % r.mn)
        rec['reasons'] = why
        (unmatched if why else matched).append(rec)

    # ---- witness rows no CSV row claims
    sd_only = []
    for r in sd_rows:
        if r.mn in SD_PARAM or r.line in claimed_sd:
            continue
        sd_only.append(r)
    man_only = []
    for e in entries:
        for idx, row in enumerate(e['rows']):
            if row['line'] in claimed_man:
                continue
            s = e['syn'][idx] if e['aligned'] and idx < len(e['syn']) else None
            man_only.append((row, s, e))
    return {'rows': rows, 'recs': recs, 'dis': dis, 'matched': matched, 'unmatched': unmatched,
            'stray': stray, 'aliasmatched': aliasmatched, 'sd_rows': sd_rows, 'sd_only': sd_only,
            'man_only': man_only, 'desc_diff': desc_diff, 'desc_same': desc_same, 'csv_r': csv_r,
            'sd_r': sd_r, 'sd_rtext': sd_rtext, 'p_rleg': p_rleg, 'alias_inconsistent': alias_inconsistent,
            'p_cond': p_cond, 'p_mods': p_mods, 'entries': entries, 'brief': p_brief, 'sd_mc': sd_mc,
            'csv_mns': set(r.mn for r in inst), 'probe': probe, 'shared': shared}


def control(res):
    """E-027 and E-026 must be among the disagreements.  The expected Silicon Doc
    lines are found by scanning the Silicon Doc rows directly, not through the join."""
    dis = res['dis']
    lockrel_lines = set(r.line for r in res['sd_rows'] if r.mn == 'LOCKREL')
    e27 = [d for d in dis if d['kind'] == 'encoding' and d['mn'] == 'LOCKREL' and d['witness'] == 'Silicon Doc'
           and d['wline'] in lockrel_lines and d['csv'][7:10] == 'c0l' and d['w'][7:10] == '00l']
    rlines = set(res['sd_r'][:1]) if res['sd_r'] else set()
    e26 = [d for d in dis if d['kind'] == 'legend' and d['witness'] == 'Silicon Doc (key table)' and d['wline'] in rlines]
    side = [d for d in dis if d['kind'] == 'legend' and d['witness'] != 'Silicon Doc (key table)']
    return e27, e26, (not side) and bool(res['csv_r'])


# --------------------------------------------------------------------------
# served YAML (read-only)
# --------------------------------------------------------------------------
def yaml_hits(root, d):
    mn = d['mn'].lower()
    a, b = d['csv'], d['w']
    if not (isinstance(a, str) and isinstance(b, str) and len(a) == 28 and len(b) == 28):
        return []
    hits = []
    for p in glob.glob(os.path.join(root, '**', '*.yaml'), recursive=True):
        base = os.path.splitext(os.path.basename(p))[0].lower()
        try:
            with open(p, encoding='utf-8') as f:
                for n, line in enumerate(f, 1):
                    if not (base == mn or mn in line.lower()):
                        continue
                    c = re.sub(r'\s+', '', line).lower()
                    if a in c:
                        hits.append((os.path.relpath(p, root), n, 'CSV form'))
                    elif b in c:
                        hits.append((os.path.relpath(p, root), n, 'witness form'))
        except (OSError, UnicodeDecodeError):
            pass
    return hits


# --------------------------------------------------------------------------
# report
# --------------------------------------------------------------------------
def render(res, args, out):
    rows = res['rows']
    n = len(rows)
    nm, nu = len(res['matched']), len(res['unmatched'])
    W = out.write
    W('# Instruction CSV reconciliation\n\n')
    W('Inputs: CSV `%s`; Silicon Doc `%s`; PASM2 Manual `%s`. Join: %s.\n\n' % (
        os.path.relpath(args.csv, ROOT), os.path.relpath(args.silicon, ROOT), os.path.relpath(args.pasm2, ROOT),
        'mnemonic + operand form' if args.break_join == 'none' else 'DELIBERATELY BROKEN (' + args.break_join + ')'))
    W('## Counts\n\n')
    W('- CSV instruction rows parsed (header excluded): **%d**; non-numeric records set aside: %d\n' % (n, len(res['stray'])))
    W('- matched: **%d**; unmatched: **%d**; sum **%d** (%s)\n' % (nm, nu, nm + nu, 'equals the parsed count' if nm + nu == n else 'DOES NOT EQUAL THE PARSED COUNT'))
    kinds = defaultdict(int)
    for r in rows:
        kinds[r.kind] += 1
    W('- by row class: instruction %d, instruction-prefix %d, MODCZ operand %d\n' % (kinds['inst'], kinds['prefix'], kinds['modcz']))
    ac = defaultdict(int)
    for r in rows:
        if r.alias:
            ac[r.kind] += 1
    W('- Alias-column rows: %d (instruction %d, instruction-prefix %d, MODCZ operand %d); instruction alias rows whose Silicon Doc alias line reproduces the CSV encoding: %d\n' % (
        sum(ac.values()), ac['inst'], ac['prefix'], ac['modcz'], res['aliasmatched']))
    absent = sorted(set(rec['r'].mn for rec in res['unmatched'] if rec['r'].kind == 'inst' and
                        any(x.startswith('PASM2 Manual: no opcode table') or x.startswith('PASM2 Manual: not in') for x in rec['reasons'])))
    W('- distinct instruction mnemonics with no PASM2 Manual opcode table: %d\n' % len(absent))
    csv_only = [rec['r'] for rec in res['recs'] if rec['sd'] is None and rec['man'] is None and rec['r'].kind != 'prefix']
    W('- CSV-only rows (no counterpart in the Silicon Doc and none in the PASM2 opcode / condition / modifier tables, prefix rows excluded as the Silicon Doc does not carry them): %d\n' % len(csv_only))
    pr = res['probe']
    W('- footnote probe: %d PASM2 opcode-table rows carry a ^{...} mark; %d of them are matched to a CSV row and %d of those agree on encoding and clocks once the mark is removed; %d carry the mark in the Clocks cell and %d of those agree with the CSV clocks\n' % (
        pr['sup_rows'], pr['sup_matched'], pr['sup_agree'], pr['sup_in_clocks'], pr['sup_clocks_agree']))
    W('- alias rows in the prefix / MODCZ groups whose encoding differs from their primary row inside the CSV: %d\n' % len(res['alias_inconsistent']))
    by = defaultdict(list)
    for rec in res['unmatched']:
        key = ' | '.join(sorted(re.sub(r'for \w+', 'for X', re.sub(r':\d+', ':N', x)) for x in rec['reasons']))
        by[key].append(rec)
    W('- unmatched by reason:\n')
    for k, v in sorted(by.items(), key=lambda kv: -len(kv[1])):
        W('  - %d: %s\n' % (len(v), k))
    dk = defaultdict(int)
    for d in res['dis']:
        dk[d['kind']] += 1
    W('- disagreements: %s\n' % (', '.join('%s %d' % (k, v) for k, v in sorted(dk.items())) or 'none'))
    W('- IN BRIEF description text identical to the CSV description (whitespace-normalised): %d; different: %d\n\n' % (
        res['desc_same'], len(res['desc_diff'])))
    W('## Unmatched rows\n\n| # | CSV line | Row | Group | Reason |\n|---|---|---|---|---|\n')
    for rec in res['unmatched']:
        r = rec['r']
        W('| %d | %d | `%s` | %s | %s |\n' % (r.order, r.line, r.syntax, r.group, '; '.join(rec['reasons'])))
    W('\n## Disagreements\n\n')
    for d in res['dis']:
        W('- **%s** `%s` (CSV row %d, line %d, `%s`) vs %s :%d: CSV `%s`; witness `%s`. %s\n' % (
            d['kind'], d['mn'], d['order'], d['csvline'], d['syntax'], d['witness'], d['wline'], d['csv'], d['w'], d['note']))
        for h in d.get('yaml', []):
            W('    - served YAML %s:%d (%s)\n' % (h[0], h[1], h[2]))
    W('\n## Encodings shared by CSV rows not marked alias (informational)\n\n')
    for grp in res['shared']:
        W('- `%s`: %s\n' % (grp[0].bits.upper(), ', '.join('%s (row %d)' % (x.syntax, x.order) for x in grp)))
    W('\n## Silicon Doc EEEE rows no CSV row claims\n\n')
    for r in res['sd_only']:
        W('- :%d `%s`\n' % (r.line, r.text))
    W('\n## PASM2 opcode-table rows no CSV row claims\n\n')
    for row, s, e in res['man_only']:
        W('- :%d `%s` (syntax line %s)\n' % (row['line'], row['bits'], ('`%s`' % s['text']) if s else 'not aligned'))
    W('\n## IN BRIEF descriptions that differ from the CSV description\n\n')
    for r, b in res['desc_diff']:
        W('- CSV row %d `%s` (line %d): `%s`\n  IN BRIEF :%d: `%s`\n' % (r.order, r.syntax, r.line, r.desc, b['dline'], b['desc']))
    W('\n## Matched rows\n\n| # | CSV line | Row | Silicon Doc | PASM2 Manual |\n|---|---|---|---|---|\n')
    for rec in res['matched']:
        r = rec['r']
        sd = rec['sd']
        if sd is None:
            sds = '-'
        elif sd[0] == 'rows':
            sds = ','.join(':%d' % x.line for x in sd[1])
        elif sd[0] == 'alias':
            sds = 'alias :%d' % sd[1]
        else:
            sds = ':%d' % sd[1][0]
        mn = rec['man']
        if mn is None:
            ms = '-'
        elif mn[0] in ('cond', 'mods'):
            ms = ':%d' % mn[1][0][0]
        else:
            ms = ','.join(':%d' % c[4][0]['line'] for c in mn)
        W('| %d | %d | `%s` | %s | %s |\n' % (r.order, r.line, r.syntax, sds, ms))


def main():
    ap = argparse.ArgumentParser(description='Row-level reconciliation of the instruction CSV against the Silicon Doc and the PASM2 Manual.')
    ap.add_argument('--csv', default=DEF_CSV)
    ap.add_argument('--silicon', default=DEF_SD)
    ap.add_argument('--pasm2', default=DEF_PASM)
    ap.add_argument('--out', help='write the full report to this file')
    ap.add_argument('--break-join', choices=('none', 'mnemonic', 'shift'), default='none',
                    help='control: a deliberately wrong join key; the control must then FAIL')
    ap.add_argument('--served-yaml', nargs='?', const=DEF_YAML, default=None,
                    help='root of the served KB; read-only search for the disagreeing encodings')
    args = ap.parse_args()
    res = run(args)
    if isinstance(res, int):
        return res
    n = len(res['rows'])
    nm, nu = len(res['matched']), len(res['unmatched'])
    e27, e26, side_ok = control(res)
    if args.served_yaml:
        for d in res['dis']:
            if d['kind'] == 'encoding':
                d['yaml'] = yaml_hits(args.served_yaml, d)
    print('CSV instruction rows parsed: %d (non-numeric records set aside: %d)' % (n, len(res['stray'])))
    print('matched: %d  unmatched: %d  sum: %d  %s' % (nm, nu, nm + nu, 'OK' if nm + nu == n else 'MISMATCH'))
    dk = defaultdict(int)
    for d in res['dis']:
        dk[d['kind']] += 1
    print('disagreements: %s' % (', '.join('%s %d' % (k, v) for k, v in sorted(dk.items())) or 'none'))
    pr = res['probe']
    print('footnote probe: %d opcode-table rows carry ^{...}; %d matched to a CSV row, %d agree once the mark is removed; marks in Clocks cells: %d, agreeing: %d' % (
        pr['sup_rows'], pr['sup_matched'], pr['sup_agree'], pr['sup_in_clocks'], pr['sup_clocks_agree']))
    print('control E-027 (LOCKREL, Silicon Doc 00L vs CSV C0L): %s' % (
        'reproduced at Silicon Doc :%s' % ','.join(str(d['wline']) for d in e27) if e27 else 'NOT reproduced'))
    print('control E-026 (R key table vs CSV): %s' % (
        'reproduced at Silicon Doc :%s' % ','.join(str(d['wline']) for d in e26) if e26 else 'NOT reproduced'))
    print('control E-026 side check (Silicon Doc branch text :%s and PASM2 legend :%s agree with the CSV): %s' % (
        (res['sd_rtext'] or ('?',))[0], (res['p_rleg'] or ('?',))[0], 'yes' if side_ok else 'NO'))
    ctl = bool(e27) and bool(e26) and side_ok
    print('CONTROL %s (join: %s)' % ('PASS' if ctl else 'FAIL', args.break_join))
    if args.out:
        with open(args.out, 'w', encoding='utf-8') as f:
            render(res, args, f)
        print('report written: %s' % args.out)
    if nm + nu != n or not ctl:
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
