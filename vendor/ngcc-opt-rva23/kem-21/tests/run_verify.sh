#!/bin/sh
# Differential test of the Viper Toom arithmetic against the published
# reference, for all five MAMBA-Viper parameter sets.  Covers disjoint and
# aliased outputs for poly_mul, matvec, matTvec and dot.  Run on the K3 board
# from the repository root:
#   sh vendor/ngcc-opt-rva23/kem-21/tests/run_verify.sh
set -e
ROOT=$(cd "$(dirname "$0")/../../../.." && pwd)
REF="$ROOT/vendor/ngcc/kem-21/API_PKC/API_PKC/Implementations/Reference_Implementation"
OPT="$ROOT/vendor/ngcc-opt-rva23/kem-21"
T=${TMPDIR:-/tmp}/pqf-viper-verify
MARCH=rv64imafdcbv_zba_zbb_zbs_zvbb_zvkb_zvbc_zvl256b
rm -rf "$T"; mkdir -p "$T"
cp "$ROOT/tests/rva23/kem-21/verify_arith.c" "$OPT/asm/nike.S" "$T/"
for P in MAMBA-Viper-128 MAMBA-Viper-192 MAMBA-Viper-256 MAMBA-Viper-384 MAMBA-Viper-512; do
  L=${P##*-}
  mkdir -p "$T/$P"
  cp "$REF/$P/"*.h "$T/$P/"
  cp "$REF/$P/viper_arith.c" "$T/$P/ref.c"
  cp "$OPT/glue/viper_arith.c" "$T/verify_arith.c" "$T/nike.S" "$T/$P/"
  gcc -O2 -std=gnu11 -fwrapv -fno-strict-aliasing -march=$MARCH -mtune=spacemit-x100 \
      -I"$T/$P" -DVIPER_LEVEL=$L -Dpoly_mul_basebackend_ref=ref_poly_mul -Dmatvec_basebackend_ref=ref_matvec \
      -DmatTvec_basebackend_ref=ref_matTvec -Ddot_basebackend_ref=ref_dot \
      -c -o "$T/$P/ref.o" "$T/$P/ref.c" 2>/dev/null
  gcc -O2 -std=gnu11 -fwrapv -fno-strict-aliasing -march=$MARCH -mtune=spacemit-x100 \
      -I"$T/$P" -DVIPER_LEVEL=$L -o "$T/$P/test" "$T/$P/verify_arith.c" "$T/$P/viper_arith.c" \
      "$T/$P/nike.S" "$T/$P/ref.o" 2>/dev/null
  echo "== $P"
  taskset -c 2 "$T/$P/test" | tail -2
done
