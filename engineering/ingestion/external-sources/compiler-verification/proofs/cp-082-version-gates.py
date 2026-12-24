"""CP-082 and CP-083 proof: version gates of Spin2 names, and where the directive may stand.

Command: python3 proofs/cp-082-version-gates.py
Writes each program to a temporary folder, runs pnut-ts on it (-d for the DEBUG names) and
prints OK (exit 0) or the first error line. Expected result: the two records' tables.
"""
import pathlib
import subprocess
import tempfile

ST = "CON\n  STRUCT pt(x, y)\n"
TK = "VAR\n  LONG stk[64]\n"
TASK = "\nPRI two()\n  repeat\n"


def go(body, pre=""):
    return f"{pre}PUB go() | a, b[4], c[4]\n{body}\n"


# name, first version that accepts it, control version, program, uses DEBUG
GATED = [
    ("LSTRING", 43, 42, go('  a := LSTRING("Hi",0,"x")'), False),
    ("STRUCT", 45, 43, ST + go("  a := 1"), False),
    ("STRUCT bitfield", 45, 43, "CON\n  STRUCT s(LONG.ready[0].mode[3..2])\nVAR\n  s q\n" + go("  q.mode := 2"), False),
    ("SIZEOF", 45, 43, ST + go("  a := SIZEOF(pt)"), False),
    ("DEBUG BOOL", 45, 43, go("  DEBUG(BOOL(a))"), True),
    ("DEBUG C_Z", 46, 45, go("  DEBUG(C_Z)"), True),
    ("TASKSPIN", 47, 46, TK + go("  TASKSPIN(1, two(), @stk)") + TASK, False),
    ("NEWTASK", 47, 46, go("  a := NEWTASK"), False),
    ("THISTASK", 47, 46, go("  a := THISTASK"), False),
    ("TASKHLT", 47, 46, go("  a := TASKHLT"), False),
    ("TASKNEXT", 47, 46, go("  TASKNEXT()"), False),
    ("TASKSTOP", 47, 46, go("  TASKSTOP(1)"), False),
    ("TASKHALT", 47, 46, go("  TASKHALT(1)"), False),
    ("TASKCONT", 47, 46, go("  TASKCONT(1)"), False),
    ("TASKCHK", 47, 46, go("  a := TASKCHK(1)"), False),
    ("TASKID", 47, 46, go("  a := TASKID()"), False),
    ("DITTO", 50, 49, go("  a := 1") + "DAT\n        DITTO   4\n        LONG    $$\n        DITTO   END\n", False),
    ("POW", 51, 50, go("  a := 3.0 POW 4.0"), False),
    ("ENDIANL", 52, 51, go("  a := ENDIANL(1)"), False),
    ("ENDIANW", 52, 51, go("  a := ENDIANW(1)"), False),
    ("DEBUG_END_SESSION", 52, 51, go("  DEBUG(DEBUG_END_SESSION)"), True),
    ("OFFSETOF", 53, 52, ST + go("  a := OFFSETOF(pt.y)"), False),
]
GATED += [(n, 45, 43, go(f"  {n}(@b, @c, 2)"), False) for n in ("BYTESWAP", "WORDSWAP", "LONGSWAP")]
GATED += [(n, 45, 43, go(f"  a := {n}(@b, @c, 2)"), False) for n in ("BYTECOMP", "WORDCOMP", "LONGCOMP")]
GATED += [(n, 51, 50, go(f"  a := {n} 3.0"), False) for n in ("LOG2", "EXP2", "LOG10", "EXP10", "LOG", "EXP")]

SIZE = ST + go("  a := SIZEOF(pt)")
PLACEMENT = [
    ("first line", "{Spin2_v45}\n" + SIZE),
    ("after ' and { } comments and a blank line", "' c\n{ b }\n\n{Spin2_v45}\n" + SIZE),
    ("inside a ' comment", "' {Spin2_v45}\n" + SIZE),
    ("after a bare CON", "CON\n{Spin2_v45}\n" + SIZE),
    ("after a #define", "#define FOO\n{Spin2_v45}\n" + SIZE),
    ("{Spin2_v44}", "{Spin2_v44}\n" + SIZE),
]
OTHER = [
    ("typed pointer ^WORD, no directive", "VAR\n  ^WORD q\n" + go("  [q] := @b")),
    ("TASKWAIT under v47", "{Spin2_v47}\nPUB go()\n  TASKWAIT(1)\n"),
    ("TASKWAIT under v55", "{Spin2_v55}\nPUB go()\n  TASKWAIT(1)\n"),
]


def build(folder, source, debug):
    (folder / "t.spin2").write_text(source)
    run = subprocess.run(["pnut-ts"] + (["-d"] if debug else []) + ["t.spin2"],
                         cwd=folder, capture_output=True, text=True)
    lines = [x.split("t.spin2")[-1] for x in (run.stdout + run.stderr).splitlines() if "error" in x.lower()]
    return "OK" if run.returncode == 0 else f"exit {run.returncode} {lines[0] if lines else ''}"


with tempfile.TemporaryDirectory() as tmp:
    d = pathlib.Path(tmp)
    for name, first, control, src, dbg in sorted(GATED, key=lambda g: (g[1], g[0])):
        print(f"{name}")
        print(f"    none: {build(d, src, dbg)}")
        for v in (control, first):
            print(f"    v{v}: {build(d, '{Spin2_v%d}' % v + chr(10) + src, dbg)}")
    print("PLACEMENT")
    for name, src in PLACEMENT:
        print(f"    {name}: {build(d, src, False)}")
    print("OTHER")
    for name, src in OTHER:
        print(f"    {name}: {build(d, src, False)}")
