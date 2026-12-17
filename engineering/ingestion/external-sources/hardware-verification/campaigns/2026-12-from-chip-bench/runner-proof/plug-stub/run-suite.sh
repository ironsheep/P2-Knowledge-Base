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
    unset STUB_N_RC STUB_HANG STUB_GATE STUB_EXIT STUB_FMT STUB_BANNER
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

# N1 a nodebug@ line: built without -d and loaded with -b on that line only; the
#    flash banner of every load is copied (manifest line 1 is a comment)
setup N1; printf '%s\n' "$A" > "$D/plugs.default"; export STUB_BANNER='* Hi! from FLASH *'
printf '%s\n' "# mixed manifest" "../tests/p.spin2 30 END" "../tests/q.spin2 30 END nodebug@2000000" "../tests/r.spin2 30 END" > "$D/bench/m4.txt"
run m4.txt -p P9cektn7; rc 0
calls "ARGS build/q.bin baud=2000000"; calls "ARGS build/p.bin baud=none"; calls "ARGS build/r.bin baud=none"
nocalls "ARGS build/p.bin baud=2000000"; nocalls "ARGS build/r.bin baud=2000000"
calls "FLAGS q.bin debug=no"; calls "FLAGS p.bin debug=yes"; calls "FLAGS r.bin debug=yes"
has "--timeout 30 -p P9cektn7 -b 2000000"
if [ "$(grep -c '^+ pnut-term-ts --headless.* -b ' "$D/out.txt")" -eq 1 ]; then ok; else bad "-b on one load only"; fi
if [ "$(grep -c '^+ pnut-ts -d -o ' "$D/out.txt")" -eq 2 ]; then ok; else bad "-d on two builds"; fi
if [ "$(grep -c '^+ pnut-ts -o ' "$D/out.txt")" -eq 1 ]; then ok; else bad "no -d on one build"; fi
has "- line 2: flash banner: * Hi! from FLASH *"; has "- line 3: flash banner: * Hi! from FLASH *"; has "- line 4: flash banner: * Hi! from FLASH *"
hasnt "flash banner: hello from"; hasnt "flash banner: INIT"; hasnt "no flash banner"
if [ "$(grep -c 'PASS: END found' "$D/bench/run-summary.md")" -eq 3 ]; then ok; else bad "3 PASS rows"; fi
# N2 any other fourth token, a bad baud, or a fifth field: refused before anything is built
n=0
for _t in "debug" "nodebug" "nodebug@" "nodebug@20x0" "nodebug@-1" "NODEBUG@2000000" "nodebug@2000000 extra"; do
    n=$((n + 1)); setup N2-$n; printf '%s\n' "$A" > "$D/plugs.default"
    printf '%s\n' "# bad fourth field" "../tests/p.spin2 30 END" "../tests/q.spin2 30 END $_t" > "$D/bench/mb.txt"
    run mb.txt -p P9cektn7; rc 2; has "Nothing ran."; nocalls COMPILE; nocalls LOAD; nocalls FLAGS
done
setup N2b; printf '%s\n' "$A" > "$D/plugs.default"
printf '%s\n' "../tests/p.spin2 30 END nodebug@2000000 more" > "$D/bench/mb.txt"
run mb.txt -p P9cektn7; rc 2; has "need '<source> <timeout-s> <expect> [nodebug@<baud>]'"; nocalls COMPILE
setup N2c; printf '%s\n' "$A" > "$D/plugs.default"
printf '%s\n' "../tests/q.spin2 30 END debug" > "$D/bench/mb.txt"
run mb.txt -p P9cektn7; rc 2; has "manifest line 1: fourth field must be nodebug@<baud>, got: debug"; nocalls COMPILE
setup N2d; printf '%s\n' "$A" > "$D/plugs.default"
printf '%s\n' "../tests/q.spin2 30 END nodebug@20x0" > "$D/bench/mb.txt"
run mb.txt -p P9cektn7; rc 2; has "manifest line 1: baud in nodebug@20x0 must be digits"; nocalls COMPILE
for _t in "nodebug@0" "nodebug@02000000"; do
    setup "N2e-$_t"; printf '%s\n' "$A" > "$D/plugs.default"
    printf '%s\n' "../tests/q.spin2 30 END $_t" > "$D/bench/mb.txt"
    run mb.txt -p P9cektn7; rc 2; has "baud in $_t must be digits with no leading zero"; nocalls COMPILE
done
# N5 a nodebug@ line that expects no-END is refused: that verdict reads DEBUG lines
setup N5; printf '%s\n' "$A" > "$D/plugs.default"
printf '%s\n' "../tests/q.spin2 30 no-END nodebug@2000000" > "$D/bench/mb.txt"
run mb.txt -p P9cektn7; rc 2; has "a nodebug@ line must expect END"; nocalls COMPILE; nocalls LOAD
# N6 a nodebug@ line in a wired manifest is refused: the wire gate reads DEBUG lines
setup N6; printf '%s\n' "$A" > "$D/plugs.default"
printf '%s\n' "# wire: P0 - P1" "../tests/p.spin2 30 END" "../tests/q.spin2 30 END nodebug@2000000" > "$D/bench/mb.txt"
run mb.txt -p P9cektn7; rc 2; has "manifest line 3: a nodebug@ line cannot run in a wired manifest"; nocalls COMPILE; nocalls LOAD
# N7 one source with and without nodebug@ is refused (one .bin, built two ways);
#    the same source twice in one mode still runs (control)
setup N7; printf '%s\n' "$A" > "$D/plugs.default"
printf '%s\n' "../tests/q.spin2 30 END" "../tests/q.spin2 30 END nodebug@2000000" > "$D/bench/mb.txt"
run mb.txt -p P9cektn7; rc 2; has "manifest line 2: ../tests/q.spin2 is listed both with and without nodebug@"; nocalls COMPILE
setup N7b; printf '%s\n' "$A" > "$D/plugs.default"
printf '%s\n' "../tests/q.spin2 30 END nodebug@2000000" "../tests/q.spin2 30 END nodebug@2000000" > "$D/bench/mb.txt"
run mb.txt -p P9cektn7; rc 0; hasnt "listed both"
if [ "$(grep -c 'ARGS build/q.bin baud=2000000' "$D/calls.log")" -eq 2 ]; then ok; else bad "two nodebug@ loads of q"; fi
# N8 a blank Cog0 line before the banner is not taken as the banner
setup N8; printf '%s\n' "$A" > "$D/plugs.default"; export STUB_BANNER='   '
run m.txt -p P9cektn7; rc 0; has "- line 2: no flash banner"; hasnt "flash banner:"
# N3 a log with no banner records "no flash banner", not an error
setup N3; printf '%s\n' "$A" > "$D/plugs.default"; export STUB_BANNER=none
run m.txt -p P9cektn7; rc 0; has "- line 2: no flash banner"; has "- line 4: no flash banner"; hasnt "flash banner:"; hasnt "STOP"; hasnt "FAIL"
setup N3b; printf '%s\n' "$A" > "$D/plugs.default"
run m.txt -p P9cektn7; rc 0; has "- line 2: no flash banner"; hasnt "flash banner:"; hasnt "FAIL"
# N4 three-field lines only: no -b, -d on every build
setup N4; printf '%s\n' "$A" > "$D/plugs.default"
run m.txt -p P9cektn7; rc 0; nocalls "baud=2"; nocalls "debug=no"; calls "ARGS build/p.bin baud=none"
if [ "$(grep -c ' -b ' "$D/out.txt")" -eq 0 ]; then ok; else bad "no -b on a three-field manifest"; fi

echo "assertions: $PASS passed, $FAIL failed"
[ -n "$KEEP" ] || rm -rf "$W"
[ "$FAIL" -eq 0 ]
