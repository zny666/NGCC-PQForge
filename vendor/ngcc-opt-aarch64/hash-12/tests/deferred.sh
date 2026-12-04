#!/bin/bash
# Prepared only. Parent must release execution after the shared -j14 build.
set -euo pipefail
if [[ "${PQFORGE_IPHE_RELEASE:-}" != "RELEASE IPHE GATES" ]]; then
    printf '%s\n' 'STRICT STATIC: explicit parent release is required.' >&2
    exit 64
fi
if [[ $# != 4 ]]; then
    printf '%s\n' 'usage: deferred.sh CANDIDATE_MODULE_DIR BASELINE_MODULE_DIR HARNESS NEW_OUTPUT_DIR' >&2
    exit 64
fi
OWN="$(cd "$(dirname "$0")/.." && pwd)"
CACHE=/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/hash-12
CANDIDATE=$1
BASELINE=$2
HARNESS=$3
OUT=$4
[[ "$(uname -s)" == Darwin && "$(uname -m)" == arm64 ]]
[[ "$(sysctl -n hw.optional.neon)" == 1 ]]
[[ -x "$HARNESS" && -f "$CACHE/source-pins-c03.sha256" ]]
[[ ! -e "$OUT" ]]
[[ "$OUT" == "$CACHE/"* ]]
# Pins and canonical KAT are checked before compiler or native test execution.
shasum -a 256 -c "$CACHE/source-pins-c03.sha256"
shasum -a 256 -c "$CACHE/kat-byte-pins.sha256"
anchors=0
while read -r expected mode key; do
    [[ "$mode" == strict && -f "$CACHE/frozen-kat/$key" ]]
    actual=$(LC_ALL=C awk '{ sub(/[\r \t]+$/, ""); if (length) print }' \
        "$CACHE/frozen-kat/$key" | shasum -a 256)
    [[ "${actual%% *}" == "$expected" ]]
    anchors=$((anchors + 1))
done < "$CACHE/published/reference/kat.sha256"
[[ $anchors == 12 ]]
mkdir -p "$OUT"
printf '%s\n' "$PQFORGE_IPHE_RELEASE" > "$OUT/parent-release.txt"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export MAKEFLAGS=-j1
CC=${CC:-clang}
FLAGS=(-O2 -std=gnu11 -fno-strict-aliasing -Wall -Wextra)
"$CC" "${FLAGS[@]}" "$OWN/tests/oracle.c" "$OWN/tests/verify.c" \
    "$OWN/tests/abi.S" "$OWN/asm/permutation.S" -o "$OUT/verify"
old_modules=()
for bits in 512 768 1024; do
    p=Iphe-$bits
    [[ -f "$CANDIDATE/lib$p.so" && -f "$BASELINE/lib$p.so" ]]
    old="$OUT/published-$p.dylib"
    "$CC" "${FLAGS[@]}" -dynamiclib \
        -I"$CACHE/published/overlay/glue/$p" \
        "$CACHE/published/overlay/glue/$p/CryptHash_AlgorithmInstance.c" \
        "$CACHE/published/overlay/asm/permutation.S" -o "$old"
    old_modules+=("$old")
done
base_modules=("$BASELINE/libIphe-512.so" "$BASELINE/libIphe-768.so" "$BASELINE/libIphe-1024.so")
new_modules=("$CANDIDATE/libIphe-512.so" "$CANDIDATE/libIphe-768.so" "$CANDIDATE/libIphe-1024.so")
shasum -a 256 "$HARNESS" "${base_modules[@]}" "${new_modules[@]}" \
    "$OUT/verify" "${old_modules[@]}" > "$OUT/runtime-pins.sha256"
"$CC" --version > "$OUT/compiler.txt"
"$OUT/verify" "${base_modules[@]}" "${old_modules[@]}" --published-api \
    > "$OUT/published-api.log" 2>&1
"$OUT/verify" "${base_modules[@]}" "${new_modules[@]}" \
    > "$OUT/candidate-oracle-abi-page.log" 2>&1
for bits in 512 768 1024; do
    p=Iphe-$bits
    for kind in baseline candidate; do
        module="$BASELINE/lib$p.so"
        [[ "$kind" != candidate ]] || module="$CANDIDATE/lib$p.so"
        mkdir -p "$OUT/full-kat/$kind/$p"
        "$HARNESS" --full --out-dir "$OUT/full-kat/$kind/$p" \
            --kat-dir "$CACHE/frozen-kat/$p" \
            --kat-sha "$CACHE/published/reference/kat.sha256" \
            --label "$p" --timeout 0 "$module" \
            > "$OUT/$kind-$p-full-kat.log" 2>&1
    done
done
printf '%s\n' 'PASS correctness gates only; no performance qualification.' > "$OUT/GATES-PASS.txt"
# Timing is a separate parent-owned serial phase. This script never runs it.
