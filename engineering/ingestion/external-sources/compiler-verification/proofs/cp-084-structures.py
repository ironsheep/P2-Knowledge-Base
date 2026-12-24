#!/usr/bin/env python3
"""CP-084: which structure forms pnut-ts accepts and refuses.

Writes one program per case into a temporary folder, runs `pnut-ts` on it and
compares the result with the expected one: True for accepted, or the text the
error must hold, so a program refused for another reason counts as wrong.
Exit 0 when every case agrees.
"""
import pathlib
import subprocess
import sys
import tempfile

NAMELESS = "{Spin2_v53}\nCON\n  STRUCT s(LONG.a[0].b[3..1])\nVAR\n  s v\n  s w\nPUB go() | x\n  "
NAMED = ("{Spin2_v53}\nCON\n  STRUCT point(x, y)\n  STRUCT rect(point a, point b)\n"
         "  STRUCT ctl(LONG g, LONG f.a[4])\nVAR\n  point p1, p2\n  rect r\n  ctl q\n"
         "  LONG buf[8]\n  LONG m, n\nPUB go() | x, i\n  ")
DECL = "{Spin2_v45}\nCON\n  STRUCT s(%s)\nPUB go() | x\n  x := SIZEOF(s)\n"
BIG = "{Spin2_v45}\nCON\n  STRUCT big(LONG a[%d])\nVAR\n  big v\nPUB go()\n  f(v)\nPRI f(big p)\n"

SWAP = "Variable needs an operator"

# (name, program, True or the error text)
CASES = [
    ("swap, structure variables", NAMED + "p1 :=: p2\n", True),
    ("swap, members that are structures", NAMED + "r.a :=: r.b\n", True),
    ("swap, LONG members", NAMED + "p1.x :=: p2.x\n", SWAP),
    ("swap, plain longs", NAMED + "m :=: n\n", SWAP),
    ("swap, nameless", NAMELESS + "v :=: w\n", SWAP),
    ("swap, bitfields of a nameless one", NAMELESS + "v.a :=: w.a\n", SWAP),
    ("v, w := w, v, nameless", NAMELESS + "v, w := w, v\n", True),
    ("p1.x, p2.x := p2.x, p1.x", NAMED + "p1.x, p2.x := p2.x, p1.x\n", True),
    ("nameless == and <>", NAMELESS + "x := (v == w) + (v <> w)\n", True),
    ("nameless ~ and ~~", NAMELESS + "v~\n  v~~\n", True),
    ("OFFSETOF, member", NAMED + "x := OFFSETOF(ctl.f)\n", True),
    ("OFFSETOF, bare nameless name", NAMELESS + "x := OFFSETOF(s)\n", True),
    ("OFFSETOF, bitfield of a member", NAMED + "x := OFFSETOF(ctl.f.a)\n", "(m301)"),
    ("OFFSETOF, field of a nameless one", NAMELESS + "x := OFFSETOF(s.a)\n", "(m660)"),
    ("OFFSETOF, structure variable", NAMED + "x := OFFSETOF(q.f)\n", "(m640)"),
    ("address form, constant index", NAMED + "point[@buf][1].y := 2\n", True),
    ("address form, variable index", NAMED + "point[@buf][i].y := 2\n", SWAP),
    ("nameless with a second member", DECL % "LONG.a[0], LONG y", "(m301)"),
    ("nameless with a count", DECL % "LONG[2].a[0]", "(m301)"),
    ("overlapping bitfields", DECL % "LONG f.a[7..0].b[3..0]", True),
    ("bitfield past a BYTE", DECL % "BYTE f.a[8]", "(m680)"),
    ("bitfield range reversed", DECL % "LONG f.a[0..3]", "cannot exceed upper bit"),
    ("member named sub", DECL % "LONG sub", "(m301)"),
    ("15-long structure by value", BIG % 15, True),
    ("16-long structure by value", BIG % 16, "must not exceed 15 longs"),
    ("BYTE parameter", "PUB go()\n  f(1)\nPRI f(BYTE a)\n", "(m220)"),
    ("^BYTE, ^WORD, ^LONG with no directive",
     "VAR\n  ^BYTE pa1\n  ^WORD pb1\n  ^LONG pc1\nPUB go()\n  pc1 := pa1 + pb1\n", True),
    ("ALIGNL and a variable on one VAR line", "VAR\n  BYTE b\n  ALIGNL LONG x\nPUB go()\n  x := b\n", "or end of line"),
    ("ALIGNL on its own VAR line", "VAR\n  BYTE b\n  ALIGNL\n  LONG x\nPUB go()\n  x := b\n", True),
]


def main():
    wrong = 0
    with tempfile.TemporaryDirectory() as folder:
        for name, text, expected in CASES:
            path = pathlib.Path(folder) / "main.spin2"
            path.write_text(text)
            run = subprocess.run(["pnut-ts", str(path)], capture_output=True, text=True)
            error = [l.split(":error:")[-1] for l in (run.stdout + run.stderr).splitlines() if ":error:" in l]
            if expected is True:
                agrees = run.returncode == 0
            else:
                agrees = run.returncode != 0 and bool(error) and expected in error[0]
            wrong += not agrees
            print(f"{'ok   ' if agrees else 'WRONG'} exit {run.returncode}  {name}  {error[0] if error else ''}")
    print(f"{len(CASES)} cases, {wrong} not as expected")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
