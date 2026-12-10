#!/bin/sh
# Differential + microbenchmark of the constant-index Keccak-f1600 against the
# Lore reference keccak_permute.  Run on the K3 board from the repository root:
#   sh vendor/ngcc-opt-rva23/kem-19/tests/run_verify.sh
set -e
ROOT=$(cd "$(dirname "$0")/../../../.." && pwd)
REF="$ROOT/vendor/ngcc/kem-19/Implementations and Test_Vectors/Implementations/Reference_Implementation/Lore-SHAKE/Lore-L1/fips202.c"
OPT="$ROOT/vendor/ngcc-opt-rva23/kem-19"
T=${TMPDIR:-/tmp}/pqf-lore-keccak
MARCH=rv64imafdcbv_zba_zbb_zbs_zvbb_zvl256b
rm -rf "$T"; mkdir -p "$T"
python3 - "$REF" "$T/ref_perm.c" <<'PY'
import sys, pathlib
t = pathlib.Path(sys.argv[1]).read_text()
core = t[t.index("static const uint64_t keccak_round_constants"):t.index("static uint8_t state_get_byte")]
core = core.replace("static void keccak_permute", "void ref_keccak_permute")
pathlib.Path(sys.argv[2]).write_text("#include <stdint.h>\n#include <string.h>\n\n" + core)
PY
cp "$ROOT/tests/rva23/kem-19/verify_f1600.c" "$OPT/keccak19.c" "$T/"
gcc -O2 -std=gnu11 -march=$MARCH -mtune=spacemit-x100 -o "$T/test" \
    "$T/verify_f1600.c" "$T/ref_perm.c" "$T/keccak19.c"
taskset -c 2 "$T/test"
