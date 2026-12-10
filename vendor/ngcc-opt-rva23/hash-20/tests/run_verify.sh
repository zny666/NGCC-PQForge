#!/bin/sh
# Differential test + microbenchmark of the Mozi permutation against the
# published reference, for 20 and 24 rounds.  Run on the K3 board from the
# repository root:
#   sh vendor/ngcc-opt-rva23/hash-20/tests/run_verify.sh
set -e
ROOT=$(cd "$(dirname "$0")/../../../.." && pwd)
REF="$ROOT/vendor/ngcc/hash-20/Mozi/Implementations/Reference_Implementation/MOZI-384"
OPT="$ROOT/vendor/ngcc-opt-rva23/hash-20"
T=${TMPDIR:-/tmp}/pqf-mozi-verify
MARCH=rv64imafdcbv_zba_zbb_zbs_zvbb_zvkb_zvbc_zvl256b
rm -rf "$T"; mkdir -p "$T"
cp "$REF/CryptHash_AlgorithmInstance.c" "$T/ref.c"
cp "$REF/CryptHash_AlgorithmInstance.h" "$T/"
cp "$OPT/glue/mozi_perm.c" "$ROOT/tests/rva23/hash-20/verify_perm.c" "$T/"
gcc -O2 -std=gnu11 -fwrapv -fno-strict-aliasing -march=$MARCH -mtune=spacemit-x100 \
    -I"$T" -Dpermutation=ref_permutation -Dhash_sponge=ref_hash_sponge \
    -DCryptHash=ref_CryptHash -o "$T/test" "$T/verify_perm.c" "$T/ref.c" \
    "$T/mozi_perm.c" 2>/dev/null
taskset -c 2 "$T/test" 20
taskset -c 2 "$T/test" 24