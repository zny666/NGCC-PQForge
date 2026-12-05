import difflib
import hashlib
import json
import shutil
import sys
import tarfile
from pathlib import Path
from driver import L, HEAD, PY, CM, lib, ref, overlay, run, save, sha

def streaming_sha(p):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for block in iter(lambda: f.read(1024*1024), b""): h.update(block)
    return h.hexdigest()

def copy(path, destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(path, destination)

def manifest(paths):
    return {str(p.relative_to(L)): streaming_sha(p) for p in sorted(set(paths)) if p.is_file()}

def seal():
    timing = json.loads((L/"timing-review.json").read_text())
    kat = json.loads((L/"kat-parity.json").read_text())
    api = json.loads((L/"direct-api.json").read_text())
    oracle = json.loads((L/"oracle-run.stdout").read_text())
    dependency = json.loads((L/"dependency-audit.json").read_text())
    assert timing["timing_gate"] == "PASS"
    assert kat["status"] == api["status"] == oracle["status"] == "PASS"
    assert kat["official_matched_records"] == [10]
    for side in ("installed", "candidate"):
        assert sha(lib(side)) == timing["libraries"][side]["sha256"]
    assert sha(lib("installed")) == sha(L/"installed/build/modules/kem-40/lib/libyuanyang-512.so")
    runner = json.loads((L/"runner-provenance/build.json").read_text())
    assert sha(L/"timing-runner") == runner["sha256"] == json.loads((L/"runner-freeze.json").read_text())["sha256"]

    snapshot = L/"source-snapshot"
    base = L/"installed/project"
    selected = []
    for tree in ("tools", "vendor/ngcc/api", "vendor/ngcc/kem-40"):
        selected += [p for p in (base/tree).rglob("*") if p.is_file() and not p.is_symlink()]
    selected += [base/"CMakeLists.txt", base/"metadata/ngcc/candidates.json",
                 base/"metadata/ngcc/performance-policy.json"]
    selected += [p for p in (base/"cmake").rglob("*") if p.is_file()]
    selected += [p for p in (base/"include").rglob("*") if p.is_file()]
    selected += [p for p in (base/"src/core").rglob("*") if p.is_file()]
    vendor_equal = []
    baseline = json.loads((L/"baseline.json").read_text())["source_hashes"]
    archive_checks = {}
    with tarfile.open(L/"frozen.tar", "r:") as archive:
        members = {m.name: m for m in archive.getmembers()}
        for p in sorted(set(selected)):
            rel = str(p.relative_to(base))
            if rel not in members: continue
            member = members[rel]
            if not member.isfile(): continue
            digest = hashlib.sha256(archive.extractfile(member).read()).hexdigest()
            assert digest == sha(p)
            other = L/"candidate/project"/rel
            assert other.is_file() and sha(other) == digest
            if rel in baseline: assert baseline[rel] == digest
            archive_checks[rel] = digest
            copy(p, snapshot/"frozen"/rel)
            if rel.startswith("vendor/ngcc/kem-40/Implementations/"):
                vendor_equal.append(rel)
    assert len(vendor_equal) > 30
    for p in overlay().rglob("*"):
        if p.is_file(): copy(p, snapshot/"candidate-overlay"/p.relative_to(overlay()))
    for p in L.glob("*.py"): copy(p, snapshot/"lane-tools"/p.name)
    copy(L/"oracle.c", snapshot/"lane-tools/oracle.c")
    copy(L/"forward.S", snapshot/"lane-tools/forward.S")
    for tree in ("timing-source", "runner-provenance", "parent-tools"):
        for p in (L/tree).rglob("*"):
            if p.is_file(): copy(p, snapshot/tree/p.relative_to(L/tree))
    runner_closure = {}
    for value, digest in runner["dependencies"].items():
        p = Path(value)
        assert p.is_file() and sha(p) == digest, value
        destination = L/"dependency-closure/runner"/digest/p.name
        copy(p, destination)
        runner_closure[value] = {"sha256": digest, "snapshot": str(destination.relative_to(L))}
    tools = {}
    for value in (PY, CM, "/usr/bin/git", "/usr/bin/make", "/usr/bin/tar",
                  "/Library/Developer/CommandLineTools/usr/bin/ld", *runner["toolchain"]):
        p = Path(value).resolve(strict=True)
        tools[value] = {"resolved_path": str(p), "sha256": streaming_sha(p)}
    save(L/"source-origin.json", {
        "head": HEAD, "frozen_archive_sha256": streaming_sha(L/"frozen.tar"),
        "archive_command": "archive.command.json", "archive_exit": "archive.exit.json",
        "selected_files_equal_archive": archive_checks, "vendor_reference_bytes_unchanged": vendor_equal,
        "baseline_hashes_checked_where_present": True,
        "source_commit_field_note": "ordinary build inventory harness_commit 455fed5b6879ad7d5e2dbc4af68b73dc0ca5d999 is inventory metadata; authoritative frozen HEAD/archive and selected-file byte checks above",
        "runner_dependency_snapshots": runner_closure, "tools": tools})

    assert json.loads((L/"patch-check.exit.json").read_text())["exit"] == 0

    report = L/"installed/build/build.json"
    build = json.loads(report.read_text())
    argv = ["make", "-k", "-C", str(L/"installed/work/kem-40"), "lib/libyuanyang-512.so", "-j1",
            "NGCC_CFLAGS="+build["cflags"], "NGCC_CXXFLAGS="+build["cxxflags"],
            "CC=clang", "CXX=clang++", "NGCC_LDFLAGS=-dynamiclib -Wl,-undefined,error",
            "NGCC_LDLIBS=-lm -L/opt/homebrew/opt/openssl@3/lib -L/opt/homebrew/opt/gmp/lib", "-B"]
    save(L/"reference-native-invocation.json", {
        "argv": argv, "provenance": "reconstructed from unchanged ordinary builder invocation, flags report, platform and selection; not a newly executed command",
        "build_exit": build["candidates"][0]["build_exit"],
        "stdout_stderr_combined": "installed/build/kem-40.build.log",
        "coordinator_command": "build-installed.command.json",
        "coordinator_stdout": "build-installed.stdout", "coordinator_stderr": "build-installed.stderr"})
    raw = L/"raw"; raw.mkdir()
    excluded = ("seal.", "seal-", "verify-seal.")
    for p in list(L.iterdir()):
        if p.is_file() and not p.name.startswith(excluded) and (
            p.suffix in (".stdout", ".stderr") or p.name.endswith((".command.json", ".exit.json")) or p.name.startswith("formal-")):
            copy(p, raw/p.name)
    for tree in ("kat-installed", "kat-candidate"):
        for p in (L/tree).iterdir(): copy(p, raw/tree/p.name)
    for path in ("installed/build/build.json", "installed/build/kem-40.build.log",
                 "candidate/build/kem-40.build.json", "candidate/build/kem-40.build.log",
                 "installed/cmake/CMakeCache.txt", "installed/cmake/install_manifest.txt",
                 "candidate/build/modules/kem-40/lib/libyuanyang-512.so",
                 "installed/prefix/lib/pqforge/modules/kem-40/lib/libyuanyang-512.so",
                 "timing-runner", "kat-runner", "oracle"):
        copy(L/path, raw/path)
    for tree in ("candidate/work/kem-40/build/yuanyang-512", "installed/work/kem-40/build/yuanyang-512"):
        for p in (L/tree).glob("*.o"): copy(p, raw/tree/p.name)
    w, c = (timing["statistics"][s]["e2e_reduction_percent"] for s in ("wall", "cpu"))
    result = {
        "status": "PROMOTE", "sealed": True, "parent_review_required": True,
        "head": HEAD, "id": "kem-40", "parameter": "yuanyang-512", "metadata_instance_alias": "YuanYang-KEM",
        "approaches": 1, "formal_campaigns": 1, "paired_batches": 3, "samples_per_side": 90,
        "wall_e2e_reduction_percent": w, "cpu_e2e_reduction_percent": c,
        "timing": timing, "kat": kat,
        "direct_api_counts": {key: api[key] for key in ("paired_exact_checks", "cross_decapsulations",
             "length_failures", "independently_checked_implicit_rejections", "offsets")},
        "oracle": oracle,
        "build": {"ordinary_O2": True, "jobs": 1, "math_threads": 1,
             "reference_real_cmake_install": "install-receipt.json",
             "candidate_unchanged_arm_builder": "build-candidate.command.json",
             "source_provenance": "source-origin.json", "dependency_audit": "dependency-audit.json"},
        "scope": "one NEON .S forward Montgomery butterfly, ht>=4; other functions, partial logn assertion, scalar ht1/2, pointwise alias paths unchanged",
        "limitations": [
            "Official frozen KAT manifest covers 10 records; these match strict canonical hash. 100 generated full records per side exact equal, no claim of 100 submitted official vectors.",
            "ASAN/UBSAN instrument the C oracle and glue only; assembly uninstrumented. Guard bytes and protected page boundaries directly exercise assembly memory accesses. Complete API libraries ordinary O2, not sanitizer builds.",
            "Dynamic ABI sentinel not run; static caller-saved register and full library disassembly audit provided.",
            "No NULL pointers or physically short allocations tested; full-sized safe buffers and changed length claims tested.",
            "Public checksum equality binds only public outputs; direct API and KAT bind all secrets and full DRNG state.",
            "No cross-OS build or big-endian claim; tested arm64 macOS. libSystem runtime resides in dyld cache; SDK stub and OS/build identities retained.",
            "Reference make argv reconstructed explicitly from preserved unchanged builder/flags/selection; its full original stdout+stderr combined build log and exit retained.",
            "Single shared-budget formal campaign only; no exclusive retiming or repeated timing selection."],
        "repository_modified": False, "commit_or_push": False,
        "paths": {name: str(L/name) for name in ("result.json", "promotion.patch", "source-manifest.json",
                 "proof-manifest.json", "FINAL-BINDING.json", "raw", "dependency-closure", "source-snapshot")}}
    save(L/"result.json", result)
    text = f"""# Yuanyang-512 AArch64 Lane Result

Decision: PROMOTE candidate for independent parent review, not publication.
Frozen HEAD: `{HEAD}`. Only physical `kem-40/yuanyang-512`; metadata alias `YuanYang-KEM` retained separately.

## Change
One approach: four-lane NEON Montgomery forward butterflies in a genuine `.S` leaf.
Only forward stages with ht >= 4 dispatch to assembly. Original partial logn 1..9
assertion, scalar ht=1/2, inverse transforms, pointwise alias behavior, vendor reference
bytes, and all API/DRNG paths are preserved. See scope-proof.json and dependency-audit.json.

## Measurement
One formal campaign, 30 samples x 3 paired batches per side, original runner/seed schedule,
56 bytes, jobs=1/maththreads=1, same existing shared four-worker admission.
E2E = actual complete keygen + encaps + decaps per sample, not a kernel microbenchmark.
Wall mean reduction {w['mean']:.6f}%, median {w['median']:.6f}%.
CPU mean reduction {c['mean']:.6f}%, median {c['median']:.6f}%.
Both wall thresholds >=1% and CPU reductions positive. No second approach or retiming.
All 90 public checksums per side equal; full wall/CPU operation samples retained in raw/.

## Correctness
- 100 complete generated KAT records per side, full files byte-identical.
- Frozen submitted physical-parameter KAT manifest matches exactly the first 10 records.
- 450 paired full API exact checks, 60 cross decapsulations, offsets 0/1/3/7/15.
- 180 length failures return -1, retain output/length sentinels, consume no DRNG.
- 90 corrupt-ciphertext cases match independently derived H(K' || ct || 43) implicit rejection.
- Exact pk/sk/ct/ss, lengths, statuses, immutable inputs, >=32 byte guards.
- Full 165-byte actual DRNG state before next random, 37 next bytes, full state after, exact.
- {oracle['kernel_cases']} kernel, {oracle['partial_forward_cases']} partial forward,
  {oracle['pointwise_alias_cases']} pointwise alias cases; {oracle['scalar_checks']} scalar checks.
  Oracle uses uint64 modular arithmetic, Fermat inverse R, independently generated root table.

## Evidence
Ordinary O2 reference builder plus real CMake build/install; installed library equals ordinary
reference bytes. Candidate built with unchanged tools/arm_optimization.py and jobs=1.
Selected source bytes checked against frozen archive and baseline hashes where available.
All source/SDK dependencies snapshotted, compiler/tool identities and actual linked libraries
retained, immutable runner build lineage, objects and full disassemblies retained.
Source_commit in ordinary build report is inventory harness metadata, not frozen lane HEAD.

result.json contains precise counts, paths and limitations. promotion.patch adds only three
overlay files. Source/proof manifests and FINAL-BINDING.json bind selected source, tools,
libraries, raw samples and correctness proof. Parent independently reviews and publishes.
No main repository edits, commit or push.

## Limits
ASAN/UBSAN covers C oracle/glue, assembly uninstrumented; page/guard tests cover its accesses.
Full API libraries are ordinary O2, not sanitizer builds. ABI audit is static plus disassembly.
No NULL/physically short inputs, cross-OS or big-endian claims. 100 generated parity records
must not be described as 100 submitted official vectors. Shared campaign is not an isolated
noise study. Full native reference build stdout/stderr is combined, with reconstructed
make argv explicitly labeled. Seal/verification coordinator self-logs are excluded from
their own hashes to avoid circular binding; all original build/test/timing commands retained.
"""
    (L/"RESULT.md").write_text(text)
    save(L/"checkpoint.json", {"phase": "sealed", "head": HEAD, "parameter": "yuanyang-512",
        "approaches": 1, "formal_campaigns_completed": 1, "status": "PROMOTE", "repository_modified": False})
    sources = [p for tree in ("source-snapshot", "dependency-closure") for p in (L/tree).rglob("*") if p.is_file()]
    proof = [p for p in raw.rglob("*") if p.is_file()]
    for name in ("result.json", "RESULT.md", "promotion.patch", "source-origin.json", "scope-proof.json",
                 "dependency-audit.json", "reference-native-invocation.json", "timing-review.json", "kat-parity.json",
                 "direct-api.json", "install-receipt.json", "runner-freeze.json", "baseline.json", "contract.md",
                 "assignments.json", "checkpoint.json", "selection.json"):
        proof.append(L/name)
    sm, pm = manifest(sources), manifest(proof)
    save(L/"source-manifest.json", {"schema": 1, "files": sm})
    save(L/"proof-manifest.json", {"schema": 1, "files": pm})
    save(L/"FINAL-BINDING.json", {"schema": 1, "status": "PROMOTE", "head": HEAD,
         "parameter": "yuanyang-512", "metadata_alias": "YuanYang-KEM",
         "source_manifest_sha256": sha(L/"source-manifest.json"),
         "proof_manifest_sha256": sha(L/"proof-manifest.json"),
         "result_sha256": sha(L/"result.json"), "patch_sha256": sha(L/"promotion.patch"),
         "frozen_archive_sha256": json.loads((L/"source-origin.json").read_text())["frozen_archive_sha256"],
         "libraries": timing["libraries"], "runner_sha256": sha(L/"timing-runner"),
         "source_entries": len(sm), "proof_entries": len(pm),
         "self_log_exclusions": ["seal.command.json", "seal.stdout", "seal.stderr", "seal.exit.json",
                                 "verify-seal.*", "seal-verification.json"]})
    print("sealed", len(sm), len(pm), str(L/"result.json"))

def verify():
    binding = json.loads((L/"FINAL-BINDING.json").read_text())
    count = 0
    for name, key in (("source-manifest.json", "source_manifest_sha256"), ("proof-manifest.json", "proof_manifest_sha256")):
        assert sha(L/name) == binding[key]
        for value, digest in json.loads((L/name).read_text())["files"].items():
            assert streaming_sha(L/value) == digest, value
            count += 1
    for side, record in binding["libraries"].items():
        assert sha(lib(side)) == record["sha256"]
    assert sha(L/"timing-runner") == binding["runner_sha256"]
    assert sha(L/"promotion.patch") == binding["patch_sha256"]
    assert sha(L/"result.json") == binding["result_sha256"]
    save(L/"seal-verification.json", {"status": "PASS", "verified_manifest_entries": count,
          "binding_sha256": sha(L/"FINAL-BINDING.json"), "libraries_and_runner_equal": True})
    print("verification PASS", count)

def patch():
    lines = []
    for p in sorted(overlay().rglob("*")):
        if not p.is_file(): continue
        rel = "vendor/ngcc-opt-aarch64/kem-40/"+str(p.relative_to(overlay()))
        lines.append(f"diff --git a/{rel} b/{rel}\nnew file mode 100644\n")
        lines += difflib.unified_diff([], p.read_text().splitlines(True), fromfile="/dev/null", tofile="b/"+rel)
    (L/"promotion.patch").write_text("".join(lines))

if __name__ == "__main__":
    {"seal": seal, "verify": verify, "patch": patch}[sys.argv[1]]()
