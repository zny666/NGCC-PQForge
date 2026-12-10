#!/bin/sh
# Differential test of the overlay's poly_convolution against the published
# reference Toom-Cook-4 and an independent exact schoolbook, for all five
# MAMBA-NIKE parameter sets.  Run on the K3 board from the repository root:
#   sh vendor/ngcc-opt-rva23/kex-06/tests/run_verify.sh
set -e
ROOT=$(cd "$(dirname "$0")/../../../.." && pwd)
REF=$ROOT/vendor/ngcc/kex-06/API_PKC/API_PKC/Implementations/Reference_Implementation
OPT=$ROOT/vendor/ngcc-opt-rva23/kex-06
T=${TMPDIR:-/tmp}/pqf-nike-verify
MARCH=rv64imafdcbv_zba_zbb_zbs_zvbb_zvkb_zvbc_zvl256b
rm -rf "$T"; mkdir -p "$T"
cp "$ROOT/tests/rva23/kex-06/verify_conv.c" "$T/"
for P in MAMBA-NIKE-128 MAMBA-NIKE-192 MAMBA-NIKE-256 MAMBA-NIKE-384 MAMBA-NIKE-512; do
  mkdir -p "$T/$P"
  cp "$REF/$P/"*.h "$T/$P/"
  cp "$REF/$P/toom.c" "$T/$P/toom_ref.c"
  cp "$OPT/poly_rvv.c" "$OPT/asm/nike.S" "$T/verify_conv.c" "$T/$P/"
  gcc -O2 -std=gnu11 -fwrapv -fno-strict-aliasing -march=$MARCH -mtune=spacemit-x100 \
      -I"$T/$P" -o "$T/$P/test" "$T/$P/verify_conv.c" "$T/$P/poly_rvv.c" \
      "$T/$P/toom_ref.c" "$T/$P/nike.S" 2>/dev/null
  echo "== $P"
  taskset -c 2 "$T/$P/test" | tail -2
done