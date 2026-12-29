#!/usr/bin/env bash
# Pure-Python project: nothing to compile but the ELF launchers Mayhem needs as `cmd:`.
# Needs no network (atheris is installed in the image by the Dockerfile) and is idempotent.
set -euo pipefail
[ -n "${SOURCE_DATE_EPOCH:-}" ] || unset SOURCE_DATE_EPOCH
: "${CC:=clang}"
: "${DEBUG_FLAGS:=-g -gdwarf-3}"
: "${SRC:=/mayhem}"
cd "$SRC"
echo "SANITIZER_FLAGS=${SANITIZER_FLAGS:-<unset>} (pure-Python project: not applied to the exec shims; python code runs under the interpreter)"

build_launcher() {
  # $1 = output binary name, $2 = python script (absolute)
  $CC $DEBUG_FLAGS -O1 -DPY_SCRIPT="\"$2\"" -o "$SRC/$1" "$SRC/mayhem/launcher.c"
}

build_launcher fuzz-emoji    "$SRC/mayhem/fuzz_emoji.py"
build_launcher fuzz-emoticons "$SRC/mayhem/fuzz_emoticons.py"
# the functional-test runner is built with normal flags (no sanitizer), like any test build
$CC -O1 -DPY_SCRIPT="\"$SRC/mayhem/run_tests.py\"" -o "$SRC/emot-tests" "$SRC/mayhem/launcher.c"
