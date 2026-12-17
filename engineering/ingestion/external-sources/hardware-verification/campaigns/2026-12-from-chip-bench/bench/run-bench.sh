#!/bin/bash
# run-bench.sh - build a manifest of P2 test programs from source, run them
# unattended through pnut-term-ts, check each log for the end marker, and
# record the compiler version, each build and every result in run-summary.md.
#
# Usage (from inside this folder):
#   bash run-bench.sh <manifest> -p <serial> [--from <n>]
#
# PropPlug: -p is required. <serial> is the full serial number of the
# PropPlug to run against: the end of its path in the "pnut-term-ts -n"
# list (/dev/tty.usbserial-<serial>). Several plugs may
# be connected, and a load sent to the wrong one corrupts whatever that board
# is doing. pnut-term-ts -p takes the FIRST listed plug whose path or serial
# contains the text given, case ignored, and with no -p it may fall back to a
# saved default plug. So before anything is built, and again before every
# load, the runner lists the plugs and goes on only when exactly one listed
# plug has this serial, no other plug's path or serial contains it, and
# every listed plug shows its serial: the plug -p selects is then this one
# and no other. Otherwise nothing is loaded.
#
# Written for bash 3.2 and BSD userland (macOS): only bash 3.2 features
# and options that BSD tools accept.
#
# Manifest: one program per line, "<source> <timeout-s> <expect> [nodebug@<baud>]".
#   <source> is a .spin2 file, a path relative to this folder.
#   <expect> is END (the program must print the end marker) or
#   no-END (a control that must not).
#   The optional fourth field nodebug@<baud> (baud in digits, for example
#   nodebug@2000000) is for a program that only writes to the serial port,
#   with no DEBUG: that line is built without -d and loaded with the terminal's
#   -b <baud> added. A line with three fields is built with -d and loaded
#   without -b. Any other fourth field, or a fifth, is refused before anything
#   is built. A nodebug@ line is judged on the terminal's own end-marker
#   detection only (the other checks read DEBUG output lines), so it must
#   expect END, cannot be in a wired manifest, and its source cannot also be
#   listed without nodebug@ (the two would share one .bin); each is refused.
#   Lines starting with # are comments. Header lines of the form
#   "# wire: P<a> - P<b>" are the wire list.
#
# Wire gate: in a manifest with a wire list, every END program must print a
# line "WIRE GATE: PASSED" (its own check that the wires are in place). A
# program that ends without it stops the run there, so no later program
# runs on a missing or broken wire.
#
# Every program is compiled with "pnut-ts -d" (without -d on a nodebug@ line)
# into BUILD_DIR before the first load; a compile failure loads nothing. The
# compiler writes only the file named by -o, so nothing else lands beside the
# source.
#
# Flash banner: every load first runs the board's flash image, which prints a
# banner line before the terminal reports Prop_Ver and loads the program. The
# first Cog0 line that is not an INIT line, before the first Prop_Ver, is
# copied into run-summary.md for each load; a log with no such line records
# "no flash banner".
#
# Exit codes of this script: 0 manifest finished, 1 stopped (resume with
# --from), 2 bad invocation, bad manifest, the -p PropPlug not selectable at
# the start, or compile failure (nothing ran).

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
    say "usage: bash run-bench.sh <manifest> -p <serial> [--from <n>]"
    say "  <serial> is the full serial number of the PropPlug to use; list them with: pnut-term-ts -n"
    say "  manifest line: <source> <timeout-s> <expect> [nodebug@<baud>]"
    exit 2
}

# newest_log: print the newest file in LOG_DIR (by mtime), or nothing.
newest_log() {
    _nl=$(ls -t "$LOG_DIR" 2>/dev/null | head -n 1)
    if [ -n "$_nl" ]; then
        printf '%s/%s\n' "$LOG_DIR" "$_nl"
    fi
}

# PLUG_AWK: awk functions that split one listed plug into its path and
# serial. pnut-term-ts -n prints one line per plug containing
# "USB #<i> [<entry>]". pnut-term-ts v1.1.2 prints the entry as the device
# path alone, "/dev/tty.usbserial-P9whu7bn", where macOS ends an FTDI
# device's path with its serial number; a build that prints
# "<path>,<serial>" is read too. A plug whose serial shows in neither form
# has serial "".
PLUG_AWK='
function pth(x) { if (index(x, ",")) sub(/,[^,]*$/, "", x); return x }
function ser(x) {
    if (index(x, ",")) { sub(/^.*,/, "", x); return x }
    if (match(x, /usbserial-[^\/]*$/)) return substr(x, RSTART + 10)
    return ""
}'

# plug_list: run "pnut-term-ts -n" and count which listed plugs the -p
# serial selects. Sets PLUG_RC (the listing's exit code), PLUG_OUT (its raw
# output), PLUG_EXACT (plugs whose serial is DEVICE, case ignored),
# PLUG_HITS (plugs whose path or serial contains DEVICE, case ignored: what
# pnut-term-ts -p matches), PLUG_UNKNOWN (plugs whose serial does not show,
# which -p might match unseen), PLUG_PATH (the path of the plug with this
# serial) and PLUG_ALL (every listed plug, one per line, "<path> serial
# <serial>").
plug_list() {
    say "+ pnut-term-ts -n"
    PLUG_OUT=$(pnut-term-ts -n 2>&1 < /dev/null)
    PLUG_RC=$?
    _plugs=$(printf '%s\n' "$PLUG_OUT" | tr -d '\r' | sed -n 's/^.*USB #[0-9][0-9]* \[\(.*\)\].*$/\1/p')
    PLUG_ALL=$(printf '%s\n' "$_plugs" | awk "$PLUG_AWK"'
        NF { s = ser($0); if (s == "") s = "(not shown)"; print pth($0) " serial " s }')
    _counts=$(printf '%s\n' "$_plugs" | awk -v d="$DEVICE" "$PLUG_AWK"'
        BEGIN { d = tolower(d); e = 0; h = 0; u = 0; ep = "" }
        NF {
            p = pth($0); s = ser($0)
            if (s == "") u++
            if (tolower(s) == d) { e++; ep = p }
            if (index(tolower(p), d) || index(tolower(s), d)) h++
        }
        END { print e " " h " " u " " ep }')
    PLUG_EXACT=${_counts%% *}
    _counts=${_counts#* }
    PLUG_HITS=${_counts%% *}
    _counts=${_counts#* }
    PLUG_UNKNOWN=${_counts%% *}
    PLUG_PATH=${_counts#* }
}

# note_plugs <heading>: copy the last listing's raw output into the summary.
note_plugs() {
    note ""
    note "$1, pnut-term-ts -n, exit $PLUG_RC, raw output:"
    note '```'
    note "$PLUG_OUT"
    note '```'
}

# plug_problem: after plug_list, print why a load may not go to DEVICE, or
# nothing when exactly one listed plug has this serial and -p can match no
# other plug.
plug_problem() {
    if [ "$PLUG_RC" -ne 0 ]; then
        printf 'pnut-term-ts -n failed (exit %s), so the PropPlugs could not be listed.' "$PLUG_RC"
    elif [ "$PLUG_EXACT" -eq 0 ]; then
        printf 'PropPlug %s is not connected: no listed plug has that serial.' "$DEVICE"
    elif [ "$PLUG_EXACT" -gt 1 ]; then
        printf '%s listed plugs have the serial %s, so -p cannot tell them apart.' "$PLUG_EXACT" "$DEVICE"
    elif [ "$PLUG_HITS" -ne 1 ]; then
        printf 'Another listed plug'"'"'s path or serial contains %s, and pnut-term-ts -p takes the first match, so the load could go to that plug.' "$DEVICE"
    elif [ "$PLUG_UNKNOWN" -ne 0 ]; then
        printf 'A listed plug shows no serial, so it cannot be ruled out that pnut-term-ts -p %s matches it instead.' "$DEVICE"
    fi
}

# say_plugs: print the plugs the last listing found.
say_plugs() {
    say "PropPlugs listed by pnut-term-ts -n:"
    if [ -n "$PLUG_ALL" ]; then
        say "$PLUG_ALL"
    else
        say "(none)"
    fi
}

# plug_gate <line>: before a load, list the plugs and stop the run unless
# the load can go only to DEVICE.
plug_gate() {
    plug_list
    _why=$(plug_problem)
    if [ -n "$_why" ]; then
        note_plugs "PropPlug check before line $1"
        row "$1" "$BIN" "$EXPECT" - - - "STOP: PropPlug $DEVICE not selectable"
        say "$_why"
        say_plugs
        stop_run "$1" "$_why Nothing was loaded for this line. Not a chip result."
    fi
}

# device_answers: after a failed or hung load, list the plugs, copy the raw
# output into the summary, and succeed when the plug with this serial is
# still listed. (Whether -p can still select only it is checked again before
# the next load.)
device_answers() {
    plug_list
    note_plugs "Device check"
    if [ "$PLUG_RC" -ne 0 ]; then
        return 1
    fi
    if [ "$PLUG_EXACT" -lt 1 ]; then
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

# flash_banner <log>: print the flash image's banner: the first Cog0 line that
# is not an INIT line and not blank, before the first Prop_Ver line. Prints
# nothing when the log has no Prop_Ver line or no such line before it.
flash_banner() {
    awk '
        { sub(/\r$/, "") }
        $0 ~ /\] Prop_Ver/ { if (found) print b; exit }
        !found && $0 ~ /\] Cog0  / {
            t = $0; sub(/^.*\] Cog0  /, "", t)
            if (t !~ /^INIT / && t ~ /[^ ]/) { found = 1; b = t }
        }' "$1"
}

# run_once <bin> <timeout> [baud]: run one program, leave the exit code in RC.
# With a baud, the terminal is given -b <baud>.
run_once() {
    _baud=$3
    set -- pnut-term-ts --headless -r "$1" --end-marker "$END_MARKER" --timeout "$2" -p "$DEVICE"
    if [ -n "$_baud" ]; then
        set -- "$@" -b "$_baud"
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
    printf 'bash run-bench.sh %s -p %s --from %s' "$MANIFEST" "$DEVICE" "$1"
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
    say "No answer from the device check: PropPlug $DEVICE is not listed, so the P2 or its USB link is wedged."
    say "replug needed, stopped at line $1"
    say "Unplug and replug the P2 on PropPlug $DEVICE (only that one), then run: $(resume_hint "$1")"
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
if [ -z "$DEVICE" ]; then
    say "-p <serial> is required: name the PropPlug to run against by its full serial number."
    say "Without it pnut-term-ts may choose a plug on its own, and a load sent to another board corrupts its work."
    plug_list
    say_plugs
    say "Run again with: bash run-bench.sh $MANIFEST -p <serial>"
    exit 2
fi
case "$DEVICE" in
    *[!A-Za-z0-9._-]*)
        say "-p must be a PropPlug serial number (letters, digits, '.', '_' or '-'), got: $DEVICE"
        exit 2
        ;;
esac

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
    if [ $# -ne 3 ] && [ $# -ne 4 ]; then
        say "manifest line $N: need '<source> <timeout-s> <expect> [nodebug@<baud>]', got: $LINE"
        BAD=1
        continue
    fi
    _mode=debug
    if [ $# -eq 4 ]; then
        _mode=nodebug
        case "$4" in
            nodebug@*)
                case "${4#nodebug@}" in
                    '' | *[!0-9]* | 0*)
                        say "manifest line $N: baud in $4 must be digits with no leading zero, as nodebug@<baud>"
                        BAD=1
                        ;;
                esac
                ;;
            *)
                say "manifest line $N: fourth field must be nodebug@<baud>, got: $4"
                BAD=1
                ;;
        esac
        # The program-line checks below (the end-marker line, WIRE GATE: PASSED,
        # a no-END control's "any output") read Cog<n> lines, the form DEBUG output
        # takes in the log. A nodebug@ line is therefore judged on the terminal's
        # own end-marker detection only, which needs expect END and no wire gate.
        if [ "$3" = "no-END" ]; then
            say "manifest line $N: a nodebug@ line must expect END: a no-END control is judged on DEBUG output lines"
            BAD=1
        fi
        if grep -q '^# wire:' "$MANIFEST"; then
            say "manifest line $N: a nodebug@ line cannot run in a wired manifest: the wire gate reads DEBUG output lines"
            BAD=1
        fi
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
        # one source listed with and without nodebug@ would be built twice into one .bin
        elif printf '%s\n' "$SEEN" | awk -F'\t' -v n="$_nm" -v m="$_mode" '$1 == n && $3 != m { f = 1 } END { exit !f }'; then
            say "manifest line $N: $1 is listed both with and without nodebug@; its one .bin can be built only one way"
            BAD=1
        fi
        SEEN="$SEEN
$_nm$(printf '\t')$1$(printf '\t')$_mode"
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
plug_list
_why=$(plug_problem)
if [ -z "$_why" ]; then
    note "- device: PropPlug serial $DEVICE, at $PLUG_PATH"
else
    note "- device: PropPlug serial $DEVICE, NOT SELECTABLE"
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
note_plugs "PropPlug check before the run"
if [ -n "$_why" ]; then
    note ""
    note "Nothing was built or loaded: $_why"
    say "$_why"
    say_plugs
    say "Nothing was built or loaded. Check the serial, then run: bash run-bench.sh $MANIFEST -p <serial>"
    exit 2
fi
say "PropPlug $DEVICE at $PLUG_PATH; every load goes to this plug only."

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
note "Builds (pnut-ts -d, or without -d on a nodebug@ line, into $BUILD_DIR/):"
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
    # -d on every line but a nodebug@ one; left unquoted so an empty flag adds no word
    _dflag=-d
    [ $# -ge 4 ] && _dflag=""
    say "+ pnut-ts ${_dflag:+$_dflag }-o $PWD/$_bin $_src"
    _cout=$(pnut-ts $_dflag -o "$PWD/$_bin" "$_src" 2>&1 < /dev/null)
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
    BAUD=""
    if [ $# -ge 4 ]; then
        BAUD=${4#nodebug@}
    fi

    if [ "$INTERRUPTED" -eq 1 ]; then
        stop_run "$N" "Interrupted with Ctrl+C before this line ran."
    fi
    ATTEMPT=0
    while :; do
        # Plugs can be connected or removed between loads, so every load,
        # a retry included, is checked against the listing just before it.
        plug_gate "$N"
        BEFORE=$(newest_log)
        run_once "$BIN" "$TMO" "$BAUD"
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
    _banner=$(flash_banner "$LOG")
    if [ -n "$_banner" ]; then
        note "- line $N: flash banner: $_banner"
    else
        note "- line $N: no flash banner"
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
        say "Fit the Group B wires, then run: bash run-bench.sh manifest-group-b.txt -p $DEVICE"
        ;;
    manifest-group-b.txt)
        say "leave the wires fitted until the Group B results are read"
        ;;
    *)
        say "Read $SUMMARY."
        ;;
esac
exit 0
