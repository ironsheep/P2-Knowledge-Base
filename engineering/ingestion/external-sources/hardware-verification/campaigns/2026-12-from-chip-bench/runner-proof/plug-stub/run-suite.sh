#!/bin/bash
# PropPlug-selection suite for bench/run-bench.sh, against the stub pnut-term-ts
# and pnut-ts in bin/. Each case runs a copy of the runner in a fresh folder
# under $TMPDIR; nothing is written beside this file.
#
# Usage: bash run-suite.sh [runner] [shell]
#   runner  default ../../bench/run-bench.sh; give a copy to test a mutation
#   shell   default bash; "bash --posix" for the POSIX-mode pass
# Set KEEP=1 to keep the work folders for inspection. Exit 0 when every
# assertion passes.
HERE=$(cd "$(dirname "$0")" && pwd)
REPO_CF=$(cd "$HERE/../.." && pwd)
RUNNER=${1:-$REPO_CF/bench/run-bench.sh}
SH=${2:-bash}
W=$(mktemp -d "${TMPDIR:-/tmp}/plug-suite.XXXX")
PASS=0; FAIL=0
export PATH="$HERE/bin:$PATH"

A=/dev/tty.usbserial-P9cektn7,P9cektn7
B=/dev/tty.usbserial-Q1zzzz99,Q1zzzz99

ok() { PASS=$((PASS + 1)); }
bad() { FAIL=$((FAIL + 1)); echo "MISSING: $CASE  [$1]"; }
has() { if grep -F -q -- "$1" "$D/out.txt" "$D/bench/run-summary.md" 2>/dev/null; then ok; else bad "$1"; fi; }
hasnt() { if grep -F -q -- "$1" "$D/out.txt" "$D/bench/run-summary.md" 2>/dev/null; then bad "absent: $1"; else ok; fi; }
calls() { if grep -F -q -- "$1" "$D/calls.log" 2>/dev/null; then ok; else bad "calls: $1"; fi; }
nocalls() { if grep -F -q -- "$1" "$D/calls.log" 2>/dev/null; then bad "calls absent: $1"; else ok; fi; }
rc() { if [ "$RC" -eq "$1" ]; then ok; else bad "exit $1 (got $RC)"; fi; }

# setup <case> [real]: fresh folder; "real" copies the staged manifests and sources
setup() {
    CASE=$1
    D="$W/$1"; mkdir -p "$D/bench" "$D/tests"
    cp "$RUNNER" "$D/bench/run-bench.sh"
    if [ "$2" = real ]; then
        cp "$REPO_CF"/bench/manifest-group-a.txt "$REPO_CF"/bench/manifest-group-b.txt "$D/bench/"
        cp "$REPO_CF"/tests/*.spin2 "$D/tests/"
    else
        printf 'x\n' > "$D/tests/p.spin2"; printf 'x\n' > "$D/tests/q.spin2"; printf 'x\n' > "$D/tests/r.spin2"
        printf '%s\n' "# small manifest" "../tests/p.spin2 30 END" "../tests/q.spin2 30 END" "../tests/r.spin2 30 END" > "$D/bench/m.txt"
    fi
    export STUB_DIR="$D"
    unset STUB_N_RC STUB_HANG STUB_GATE STUB_EXIT STUB_FMT
}
run() { (cd "$D/bench" && $SH run-bench.sh "$@" > "$D/out.txt" 2>&1); RC=$?; }

# P1 no -p: refused, plugs listed, nothing built
setup P1; printf '%s\n' "$A" "$B" > "$D/plugs.default"
run m.txt; rc 2; has "-p <serial> is required"; has "/dev/tty.usbserial-Q1zzzz99 serial Q1zzzz99"; nocalls COMPILE; nocalls LOAD
# P2 bad characters
setup P2; printf '%s\n' "$A" > "$D/plugs.default"
run m.txt -p 'P9 cek'; rc 2; has "-p must be a PropPlug serial number"; nocalls COMPILE
# P3 serial not connected
setup P3; printf '%s\n' "$A" "$B" > "$D/plugs.default"
run m.txt -p Z0000000; rc 2; has "PropPlug Z0000000 is not connected"; has "NOT SELECTABLE"; has "Nothing was built or loaded"; nocalls COMPILE; nocalls LOAD
# P4 partial serial refused (the terminal alone would accept it)
setup P4; printf '%s\n' "$A" "$B" > "$D/plugs.default"
run m.txt -p P9ce; rc 2; has "PropPlug P9ce is not connected"; nocalls LOAD
# P5 another plug's serial contains this one
setup P5; printf '%s\n' "/dev/tty.usbserial-XAB12Y,XAB12Y" "/dev/tty.usbserial-AB12,AB12" > "$D/plugs.default"
run m.txt -p AB12; rc 2; has "contains AB12"; nocalls LOAD
# P6 two plugs share the serial
setup P6; printf '%s\n' "/dev/tty.usbserial-A,SAME1234" "/dev/tty.usbserial-B,SAME1234" > "$D/plugs.default"; export STUB_FMT=comma
run m.txt -p SAME1234; rc 2; has "2 listed plugs have the serial SAME1234"; nocalls LOAD
# P7 -n fails at the start
setup P7; printf '%s\n' "$A" > "$D/plugs.default"; export STUB_N_RC=1
run m.txt -p P9cektn7; rc 2; has "pnut-term-ts -n failed (exit 1)"; nocalls LOAD
# P8 no plugs at all
setup P8; : > "$D/plugs.default"
run m.txt -p P9cektn7; rc 2; has "no PropPlug Serial Devices Found"; has "PropPlug P9cektn7 is not connected"; nocalls LOAD
# P9 Group A, the plug listed SECOND, case of -p different: every load reaches it
setup P9 real; printf '%s\n' "$A" "$B" > "$D/plugs.default"
run manifest-group-a.txt -p q1ZZZZ99; rc 0
has "- device: PropPlug serial q1ZZZZ99, at /dev/tty.usbserial-Q1zzzz99"
has "PropPlug q1ZZZZ99 at /dev/tty.usbserial-Q1zzzz99; every load goes to this plug only."
has "Fit the Group B wires, then run: bash run-bench.sh manifest-group-b.txt -p q1ZZZZ99"
if [ "$(grep -c '^LOAD ' "$D/calls.log")" -eq 17 ]; then ok; else bad "17 loads"; fi
if [ "$(grep -c '=> /dev/tty.usbserial-Q1zzzz99$' "$D/calls.log")" -eq 17 ]; then ok; else bad "17 loads to Q1"; fi
nocalls "=> /dev/tty.usbserial-P9cektn7"
if [ "$(grep -c 'PASS: END found' "$D/bench/run-summary.md")" -eq 17 ]; then ok; else bad "17 PASS rows"; fi
# P10 Group B, wire gate passed / failed: the resume hint keeps -p
setup P10 real; printf '%s\n' "$A" "$B" > "$D/plugs.default"; export STUB_GATE=PASSED
run manifest-group-b.txt -p P9cektn7; rc 0; has "leave the wires fitted"; calls "-p P9cektn7 => /dev/tty.usbserial-P9cektn7"
setup P10b real; printf '%s\n' "$A" "$B" > "$D/plugs.default"; export STUB_GATE=FAILED
run manifest-group-b.txt -p P9cektn7; rc 1; has "STOP: wire gate not passed"; has "bash run-bench.sh manifest-group-b.txt -p P9cektn7 --from 22"
# P11 our plug removed before line 3: stop, nothing loaded for line 3, resume keeps -p
#   -n calls: 1 start, 2 before line 2, 3 before line 3, 4 before line 4
setup P11; printf '%s\n' "$A" "$B" > "$D/plugs.default"; printf '%s\n' "$A" > "$D/plugs.3"
run m.txt -p Q1zzzz99; rc 1
has "STOP: PropPlug Q1zzzz99 not selectable"; has "PropPlug Q1zzzz99 is not connected"; has "Nothing was loaded for this line"
has "STOPPED at line 3"; has "bash run-bench.sh m.txt -p Q1zzzz99 --from 3"; has "PropPlug check before line 3"
calls "LOAD build/p.bin"; nocalls "LOAD build/q.bin"; nocalls "LOAD build/r.bin"; nocalls "=> NONE"
# P12 a plug whose serial contains ours appears before line 4: stop
setup P12; printf '%s\n' "$A" > "$D/plugs.default"; printf '%s\n' "/dev/tty.usbserial-XP9cektn7,XP9cektn7" "$A" > "$D/plugs.4"
run m.txt -p P9cektn7; rc 1; has "contains P9cektn7"; has "STOPPED at line 4"; nocalls "LOAD build/r.bin"; nocalls "=> /dev/tty.usbserial-XP9cektn7"
# P13 hang, our plug still listed: FAIL hung, run goes on (other plug present)
setup P13; printf '%s\n' "$A" "$B" > "$D/plugs.default"; export STUB_HANG=q
run m.txt -p P9cektn7; rc 0; has "FAIL: hung"; calls "LOAD build/r.bin -p P9cektn7 => /dev/tty.usbserial-P9cektn7"
# P14 hang, our plug gone but the OTHER plug still listed: wedge (another plug must not count as an answer)
#   -n calls: 1 start, 2 before line 2, 3 before line 3, 4 and 5 the two device checks
setup P14; printf '%s\n' "$A" "$B" > "$D/plugs.default"; printf '%s\n' "$B" > "$D/plugs.4"; printf '%s\n' "$B" > "$D/plugs.5"; export STUB_HANG=q
run m.txt -p P9cektn7; rc 1; has "STOP: timeout, device does not answer"; has "replug needed, stopped at line 3"
has "Unplug and replug the P2 on PropPlug P9cektn7 (only that one), then run: bash run-bench.sh m.txt -p P9cektn7 --from 3"; nocalls "LOAD build/r.bin"
# P15 printed load command carries -p
setup P15; printf '%s\n' "$A" > "$D/plugs.default"
run m.txt -p P9cektn7; rc 0; has "+ pnut-term-ts --headless -r build/p.bin --end-marker '=== END ===' --timeout 30 -p P9cektn7"

# P16 the "<path>,<serial>" listing form is read too
setup P16; printf '%s\n' "$A" "$B" > "$D/plugs.default"; export STUB_FMT=comma
run m.txt -p Q1zzzz99; rc 0; has "- device: PropPlug serial Q1zzzz99, at /dev/tty.usbserial-Q1zzzz99"
if [ "$(grep -c '=> /dev/tty.usbserial-Q1zzzz99$' "$D/calls.log")" -eq 3 ]; then ok; else bad "3 loads to Q1"; fi
# P17 a plug whose serial does not show (Linux-style path), listed first: refused
#   (its hidden serial contains ours, so the terminal's -p would pick it)
setup P17; printf '%s\n' "/dev/ttyUSB0,XP9cektn7" "$A" > "$D/plugs.default"
run m.txt -p P9cektn7; rc 2; has "A listed plug shows no serial"; has "/dev/ttyUSB0 serial (not shown)"; nocalls LOAD
# P18 the measured v1.1.2 listing line, as the real terminal prints it, read directly
setup P18; printf '%s\n' "/dev/tty.usbserial-P9whu7bn,P9whu7bn" "/dev/tty.usbserial-P6yh4spg,P6yh4spg" > "$D/plugs.default"
run m.txt -p P6yh4spg; rc 0; has "- device: PropPlug serial P6yh4spg, at /dev/tty.usbserial-P6yh4spg"
has "pnut-term-ts:  USB #2 [/dev/tty.usbserial-P6yh4spg]"; nocalls "=> /dev/tty.usbserial-P9whu7bn"

echo "assertions: $PASS passed, $FAIL failed"
[ -n "$KEEP" ] || rm -rf "$W"
[ "$FAIL" -eq 0 ]
