#!/bin/bash
# run-bench.sh - build a manifest of P2 test programs from source, run them
# unattended through pnut-term-ts, check each log for the end marker, and
# record the compiler version, each build and every result in run-summary.md.
#
# Usage (from inside this folder):
#   bash run-bench.sh <manifest> [-p <device>] [--from <n>]
#
# Written for bash 3.2 and BSD userland (macOS): only bash 3.2 features
# and options that BSD tools accept.
#
# Manifest: one program per line, "<source> <timeout-s> <expect>".
#   <source> is a .spin2 file, a path relative to this folder.
#   <expect> is END (the program must print the end marker) or
#   no-END (a control that must not).
#   Lines starting with # are comments. Header lines of the form
#   "# wire: P<a> - P<b>" are the wire list.
#
# Wire gate: in a manifest with a wire list, every END program must print a
# line "WIRE GATE: PASSED" (its own check that the wires are in place). A
# program that ends without it stops the run there, so no later program
# runs on a missing or broken wire.
#
# Every program is compiled with "pnut-ts -d" into BUILD_DIR before the
# first load; a compile failure loads nothing. The compiler writes only the
# file named by -o, so nothing else lands beside the source.
#
# Exit codes of this script: 0 manifest finished, 1 stopped (resume with
# --from), 2 bad invocation, bad manifest or compile failure (nothing ran).

# ---- the places that depend on pnut-term-ts and pnut-ts behaviour ----
LOG_DIR="logs"                  # where pnut-term-ts writes its logs
END_MARKER="=== END ==="        # printed by a finished program
SUMMARY="run-summary.md"
BUILD_DIR="build"               # where the .bin files are built
COMPILER_VERSION_FLAG="-V"      # pnut-ts prints its version and exits
# -----------------------------------------------------------------------

MANIFEST=""
DEVICE=""
FROM=1
FAILS=0
RC=0
INTERRUPTED=0
# A trap (not the default) lets bash finish waiting for the terminal, then
# record the interrupt and stop with a resume hint.
trap 'INTERRUPTED=1' INT

say() { printf '%s\n' "$*"; }
note() { printf '%s\n' "$*" >> "$SUMMARY"; }

usage() {
    say "usage: bash run-bench.sh <manifest> [-p <device>] [--from <n>]"
    exit 2
}

# newest_log: print the newest file in LOG_DIR (by mtime), or nothing.
newest_log() {
    _nl=$(ls -t "$LOG_DIR" 2>/dev/null | head -n 1)
    if [ -n "$_nl" ]; then
        printf '%s/%s\n' "$LOG_DIR" "$_nl"
    fi
}

# device_answers: run the device check, copy its raw output into the
# summary; succeed when it exits 0 and lists at least one line of output.
device_answers() {
    say "+ pnut-term-ts -n"
    _out=$(pnut-term-ts -n 2>&1 < /dev/null)
    _rc=$?
    note ""
    note "Device check, pnut-term-ts -n, exit $_rc, raw output:"
    note '```'
    note "$_out"
    note '```'
    if [ "$_rc" -ne 0 ]; then
        return 1
    fi
    if [ -z "$(printf '%s' "$_out" | tr -d ' \t\r\n')" ]; then
        return 1
    fi
    return 0
}

# show_cmd: print the command line exactly as it is about to run.
show_cmd() {
    _line="+"
    for _a in "$@"; do
        case "$_a" in
            '' | *[!A-Za-z0-9._/:=+,@%-]*) _line="$_line '$_a'" ;;
            *) _line="$_line $_a" ;;
        esac
    done
    say "$_line"
}

# run_once <bin> <timeout>: run one program, leave the exit code in RC.
run_once() {
    set -- pnut-term-ts --headless -r "$1" --end-marker "$END_MARKER" --timeout "$2"
    if [ -n "$DEVICE" ]; then
        set -- "$@" -p "$DEVICE"
    fi
    show_cmd "$@"
    "$@" < /dev/null
    RC=$?
}

# row <line> <bin> <expect> <exit> <end> <log> <result>
# (one list item per program run, in run order)
row() {
    note "- line $1: $2, expect $3, exit $4, END found $5, log $6 => $7"
}

resume_hint() {
    _h="bash run-bench.sh $MANIFEST"
    if [ -n "$DEVICE" ]; then
        _h="$_h -p $DEVICE"
    fi
    printf '%s --from %s' "$_h" "$1"
}

# stop_run <line> <message...>: record, tell Stephen, leave.
stop_run() {
    _n=$1
    shift
    note ""
    note "STOPPED at line $_n: $*"
    note "Resume with: $(resume_hint "$_n")"
    say "$*"
    say "Stopped at line $_n. After fixing it, run: $(resume_hint "$_n")"
    exit 1
}

wedge() {
    note ""
    note "replug needed, stopped at line $1"
    say "No answer from the device check: the P2 or its USB link is wedged."
    say "replug needed, stopped at line $1"
    say "Unplug and replug the P2, then run: $(resume_hint "$1")"
    exit 1
}

# ---- arguments -------------------------------------------------------
while [ $# -gt 0 ]; do
    case "$1" in
        -p)
            [ $# -ge 2 ] || usage
            DEVICE=$2
            shift 2
            ;;
        --from)
            [ $# -ge 2 ] || usage
            FROM=$2
            shift 2
            ;;
        -*)
            usage
            ;;
        *)
            [ -z "$MANIFEST" ] || usage
            MANIFEST=$1
            shift
            ;;
    esac
done
[ -n "$MANIFEST" ] || usage
case "$FROM" in
    '' | *[!0-9]*) usage ;;
esac
if [ ! -f "$MANIFEST" ]; then
    say "manifest not found: $MANIFEST"
    say "Run this from inside the bench folder with a manifest that exists."
    exit 2
fi
if ! command -v pnut-term-ts > /dev/null 2>&1; then
    say "pnut-term-ts is not on PATH."
    say "Put pnut-term-ts on PATH, then run the same command again."
    exit 2
fi
if ! command -v pnut-ts > /dev/null 2>&1; then
    say "pnut-ts is not on PATH."
    say "Put pnut-ts on PATH, then run the same command again."
    exit 2
fi

# ---- check the whole manifest before anything runs ---------------------
BAD=0
N=0
SEEN=""
while IFS= read -r LINE <&3 || [ -n "$LINE" ]; do
    N=$((N + 1))
    LINE=${LINE%$'\r'}
    [ "$N" -ge "$FROM" ] || continue
    case "$LINE" in
        '' | '#'*) continue ;;
    esac
    set -- $LINE
    if [ $# -ne 3 ]; then
        say "manifest line $N: need '<source> <timeout-s> <expect>', got: $LINE"
        BAD=1
        continue
    fi
    case "$2" in
        '' | *[!0-9]*)
            say "manifest line $N: timeout must be whole seconds, got: $2"
            BAD=1
            ;;
    esac
    case "$3" in
        END | no-END) ;;
        *)
            say "manifest line $N: expect must be END or no-END, got: $3"
            BAD=1
            ;;
    esac
    case "$1" in
        *.spin2) ;;
        *)
            say "manifest line $N: source must be a .spin2 file, got: $1"
            BAD=1
            ;;
    esac
    if [ ! -f "$1" ]; then
        say "manifest line $N: source not found: $1"
        BAD=1
    else
        # two different sources with one file name would share one .bin
        _nm=$(basename "$1" .spin2)
        if printf '%s\n' "$SEEN" | awk -F'\t' -v n="$_nm" -v p="$1" '$1 == n && $2 != p { f = 1 } END { exit !f }'; then
            say "manifest line $N: another source is already named $_nm.spin2; build file names must be unique: $1"
            BAD=1
        fi
        SEEN="$SEEN
$_nm$(printf '\t')$1"
    fi
done 3< "$MANIFEST"
if [ "$BAD" -ne 0 ]; then
    say "Nothing ran. Fix the manifest or the sources, then run the same command again."
    exit 2
fi

# ---- run header --------------------------------------------------------
_ver=$(pnut-term-ts --version 2>&1 < /dev/null)
if [ $? -ne 0 ] || [ -z "$_ver" ]; then
    _ver="not reported"
else
    _ver=$(printf '%s\n' "$_ver" | head -n 1)
fi
note ""
note "## Run $(date '+%Y-%m-%d %H:%M:%S')"
note ""
note "- manifest: $MANIFEST (from line $FROM)"
note "- OS: $(uname -a)"
note "- terminal version: $_ver"
_cver=$(pnut-ts "$COMPILER_VERSION_FLAG" 2>&1 < /dev/null)
if [ $? -ne 0 ] || [ -z "$_cver" ]; then
    _cver="not reported"
else
    _cver=$(printf '%s\n' "$_cver" | head -n 1)
fi
note "- compiler version (pnut-ts $COMPILER_VERSION_FLAG): $_cver"
if [ -n "$DEVICE" ]; then
    note "- device: $DEVICE"
else
    note "- device: auto-selected"
fi
note "- wire list:"
WIRES=$(grep '^# wire:' "$MANIFEST")
if [ -n "$WIRES" ]; then
    note '```'
    note "$WIRES"
    note '```'
else
    note "  (none in this manifest)"
fi

say "Manifest $MANIFEST, starting at line $FROM. Wires required for this run:"
if [ -n "$WIRES" ]; then
    say "$WIRES"
else
    say "(no wire list in this manifest)"
fi

# ---- build every program from source, before the first load ------------
# Each build starts from no .bin, so a failed compile cannot leave an old
# one behind. All programs are tried, so every failure is reported at once.
mkdir -p "$BUILD_DIR"
note ""
note "Builds (pnut-ts -d, into $BUILD_DIR/):"
note ""
BUILD_FAILS=0
N=0
while IFS= read -r LINE <&3 || [ -n "$LINE" ]; do
    N=$((N + 1))
    LINE=${LINE%$'\r'}
    [ "$N" -ge "$FROM" ] || continue
    case "$LINE" in
        '' | '#'*) continue ;;
    esac
    set -- $LINE
    _src=$1
    _bin="$BUILD_DIR/$(basename "$_src" .spin2).bin"
    rm -f "$_bin"
    # pnut-ts resolves a relative -o path against the source file's folder,
    # not the current one, so the output path is given absolute.
    say "+ pnut-ts -d -o $PWD/$_bin $_src"
    _cout=$(pnut-ts -d -o "$PWD/$_bin" "$_src" 2>&1 < /dev/null)
    _crc=$?
    if [ "$_crc" -ne 0 ] || [ ! -s "$_bin" ]; then
        BUILD_FAILS=$((BUILD_FAILS + 1))
        note "- line $N: $_src => BUILD FAILED (pnut-ts exit $_crc), compiler output:"
        note '```'
        note "$_cout"
        note '```'
        say "Line $N $_src: BUILD FAILED."
        say "$_cout"
        continue
    fi
    _size=$(wc -c < "$_bin" | tr -d ' ')
    note "- line $N: $_src => $_bin, $_size bytes"
done 3< "$MANIFEST"
if [ "$BUILD_FAILS" -ne 0 ]; then
    note ""
    note "Nothing was loaded: $BUILD_FAILS program(s) did not compile."
    say "Nothing was loaded: $BUILD_FAILS program(s) did not compile. Fix the source, then run the same command again."
    exit 2
fi

note ""
note "Results (line = line number in the manifest file):"
note ""

# ---- the run -----------------------------------------------------------
N=0
while IFS= read -r LINE <&3 || [ -n "$LINE" ]; do
    N=$((N + 1))
    LINE=${LINE%$'\r'}
    [ "$N" -ge "$FROM" ] || continue
    case "$LINE" in
        '' | '#'*) continue ;;
    esac
    set -- $LINE
    BIN="$BUILD_DIR/$(basename "$1" .spin2).bin"
    TMO=$2
    EXPECT=$3

    if [ "$INTERRUPTED" -eq 1 ]; then
        stop_run "$N" "Interrupted with Ctrl+C before this line ran."
    fi
    ATTEMPT=0
    while :; do
        BEFORE=$(newest_log)
        run_once "$BIN" "$TMO"
        if [ "$INTERRUPTED" -eq 1 ]; then
            # Ctrl+C reaches the terminal too, which then exits 0: stop here
            # rather than read its log as a result.
            row "$N" "$BIN" "$EXPECT" "$RC" - "$(newest_log)" "STOP: interrupted (Ctrl+C)"
            stop_run "$N" "Interrupted with Ctrl+C. Not a chip result."
        fi
        if [ "$RC" -eq 3 ] && [ "$ATTEMPT" -eq 0 ]; then
            ATTEMPT=1
            note ""
            note "line $N: exit 3 (download failed), retrying once"
            say "Line $N: download failed, retrying once."
            continue
        fi
        break
    done

    case "$RC" in
        1)
            row "$N" "$BIN" "$EXPECT" 1 - - "STOP: port/device error"
            stop_run "$N" "Exit 1: port or device error. Not a chip result."
            ;;
        2)
            row "$N" "$BIN" "$EXPECT" 2 - - "STOP: bad command line"
            stop_run "$N" "Exit 2: bad command line, nothing ran. Not a chip result."
            ;;
        3)
            if device_answers; then
                row "$N" "$BIN" "$EXPECT" 3 - - "FAIL: download failed"
                say "Line $N $BIN: FAIL download failed."
                FAILS=$((FAILS + 1))
                continue
            fi
            row "$N" "$BIN" "$EXPECT" 3 - - "STOP: download failed, device does not answer"
            wedge "$N"
            ;;
        0 | 124 | 125) ;;
        *)
            row "$N" "$BIN" "$EXPECT" "$RC" - - "STOP: unexpected exit code"
            stop_run "$N" "Exit $RC is not a code this runner knows. Not a chip result."
            ;;
    esac

    # exit 0, 124 or 125: the program ran; read the newest log.
    LOG=$(newest_log)
    if [ -z "$LOG" ] || [ "$LOG" = "$BEFORE" ] || [ ! -f "$LOG" ]; then
        row "$N" "$BIN" "$EXPECT" "$RC" - - "FAIL: log file missing"
        say "Line $N $BIN: FAIL log file missing."
        FAILS=$((FAILS + 1))
        continue
    fi
    # Every log's header names the marker ('End Markers: "=== END ==="'), so
    # a plain search finds it in every log. END is found only from the
    # terminal's own detection line, or from a program line that is exactly
    # the marker. (pnut-term-ts v1.1.2 cuts the marker line short when it
    # stops on it, so the detection line is the one that is always there.)
    if grep -F -q "[SYSTEM] End marker \"$END_MARKER\" detected" "$LOG" ||
        awk -v m="$END_MARKER" '{ sub(/\r$/, "") } $0 ~ /\] Cog[0-7]  / { t = $0; sub(/^.*\] Cog[0-7]  /, "", t); if (t == m) f = 1 } END { exit !f }' "$LOG"; then
        FOUND=yes
    else
        FOUND=no
    fi

    # The wire gate: a wired manifest goes on only if the program printed
    # "WIRE GATE: PASSED".
    if [ -n "$WIRES" ] && [ "$EXPECT" = "END" ] && { [ "$FOUND" = "yes" ] || [ "$RC" -eq 125 ]; } &&
        ! awk '{ sub(/\r$/, "") } $0 ~ /\] Cog[0-7]  WIRE GATE: PASSED/ { f = 1 } END { exit !f }' "$LOG"; then
        _why="The program's wire check did not pass (no WIRE GATE: PASSED line)."
        if [ "$RC" -eq 125 ]; then
            _why="No WIRE GATE: PASSED line: the wire check failed, or the log was cut short (exit 125)."
        fi
        row "$N" "$BIN" "$EXPECT" "$RC" "$FOUND" "$LOG" "STOP: wire gate not passed"
        stop_run "$N" "$_why Not a chip result. Check the wires against the list above and refit them."
    fi

    if [ "$RC" -eq 125 ]; then
        row "$N" "$BIN" "$EXPECT" 125 "$FOUND" "$LOG" "WARN: log may be truncated"
        say "Line $N $BIN: log may be truncated (END found: $FOUND)."
        continue
    fi

    if [ "$EXPECT" = "no-END" ]; then
        if [ "$FOUND" = "yes" ]; then
            row "$N" "$BIN" "$EXPECT" "$RC" yes "$LOG" "FAIL: control did not hold (END found)"
            say "Line $N $BIN: FAIL control did not hold (END found)."
            FAILS=$((FAILS + 1))
        elif ! grep -E -q '\] Cog[0-7]  ' "$LOG"; then
            # no program line (only the terminal's own header and [SYSTEM]
            # lines): a dead link looks the same as a hang
            row "$N" "$BIN" "$EXPECT" "$RC" no "$LOG" "FAIL: no output (dead link, control not shown)"
            say "Line $N $BIN: FAIL no output (dead link, control not shown)."
            FAILS=$((FAILS + 1))
        else
            row "$N" "$BIN" "$EXPECT" "$RC" no "$LOG" "PASS: control held (no END)"
            say "Line $N $BIN: control held (no END)."
        fi
        continue
    fi

    if [ "$FOUND" = "yes" ]; then
        if [ "$RC" -eq 0 ]; then
            row "$N" "$BIN" "$EXPECT" 0 yes "$LOG" "PASS: END found (exit 0)"
            say "Line $N $BIN: END found (exit 0)."
        else
            row "$N" "$BIN" "$EXPECT" 124 yes "$LOG" "PASS: END found (timeout elapsed, exit 124)"
            say "Line $N $BIN: END found (timeout elapsed, exit 124)."
        fi
        continue
    fi

    if [ "$RC" -eq 0 ]; then
        row "$N" "$BIN" "$EXPECT" 0 no "$LOG" "FAIL: terminal ended without END"
        say "Line $N $BIN: FAIL terminal ended without END."
        FAILS=$((FAILS + 1))
        continue
    fi

    # exit 124, no END: hung program, or a wedged device.
    if device_answers || device_answers; then
        row "$N" "$BIN" "$EXPECT" 124 no "$LOG" "FAIL: hung"
        say "Line $N $BIN: FAIL hung (timeout, no END)."
        FAILS=$((FAILS + 1))
        continue
    fi
    row "$N" "$BIN" "$EXPECT" 124 no "$LOG" "STOP: timeout, device does not answer"
    wedge "$N"
done 3< "$MANIFEST"

# ---- end of manifest ---------------------------------------------------
note ""
note "Finished $MANIFEST: $FAILS line(s) failed."
say "Finished $MANIFEST: $FAILS line(s) failed. Details are in $SUMMARY."

case "$(basename "$MANIFEST")" in
    manifest-group-a.txt)
        GB="$(dirname "$MANIFEST")/manifest-group-b.txt"
        if [ ! -f "$GB" ]; then
            say "manifest-group-b.txt not found beside $MANIFEST."
            exit 1
        fi
        GBW=$(grep '^# wire:' "$GB")
        note "Group B wire list:"
        note '```'
        note "$GBW"
        note '```'
        say "Group A is done. Group B wire list:"
        say "$GBW"
        say "Fit the Group B wires, then run: bash run-bench.sh manifest-group-b.txt"
        ;;
    manifest-group-b.txt)
        say "leave the wires fitted until the Group B results are read"
        ;;
    *)
        say "Read $SUMMARY."
        ;;
esac
exit 0
