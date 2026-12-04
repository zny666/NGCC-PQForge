#!/usr/bin/env bash
# Parent-only orchestration. This script performs build/KAT/timing when opted in.
set -euo pipefail
if [[ "${1:-}" != "--allow-build-kat-timing" ]]; then
    printf '%s\n' "Parent execution only: pass --allow-build-kat-timing explicitly." >&2
    exit 2
fi
: "${BASELINE:?Set BASELINE to the published reference module package}"
: "${RUNNER:?Set RUNNER to the native benchmark runner}"
: "${HARNESS:?Set HARNESS to the native ngcc_kat harness}"
BASE="${BASE:-/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/laurus-litchi}"
RUN="${RUN:-$BASE/parent-validation}"
HERE="$(dirname "${BASH_SOURCE[0]}")"
ROOT="$(git -C "$HERE" rev-parse --show-toplevel)"
if [[ -e "$RUN" ]]; then
    printf '%s\n' "Refusing an existing evidence directory: $RUN" >&2
    exit 2
fi
mkdir -p "$RUN"
for ID in hash-14 hash-15; do
    TESTS="$ROOT/vendor/ngcc-opt-aarch64/$ID/tests"
    python3 "$TESTS/generate.py" --check > "$RUN/$ID.source-check.log" 2>&1
    python3 "$TESTS/validate.py" --allow-build-and-run \
        --frozen "$BASE/original/$ID" --work-dir "$RUN/$ID-differential" \
        > "$RUN/$ID.differential.log" 2>&1
    python3 "$ROOT/tools/arm_optimization.py" build --id "$ID" \
        --work "$RUN/$ID-work" --output "$RUN/build" --jobs 1 \
        --module-root "$RUN/modules" > "$RUN/$ID.build-driver.log" 2>&1
done
python3 "$ROOT/vendor/ngcc-opt-aarch64/hash-09/tests/validate.py" \
    --id hash-14 --id hash-15 --baseline "$BASELINE" --optimized "$RUN/modules" \
    --harness "$HARNESS" --output "$RUN/full-kat" --workers 1 \
    > "$RUN/full-kat.log" 2>&1
LOCK_RUNNER="${LOCK_RUNNER:-/Users/bytedance/Library/Caches/pqforge-arm-optimization/run-locked.sh}"
bash "$LOCK_RUNNER" python3 "$ROOT/tools/benchmark_arm_optimization.py" \
    --runner "$RUNNER" --baseline "$BASELINE" --optimized "$RUN/modules" \
    --build-report "$RUN/build/hash-14.build.json" \
    --build-report "$RUN/build/hash-15.build.json" \
    --harness "$HARNESS" --output "$RUN/qualification" \
    --id hash-14 --id hash-15 --samples 30 --batches 3 --workers 1 \
    --message-bytes 56 --hash-repetitions 256 --qualify \
    > "$RUN/qualification.log" 2>&1
python3 - "$RUN/qualification/results.json" > "$RUN/coverage-check.log" 2>&1 <<'PY'
import json
import sys
from pathlib import Path

document = json.loads(Path(sys.argv[1]).read_text())
expected = {
    ("hash-14", name) for name in
    ("Laurus-512", "Laurus-768", "Laurus-1024", "Laurus-XOF")
} | {
    ("hash-15", name) for name in
    ("litchi_512", "litchi_768", "litchi_1024", "litchi_xof")
}
rows = document["results"]
if len(rows) != 8 or {(row["id"], row["parameter"]) for row in rows} != expected:
    raise SystemExit("Incomplete eight-parameter coverage; inspect eligibility and run missing full KAT.")
for row in rows:
    if row.get("kat", {}).get("status") != "pass" or len(row.get("records", [])) != 6:
        raise SystemExit(f"Incomplete full KAT / paired measurements: {row['id']} {row['parameter']}")
print("All eight parameters have full KAT and 30x3 paired measurements.")
print("Performance qualification remains per-parameter; inspect results.json before archiving.")
PY
printf '%s\n' "Evidence retained at $RUN. No publication, commit, or push performed."
