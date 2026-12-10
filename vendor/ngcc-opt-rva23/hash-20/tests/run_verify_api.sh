#!/bin/sh
# Full-API differential test of the Mozi overlay against the published
# reference instance, for all six source variants.  Covers every partial-byte
# offset, every rate boundary up to six blocks, 300 random lengths and eight
# XOF output lengths.  Run on the K3 board from the repository root:
#   sh vendor/ngcc-opt-rva23/hash-20/tests/run_verify_api.sh
set -e
ROOT=$(cd "$(dirname "$0")/../../../.." && pwd)
REF="$ROOT/vendor/ngcc/hash-20/Mozi/Implementations/Reference_Implementation"
OPT="$ROOT/vendor/ngcc-opt-rva23/hash-20"
T=${TMPDIR:-/tmp}/pqf-mozi-api
MARCH=rv64imafdcbv_zba_zbb_zbs_zvbb_zvkb_zvbc_zvl256b
rm -rf "$T"; mkdir -p "$T"
cp "$ROOT/tests/rva23/hash-20/verify_api.c" "$OPT/glue/mozi_perm.c" "$T/"
for V in MOZI-384:384:160 MOZI-512:512:128 MOZI-768:768:152 MOZI-1024:1024:120 \
         MOZI-384-XOF:2048:160 MOZI-512-XOF:2048:128; do
  D=$(echo "$V" | cut -d: -f1); DB=$(echo "$V" | cut -d: -f2); RB=$(echo "$V" | cut -d: -f3)
  mkdir -p "$T/$D"
  cp "$REF/$D/CryptHash_AlgorithmInstance.c" "$T/$D/ref.c"
  cp "$REF/$D/CryptHash_AlgorithmInstance.h" "$T/$D/"
  cp "$OPT/glue/CryptHash_$D.c" "$T/$D/opt.c"
  cp "$T/verify_api.c" "$T/mozi_perm.c" "$T/$D/"
  gcc -O2 -std=gnu11 -fwrapv -fno-strict-aliasing -march=$MARCH -mtune=spacemit-x100 \
      -I"$T/$D" -Dpermutation=ref_permutation -DCryptHash=ref_CryptHash \
      -Dhash_sponge=ref_hash_sponge -Dhash_Fsponge=ref_hash_Fsponge \
      -c -o "$T/$D/ref.o" "$T/$D/ref.c" 2>/dev/null
  gcc -O2 -std=gnu11 -fwrapv -fno-strict-aliasing -march=$MARCH -mtune=spacemit-x100 \
      -I"$T/$D" -DDIGEST_BITS=$DB -DRATE_BYTES=$RB \
      -o "$T/$D/test" "$T/$D/verify_api.c" "$T/$D/opt.c" "$T/$D/mozi_perm.c" \
      "$T/$D/ref.o" 2>/dev/null
  echo "== $D"
  taskset -c 2 "$T/$D/test" 2>/dev/null | tail -1
done