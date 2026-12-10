#!/bin/sh
# Differential test of the lwrdsa512 RVV Toom multiplication against the
# published reference.  Run on the K3 board from the repository root:
#   sh vendor/ngcc-opt-rva23/sign-15/tests/run_verify512.sh
set -e
ROOT=$(cd "$(dirname "$0")/../../../.." && pwd)
REF="$ROOT/vendor/ngcc/sign-15/Implementation/Reference_Implementation/lwrdsa512"
OPT="$ROOT/vendor/ngcc-opt-rva23/sign-15"
T=${TMPDIR:-/tmp}/pqf-lwr512-verify
MARCH=rv64imafdcbv_zba_zbb_zbs_zvbb_zvkb_zvbc_zvl256b
rm -rf "$T"; mkdir -p "$T"
cp "$REF/"*.h "$T/"
python3 - "$REF/poly.c" "$T/ref.c" <<'PY'
import sys, pathlib
t = pathlib.Path(sys.argv[1]).read_text()
# only the multiplication part; the rest of poly.c is unchanged in the overlay
head = t[:t.index("static void schoolbook_8(")]
body = t[t.index("static void schoolbook_8("):t.index("void poly_freeze(")]
pathlib.Path(sys.argv[2]).write_text(head + body)
PY
cp "$OPT/poly_lwrdsa512.c" "$ROOT/tests/rva23/sign-15/verify_mul512.c" "$T/"
gcc -O2 -std=gnu11 -fwrapv -fno-strict-aliasing -march=$MARCH -mtune=spacemit-x100 \
    -I"$T" -I"$ROOT/tools/compat/riscv" -Dpol_mul=ref_pol_mul \
    -c -o "$T/ref.o" "$T/ref.c" 2>&1 | head -5
gcc -O2 -std=gnu11 -fwrapv -fno-strict-aliasing -march=$MARCH -mtune=spacemit-x100 \
    -I"$T" -I"$ROOT/tools/compat/riscv" -fPIC -o "$T/test" "$T/verify_mul512.c" \
    "$T/poly_lwrdsa512.c" "$T/ref.o" 2>&1 | head -5
taskset -c 2 "$T/test" | tail -3
