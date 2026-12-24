"""Write the CP-075 limit programs into the directory given as the only argument.

records-255 / records-256: that many one-line debug() statements, all different.
one-record: a single debug() statement with a long string.
all-records: 100 different debug() statements of about 200 characters each.
"""
import pathlib
import sys

HEAD = "CON\n  _clkfreq = 200_000_000\nPUB go()\n"


def program(strings):
    return HEAD + "".join(f'  debug("{s}")\n' for s in strings)


out = pathlib.Path(sys.argv[1])
(out / "records-255.spin2").write_text(program(f"r{i}" for i in range(255)))
(out / "records-256.spin2").write_text(program(f"r{i}" for i in range(256)))
(out / "one-record.spin2").write_text(program(["a" * 600]))
(out / "all-records.spin2").write_text(program(f"{i:03d}" + "a" * 197 for i in range(100)))
