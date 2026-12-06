"""Cache-only patch, source closure, evidence binding, and verification."""
import csv
import difflib
import hashlib
import json
import shutil
import sys
import tarfile
from pathlib import Path
from driver import L, HEAD, PY, CM, S, lib, overlay, ref, save, sha

def digest(p):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""): h.update(block)
    return h.hexdigest()

def copy(p, d):
    d.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(p, d)

def manifest(paths):
    return {str(p.relative_to(L)): digest(p) for p in sorted(set(paths)) if p.is_file()}

def patch():
    lines = []
    base = L / "installed/project/vendor/ngcc-opt-aarch64/kem-40"
    changed = []
    for p in sorted(overlay().rglob("*")):
        if not p.is_file(): continue
        old = base / p.relative_to(overlay())
        if old.exists() and old.read_bytes() == p.read_bytes(): continue
        rel = "vendor/ngcc-opt-aarch64/kem-40/" + str(p.relative_to(overlay()))
        changed.append(rel)
        lines.append(f"diff --git a/{rel} b/{rel}\n")
        if not old.exists(): lines.append("new file mode 100644\n")
        lines.extend(difflib.unified_diff(
            old.read_text().splitlines(True) if old.exists() else [],
            p.read_text().splitlines(True),
            fromfile="a/" + rel if old.exists() else "/dev/null", tofile="b/" + rel))
    assert len(changed) == 3
    (L / "promotion.patch").write_text("".join(lines))
    save(L / "patch-scope.json", {"changed": changed, "physical_parameter": "yuanyang-1024",
        "preserved_512_config_and_source": True})
    print("patch: three overlay files only")

def seal():
    timing = json.loads((L / "timing-review.json").read_text())
    api = json.loads((L / "direct-api.json").read_text())
    kat = json.loads((L / "kat-parity.json").read_text())
    replay = json.loads((L / "complete-runner-parity.json").read_text())
    oracle = json.loads((L / "oracle-run.stdout").read_text())
    assert timing["timing_gate"] == "PASS"
    assert all(x["status"] == "PASS" for x in (api, kat, replay, oracle))
    assert json.loads((L / "patch-check.exit.json").read_text())["exit"] == 0
    assert sha(lib("installed")) == sha(L / "installed/build/modules/kem-40/lib/libyuanyang-1024.so")
    for side in ("installed", "candidate"):
        assert sha(lib(side)) == timing["libraries"][side]["sha256"]
    runner = json.loads((L / "runner-provenance/build.json").read_text())
    assert sha(L / "timing-runner") == runner["sha256"]
    assert sha(L / "timing-runner") == json.loads((L / "runner-freeze.json").read_text())["sha256"]
    scope = json.loads((L / "scope-proof.json").read_text())
    for name, value in scope["preserved_512_files_sha256"].items():
        assert sha(overlay() / name) == value
    config = json.loads((overlay() / "implementation.json").read_text())
    old = scope["preserved_512_config"]
    assert config["overrides"]["yuanyang-512"] == old["overrides"]["yuanyang-512"]
    assert config["parameters"][:-1] == old["parameters"]
    assert config["assembly"][:-1] == old["assembly"]
    for k in ("schema", "id", "required_features"): assert config[k] == old[k]

    # Validate every complete KAT field against the actual installed API sizes.
    kat_records = []
    for side in ("installed", "candidate"):
        paths = list((L / ("kat-" + side)).iterdir())
        assert len(paths) == 1
        rows = []
        for block in paths[0].read_text().strip().split("\n\n"):
            row = dict(line.split(" = ", 1) for line in block.splitlines())
            assert int(row["Count"]) == len(rows)
            for field in ("Seed", "PK", "SK", "CT", "SS"):
                n = len(bytes.fromhex(row[field]))
                assert n == int(row[field + "_Len"])
                if field != "Seed": assert n == api["sizes"][field.lower()]
            rows.append(row)
        assert len(rows) == 100
        kat_records.append(rows)
    assert kat_records[0] == kat_records[1]
    save(L / "kat-field-validation.json", {"status": "PASS", "records_per_side": 100,
        "validated_byte_fields_per_side": 500, "sizes": api["sizes"]})

    snapshot = L / "source-snapshot"
    base = L / "installed/project"
    selected = [base / "CMakeLists.txt", base / "benchmarks/ngcc-opt-aarch64/comparison.csv", base / "metadata/ngcc/candidates.json",
        base / "metadata/ngcc/performance-policy.json"]
    for tree in ("tools", "cmake", "include", "src/core", "vendor/ngcc/api",
                 "vendor/ngcc/kem-40", "vendor/ngcc-opt-aarch64/kem-40"):
        selected.extend(p for p in (base / tree).rglob("*") if p.is_file() and not p.is_symlink())
    baseline = json.loads((L / "baseline.json").read_text())
    assert baseline["head"] == HEAD
    with (base / "benchmarks/ngcc-opt-aarch64/comparison.csv").open(newline="") as f:
        frozen_rows = sum(1 for _ in csv.DictReader(f))
    assert frozen_rows == 2070
    checked = {}
    with tarfile.open(L / "frozen.tar", "r:") as archive:
        members = {m.name: m for m in archive.getmembers()}
        for p in sorted(set(selected)):
            rel = str(p.relative_to(base))
            if rel not in members or not members[rel].isfile(): continue
            value = hashlib.sha256(archive.extractfile(members[rel]).read()).hexdigest()
            assert value == sha(p)
            other = L / "candidate/project" / rel
            if not rel.startswith("vendor/ngcc-opt-aarch64/"):
                assert sha(other) == value
            if rel in baseline["source_hashes"]: assert baseline["source_hashes"][rel] == value
            copy(p, snapshot / "frozen" / rel)
            checked[rel] = value
    for p in overlay().rglob("*"):
        if p.is_file(): copy(p, snapshot / "candidate-overlay" / p.relative_to(overlay()))
    for p in L.glob("*.py"): copy(p, snapshot / "lane-tools" / p.name)
    for name in ("oracle.c", "forward.S"): copy(L / name, snapshot / "lane-tools" / name)
    for tree in ("timing-source", "runner-provenance", "parent-tools"):
        for p in (L / tree).rglob("*"):
            if p.is_file(): copy(p, snapshot / tree / p.relative_to(L / tree))
    closure = {}
    for name, value in runner["dependencies"].items():
        p = Path(name)
        assert sha(p) == value, name
        d = L / "dependency-closure/runner" / value / p.name
        copy(p, d)
        closure[name] = {"sha256": value, "snapshot": str(d.relative_to(L))}
    tools = {}
    for name in (PY, CM, "/usr/bin/git", "/usr/bin/make", "/usr/bin/tar",
                 "/usr/bin/nm", *runner["toolchain"]):
        p = Path(name).resolve(strict=True)
        tools[name] = {"resolved_path": str(p), "sha256": digest(p)}
    for name in (S / "four-worker-budget/budget.py", S / "run_four_native.py",
                 S / "four-worker-budget/sitecustomize.py"):
        copy(name, snapshot / "admission" / name.name)
    save(L / "source-origin.json", {"head": HEAD, "baseline_csv_rows": frozen_rows,
        "supplied_baseline_table_rows_field": baseline["table_rows"],
        "baseline_table_rows_note": "supplied baseline field is stale (2054); frozen archived CSV has 2070 data rows",
        "frozen_archive_sha256": digest(L / "frozen.tar"), "archive_command": "archive.command.json",
        "selected_frozen_source_sha256": checked, "baseline_hashes_checked_where_present": True,
        "runner_dependency_snapshots": closure, "tools": tools,
        "source_commit_field_note": "455fed5b6879ad7d5e2dbc4af68b73dc0ca5d999 in build receipts is inventory metadata, not lane HEAD",
        "main_head_invariance_required": False, "main_modified": False})

    raw = L / "raw"
    raw.mkdir()
    for p in list(L.iterdir()):
        if p.is_file() and not p.name.startswith(("seal", "verify-seal.")) and (
                p.suffix in (".stdout", ".stderr") or p.name.endswith((".command.json", ".exit.json"))
                or p.name.startswith(("formal-", "complete-runner-records-"))):
            copy(p, raw / p.name)
    for tree in ("kat-installed", "kat-candidate"):
        for p in (L / tree).iterdir(): copy(p, raw / tree / p.name)
    for name in ("installed/build/build.json", "installed/build/kem-40.build.log",
                 "candidate/build/kem-40.build.json", "candidate/build/kem-40.build.log",
                 "installed/cmake/CMakeCache.txt", "installed/cmake/install_manifest.txt",
                 "timing-runner", "kat-runner", "oracle"):
        copy(L / name, raw / name)
    for side in ("installed", "candidate"):
        copy(lib(side), raw / "libraries" / side / lib(side).name)
        for p in (L / side / "work/kem-40/build/yuanyang-1024").glob("*.o"):
            copy(p, raw / "objects" / side / p.name)
    with (raw / "stage-times.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["physical_parameter", "side", "batch", "sample", "operation", "wall_ns", "cpu_ns"])
        for side in ("installed", "candidate"):
            for batch in range(3):
                data = json.loads((L / f"formal-{side}-{batch}.json").read_text())
                for i, (w, c) in enumerate(zip(data["measurements"], data["cpu_measurements"])):
                    for op in w: writer.writerow(["yuanyang-1024", side, batch, i, op, w[op], c[op]])
    limitations = [
        "100 generated KAT records exact per side; only first 10 match submitted strict KAT manifest.",
        "ASAN/UBSAN covers C oracle and glue only. Assembly uninstrumented; guards and protected pages exercise accesses.",
        "Complete API libraries ordinary O2, not sanitizer builds. Static ABI/disassembly audit only; no dynamic ABI sentinel.",
        "No NULL or physically short buffers; full buffers with changed claims and byte offsets tested.",
        "Unchanged qntt_inverse_residue has 512-style stages for 1024; no 1024 mathematical inverse claim for that helper.",
        "Reference encapsulation hashes claimed pk length without validation; preserved, not hardened.",
        "Implicit rejection oracle derives H(Kprime||ct||43) independently but uses the installed pseudohash primitive.",
        "Full native reference build stdout/stderr combined; actual make command retained in tool-build_ngcc command record.",
        "One shared-budget formal sequence, no retiming; unpinned macOS, no cross-OS or big-endian claim.",
        "libSystem runtime in dyld cache; SDK stub and OS identity retained rather than standalone runtime hash.",
        "Promoted 512 config entry and source bytes exactly preserved; shared assembly list gains separate 1024 leaf.",
        "Supplied baseline.json table_rows is stale at 2054; frozen CSV independently parsed and bound at 2070.",
        "Seal/verification self logs excluded from their own hashes to avoid circular binding."]
    w, c = [timing["statistics"][clock]["e2e_reduction_percent"] for clock in ("wall", "cpu")]
    result = {"status": "PROMOTE", "sealed": True, "parent_review_required": True,
        "head": HEAD, "baseline_csv_rows": 2070, "id": "kem-40", "name": "yuanyang1024",
        "parameter": "yuanyang-1024", "reference_metadata_instance": "YuanYang-KEM",
        "approaches": 1, "formal_campaigns": 1, "paired_batches": 3, "samples_per_side": 90,
        "wall_e2e_reduction_percent": w, "cpu_e2e_reduction_percent": c,
        "timing": timing, "kat": kat, "complete_runner_parity": replay, "oracle": oracle,
        "direct_api_counts": {k: api[k] for k in ("paired_exact_checks", "cross_decapsulations",
            "length_failures", "independently_checked_implicit_rejections", "offsets")},
        "sizes": api["sizes"], "scope": "one 4-lane forward Montgomery .S leaf, ht>=4; scalar ht1/2 unchanged",
        "drng": "165-byte exact post-operation state + next64 + state after next64; complete bytes retained",
        "build": {"ordinary_O2": True, "jobs": 1, "math_threads": 1,
            "reference_install": "install-receipt.json", "candidate_receipt": "candidate/build/kem-40.build.json",
            "dependencies": "dependency-audit.json", "source_origin": "source-origin.json"},
        "preserved_512": scope["preserved_512_files_sha256"], "limitations": limitations,
        "repository_modified": False, "commit_push_publication": False,
        "paths": {n: str(L / n) for n in ("result.json", "RESULT.md", "promotion.patch",
            "source-manifest.json", "proof-manifest.json", "FINAL-BINDING.json", "raw", "source-snapshot",
            "dependency-closure", "direct-api.json", "complete-runner-parity.json")}}
    save(L / "result.json", result)
    report = f"""# Yuanyang-1024 AArch64 Result

Decision: PROMOTE, cache-only pending independent parent verification.
Physical parameter: kem-40 / yuanyang-1024. Metadata instance: YuanYang-KEM.
Frozen HEAD: {HEAD}; baseline CSV: 2070 rows. Main may advance externally.

One approach and one formal sequence. Genuine 4-lane NEON Montgomery forward
butterfly; ht>=4 only, scalar ht1/2 and canonical reduction cadence unchanged.
1024 bitrev10 roots independently generated and checked. Promoted 512 source
bytes and config entry exactly preserved. Patch changes three overlay files only.

## Performance
30 samples x 3 paired batches per side, original 48-byte sample-index seed,
56-byte message argument. E2E is actual keygen+encaps+decaps per sample.
Wall mean reduction {w['mean']:.6f}%; median {w['median']:.6f}%.
CPU mean reduction {c['mean']:.6f}%; median {c['median']:.6f}%.
All wall thresholds >=1%, CPU reductions positive. No second approach or retiming.
540 wall and 540 CPU stage times retained in raw/stage-times.csv and original JSON.

## Correctness
100 complete generated KAT records per side, exact full files and lengths.
First 10 match the frozen strict submitted KAT manifest; no claim of 100 official vectors.
PK/SK/CT/SS lengths: {api['sizes']['pk']}/{api['sizes']['sk']}/{api['sizes']['ct']}/{api['sizes']['ss']} bytes.
450 paired exact API checks, 60 cross-decapsulations, 180 real length failures,
90 independently derived implicit rejection cases; offsets 0/1/3/7/15, guards,
input immutability, exact post-operation 165-byte DRNG state and next64.
Complete 30-record replay per side reconstructs all 90 formal checksums per side;
full keys, ciphertexts, secrets, statuses, lengths and DRNG bytes retained.
Oracle: {oracle['kernel_cases']} kernel cases, {oracle['partial_forward_cases']} partial forwards,
{oracle['pointwise_alias_cases']} alias cases, {oracle['scalar_checks']} scalar checks.

## Binding
Ordinary O2/jobs1 reference build, real CMake install, exact installed library bytes.
Unchanged arm_optimization.py candidate build; complete receipts and native commands,
exits, full outputs, source/dependency/SDK/tool identities, objects and disassemblies.
source-manifest.json, proof-manifest.json and FINAL-BINDING.json bind the evidence.
Parent must independently verify patch, arithmetic, full bytes, raw statistics,
ordinary parent rebuild and ABI before publication. No main writes, commit or push.

## Limits
""" + "\n".join("- " + x for x in limitations) + "\n"
    (L / "RESULT.md").write_text(report)
    save(L / "checkpoint.json", {"phase": "sealed", "head": HEAD, "parameter": "yuanyang-1024",
        "status": "PROMOTE", "approaches": 1, "formal_campaigns_completed": 1})
    sources = [p for tree in ("source-snapshot", "dependency-closure")
               for p in (L / tree).rglob("*") if p.is_file()]
    proofs = [p for p in raw.rglob("*") if p.is_file()]
    for name in ("result.json", "RESULT.md", "promotion.patch", "source-origin.json", "scope-proof.json",
        "dependency-audit.json", "timing-review.json", "kat-parity.json", "direct-api.json",
        "complete-runner-parity.json", "kat-field-validation.json", "install-receipt.json",
        "runner-freeze.json", "baseline.json", "contract.md", "contract-r06.md",
        "assignments.json", "selection.json", "checkpoint.json", "patch-scope.json"):
        proofs.append(L / name)
    sm, pm = manifest(sources), manifest(proofs)
    save(L / "source-manifest.json", {"schema": 1, "files": sm})
    save(L / "proof-manifest.json", {"schema": 1, "files": pm})
    save(L / "FINAL-BINDING.json", {"schema": 1, "status": "PROMOTE", "head": HEAD,
        "parameter": "yuanyang-1024", "reference_metadata_instance": "YuanYang-KEM",
        "source_manifest_sha256": sha(L / "source-manifest.json"),
        "proof_manifest_sha256": sha(L / "proof-manifest.json"),
        "result_sha256": sha(L / "result.json"), "patch_sha256": sha(L / "promotion.patch"),
        "frozen_archive_sha256": digest(L / "frozen.tar"), "libraries": timing["libraries"],
        "runner_sha256": sha(L / "timing-runner"), "source_entries": len(sm), "proof_entries": len(pm),
        "self_log_exclusions": ["seal*", "verify-seal.*"]})
    print("sealed", len(sm), len(pm))

def verify():
    binding = json.loads((L / "FINAL-BINDING.json").read_text())
    count = 0
    for name, key in (("source-manifest.json", "source_manifest_sha256"),
                      ("proof-manifest.json", "proof_manifest_sha256")):
        assert sha(L / name) == binding[key]
        for name, value in json.loads((L / name).read_text())["files"].items():
            assert digest(L / name) == value, name
            count += 1
    assert sha(L / "result.json") == binding["result_sha256"]
    assert sha(L / "promotion.patch") == binding["patch_sha256"]
    assert sha(L / "timing-runner") == binding["runner_sha256"]
    assert digest(L / "frozen.tar") == binding["frozen_archive_sha256"]
    for side, row in binding["libraries"].items(): assert sha(lib(side)) == row["sha256"]
    save(L / "seal-verification.json", {"status": "PASS", "verified_manifest_entries": count,
        "binding_sha256": sha(L / "FINAL-BINDING.json")})
    print("verification PASS", count)

if __name__ == "__main__":
    {"patch": patch, "seal": seal, "verify": verify}[sys.argv[1]]()
