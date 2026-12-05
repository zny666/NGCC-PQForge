import difflib
import hashlib
import json
from pathlib import Path
import re
import shlex
import shutil
import statistics
import sys
import tarfile

L = Path(__file__).resolve().parent
HEAD = "4f156b94f28e084ef9743221d6cebae42c5f70f2"
PARAM = "sm4th_em_d2_128f_loose"
def sha(p):
    h = hashlib.sha256()
    with Path(p).open("rb") as f:
        for b in iter(lambda: f.read(1024 * 1024), b""): h.update(b)
    return h.hexdigest()
def load(p): return json.loads(Path(p).read_text())
def write(p, d): Path(p).write_text(json.dumps(d, indent=2, sort_keys=True) + "\n")
def lib(side):
    return L / (f"installed/prefix/lib/pqforge/modules/sign-05/lib/lib{PARAM}.so"
        if side == "installed" else f"candidate/build/modules/sign-05/lib/lib{PARAM}.so")
def verify():
    binding = load(L / "FINAL-BINDING.json")
    for name, digest in binding["files"].items(): assert sha(L / name) == digest, name
    for name, digest in load(L / "proof-manifest.json")["files"].items():
        assert sha(L / name) == digest, name
    for name, entry in load(L / "source-manifest.json")["files"].items():
        assert sha(L / entry["snapshot"]) == entry["sha256"], name
    for side in ("installed", "candidate"):
        assert sha(lib(side)) == binding["libraries"][side]
    print("PASS final binding, proof manifest, source/dependency snapshots and selected library hashes")

base = L / "candidate/project/vendor/ngcc-opt-aarch64/sign-05"
if "--verify" in sys.argv:
    verify(); sys.exit(0)
if "--patch" in sys.argv:
    patch = ""
    for p in sorted(base.rglob("*")):
        if not p.is_file(): continue
        name = str(p.relative_to(L / "candidate/project"))
        patch += f"diff --git a/{name} b/{name}\nnew file mode 100644\n"
        for line in difflib.unified_diff([], p.read_bytes().decode("utf-8").splitlines(keepends=True),
            fromfile="/dev/null", tofile="b/" + name):
            patch += line if line.endswith("\n") else line + "\n\\ No newline at end of file\n"
    (L / "promotion.patch").write_text(patch)
    print("PASS overlay-only patch generated"); sys.exit(0)

assert load(L / "baseline.json")["head"] == HEAD
assert (L / "head.stdout").read_text().strip() == HEAD
assert sha(L / "timing-runner") == load(L / "runner-freeze.json")["runner"]
assert sha(lib("installed")) == load(L / "install-receipt.json")["sha256"]
receipt = load(L / "candidate/build/sign-05.build.json")
assert receipt["build_exit"] == 0 and receipt["parameters"] == [PARAM]
assert sha(lib("candidate")) == receipt["modules"][0]["sha256"]
assert sha(L / "candidate/project/tools/arm_optimization.py") == sha(L / "installed/project/tools/arm_optimization.py")
assert load(L / "patch-replay.json")["exact_bytes"]
assert load(L / "patch-replay.json")["patch_sha256"] == sha(L / "promotion.patch")

files = {}
def snapshot(path):
    path = Path(path).resolve(strict=True)
    key = str(path.relative_to(L)) if path.is_relative_to(L) else str(path)
    target = L / "proof-source" / (key if path.is_relative_to(L) else "external/" + key.lstrip("/"))
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists(): shutil.copy2(path, target)
    assert sha(target) == sha(path), key
    files[key] = {"sha256": sha(path), "snapshot": str(target.relative_to(L))}
    return key

preserved = {}
with tarfile.open(L / "head.tar") as archive:
    for member in archive:
        if not member.isfile() or not member.name.startswith(("vendor/ngcc/sign-05/", "vendor/ngcc/api/")): continue
        digest = hashlib.sha256(archive.extractfile(member).read()).hexdigest()
        for side in ("installed", "candidate"):
            assert sha(L / side / "project" / member.name) == digest, member.name
        preserved[member.name] = digest
write(L / "reference-preservation.json", {"baseline_head": HEAD, "files": preserved,
    "archive_sha256": sha(L / "head.tar"), "all_sign05_parameters_and_original_api_preserved": True})
ref = L / "candidate/project/vendor/ngcc/sign-05/Implementations/Reference_Implementation" / PARAM
glue = base / "glue" / PARAM
for p in glue.glob("*.h"): assert p.read_bytes() == (ref / p.name).read_bytes(), p.name
assert (glue / "fields.c").read_text() == (ref / "fields.c").read_text().replace(
    "bf8_t bf8_inv_sm4(bf8_t in)", "bf8_t pqf_reference_bf8_inv_sm4(bf8_t in)")
for name, digest in receipt["inputs_sha256"].items():
    assert sha(L / "candidate/project" / name) == digest
    assert sha(Path(receipt["source_snapshot"]) / name) == digest
    snapshot(L / "candidate/project" / name)
dependencies = []
for item in load(L / "dependency-index.json"):
    tokens = shlex.split((L / (item["name"] + ".stdout")).read_text().replace("\\\n", " "))
    deps = []; started = False
    for token in tokens:
        if token == "proof:": started = True; continue
        if started: deps.append(snapshot(Path(item["cwd"]) / token))
    assert deps, item["name"]
    dependencies.append({**item, "dependencies": deps})
for p in (L / "installed/cmake/CMakeFiles").rglob("*.o.d"):
    tokens = shlex.split(p.read_text().replace("\\\n", " "))
    assert tokens.pop(0).endswith(":")
    dependencies.append({"name": str(p.relative_to(L)), "dependencies": [snapshot(p) for p in tokens]})
for side in ("installed", "candidate"):
    root = L / side / "project"
    for folder in ("tools", "cmake", "src/core", "include", "vendor/ngcc/api"):
        for p in (root / folder).rglob("*"):
            if p.is_file(): snapshot(p)
    for name in ("CMakeLists.txt", "vendor/ngcc/upstream.json", "metadata/ngcc/candidates.json", "vendor/ngcc/sign-05/Makefile"):
        snapshot(root / name)
    source = root / "vendor/ngcc/sign-05/Implementations/Reference_Implementation" / PARAM
    for p in source.rglob("*"):
        if p.is_file() and p.suffix in (".c", ".h", ".S"): snapshot(p)
for root in (L / "candidate/work", L / "installed/cmake/ngcc-work"):
    for p in root.rglob("*"):
        if p.is_file() and (p.name == "Makefile" or p.suffix in (".mk", ".c", ".h", ".map")): snapshot(p)
for p in L.glob("*.py"): snapshot(p)
for name in ("api-parity.c", "oracle.c", "selection.json", "contract.md", "r06-contract.md", "baseline.json", "assignment.json"):
    snapshot(L / name)
snapshot("/Users/bytedance/Library/Caches/pqforge-supervision/four-worker-budget/budget.py")
snapshot("/Users/bytedance/Library/Caches/pqforge-supervision/four-worker-budget/sitecustomize.py")
sdk = Path((L / "sdk.stdout").read_text().strip())
for p in (sdk / "SDKSettings.json", sdk / "usr/lib/libSystem.tbd"):
    if p.exists(): snapshot(p)
tools = {}
for name in ("/usr/bin/clang", "/usr/bin/make", "/usr/bin/nm", "/usr/bin/otool",
    "/Library/Developer/CommandLineTools/usr/bin/clang", "/Library/Developer/CommandLineTools/usr/bin/ld",
    "/opt/homebrew/bin/python3.12",
    "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin/cmake"):
    p = Path(name).resolve(strict=True)
    tools[name] = {"resolved": str(p), "sha256": sha(p)}
asm = re.sub(r"//.*", "", (base / "asm/inverse_sm4.S").read_text())
assert not re.search(r"\b(?:[xw](?:18|19|2[0-9])|[vdq][0-9]+|sp|bl|blr|ldr|str|aes\w*|pmull\w*|sha\w*)\b", asm)
write(L / "source-manifest.json", {"schema": 1, "baseline_head": HEAD,
    "vendor_upstream_pin": receipt["source_commit"], "files": files, "dependencies": dependencies,
    "tools": tools, "sdk_path": str(sdk), "sdk_version": (L / "sdk-version.stdout").read_text().strip(),
    "libraries": {side: {"path": str(lib(side)), "sha256": sha(lib(side))} for side in ("installed", "candidate")},
    "runner": {"path": "timing-runner", "sha256": sha(L / "timing-runner"),
        "source": "installed/project/tools/ngcc_runner.c", "dependencies": "runner-dependencies.stdout",
        "rpaths": "runner-rpaths.stdout",
        "libpqforge_sha256": sha(L / "installed/cmake/lib/libpqforge.0.2.0.dylib")},
    "build_receipts": ["installed/cmake/ngcc-reports/build.json", "candidate/build/sign-05.build.json", "install-receipt.json"],
    "abi": {"leaf_caller_saved_only": True, "x18_unused": True, "no_memory_access": True,
        "stack_untouched": True, "no_crypto_extension_in_kernel": True, "dynamic_register_probe": False},
    "external_libraries": "Selected modules load only macOS libSystem; runner also loads frozen build libpqforge. otool/sw_vers/SDK retained; shared-cache bytes not copied.",
    "glue_exact_except_inverse_symbol_rename": True, "builder_unchanged": True})

kat = L / f"kat-installed/KAT_SIG_{PARAM}.txt"
assert kat.read_bytes() == (L / f"kat-candidate/KAT_SIG_{PARAM}.txt").read_bytes()
assert kat.read_text().count("Count = ") == 100
assert (L / "api-installed.bin").read_bytes() == (L / "api-candidate.bin").read_bytes()
api_output = (L / "api-parity.stdout").read_text()
assert "PASS 16" in api_output and "255 failure cases, 12 rejected keygen draws" in api_output
for name in ("oracle", "oracle-sanitized"):
    assert "PASS 256" in (L / (name + ".stdout")).read_text()
write(L / "kat-parity.json", {"status": "PASS", "generated_records_per_side": 100,
    "bytes": kat.stat().st_size, "sha256": sha(kat), "official_vectors_checked": False, "official_status": "NOKAT"})
ops = ("keygen", "sign", "verify"); data = {}; raw = []; checks = []
for side in ("installed", "candidate"):
    data[side] = {kind: [] for kind in ("wall", "cpu")}
    data[side]["operations"] = {k: [] for k in ops}
    for batch in range(3):
        name = f"formal-{side}-{batch}.json"; d = load(L / name)
        assert d["validation"] == "pass" and d["complete"] and d["samples"] == 30
        assert d["message_bytes"] == 56 and d["worker_threads"] == 1
        assert d["seed_schedule"] == "original-48-byte-sample-index-v1"
        assert d["actual_backend"] == ("Reference_Implementation" if side == "installed" else "AArch64_Assembly")
        raw.append(name); checks.append(d["public_case_fnv1a64"])
        for kind, key in (("wall", "measurements"), ("cpu", "cpu_measurements")):
            assert len(d[key]) == 30
            for row in d[key]:
                assert set(row) == set(ops) and all(row[k] > 0 for k in ops)
                data[side][kind].append(sum(row[k] for k in ops))
                if kind == "wall":
                    for k in ops: data[side]["operations"][k].append(row[k])
assert all(c == checks[0] for c in checks)
stats = {}; gains = {}
for kind in ("wall", "cpu"):
    stats[kind] = {side: {"mean_ns": statistics.mean(data[side][kind]),
        "median_ns": statistics.median(data[side][kind]), "samples": 90} for side in data}
    gains[kind] = {key: 100 * (1 - stats[kind]["candidate"][key + "_ns"] /
        stats[kind]["installed"][key + "_ns"]) for key in ("mean", "median")}
decision = "PROMOTE" if min(gains["wall"].values()) >= 1 and min(gains["cpu"].values()) > 0 else "HOLD"
write(L / "timing-review.json", {"stats": stats, "reduction_percent": gains, "decision": decision,
    "raw": raw, "formula": "E2E each sample = actual keygen + sign + verify ns, pooled 90 per side, no filtering or rerun",
    "operations": {side: {k: {"mean_ns": statistics.mean(v), "median_ns": statistics.median(v)}
        for k, v in data[side]["operations"].items()} for side in data}})
commands = {}
for p in L.glob("*.command.json"):
    name = p.name.removesuffix(".command.json")
    if name.startswith(("seal", "verify")): continue
    e = L / (name + ".exit.json")
    commands[name] = {"command": load(p), "exit": load(e) if e.exists() else None,
        "stdout": name + ".stdout", "stderr": name + ".stderr"}
write(L / "commands.json", {"commands": commands,
    "native_build": {"reference": "installed/cmake/ngcc-reports/sign-05.build.log",
        "candidate": "candidate/build/sign-05.build.log"},
    "initial_dependency_failures": "count assertion and self-glob recovery failure retained; all clang dependency commands completed successfully, index recovered without rerun",
    "patch_check_collision": "patch-check dispatcher failed before native git launch due to reused output name; its command JSON was overwritten by intended git argv, stdout/stderr/exit belong to failed Python dispatcher. Initial patch normalized auxfunc.h CRLF; final patch-validation-check-r3 and patch-replay-r3 retain successful exact native replay.",
    "builder_metadata": "metadata-replay.json"})
limitations = [
    "Generated KAT parity, not official submitted vector comparison (NOKAT).",
    "ASan/UBSan covers only the independent C oracle harness; .S and complete API libraries are uninstrumented. Kernel has no memory access.",
    "DRNG rejection consumption/state/next64 tested; no artificial random-provider failure injection.",
    "Leaf ABI statically audited from source and archived disassembly; no dynamic callee-register sentinel probe.",
    "macOS libSystem shared-cache bytes not copied; SDK/OS/load identities retained.",
    "Initial unchanged builder metadata check_output raw stdout was consumed; parsed host receipt and raw metadata-only re-expansion retained.",
    "Dependency bookkeeping failures retained; successful native dependency commands reused without build or timing rerun."
    ,"Patch-check dispatcher collision and initial auxfunc.h CRLF-normalizing patch replay failure retained; final byte-preserving patch replay is exact."
]
result = {"schema": 1, "sealed": True, "decision": decision, "id": "sign-05", "parameter": PARAM,
    "baseline_head": HEAD, "approaches": 1, "formal_sequences": 1, "samples_per_side": 90, "batches": 3,
    "timing": stats, "reduction_percent": gains, "raw": raw,
    "correctness": {"status": "PASS", "generated_kat_per_side": 100, "full_kat_exact": True,
        "official_vectors_checked": False, "direct_api_cases": 16, "failure_cases": 255,
        "keygen_rejected_draws": 12, "sign_randomness_bits": 384, "exact_pk_sk_sig_lengths_bytes": True,
        "cross_verification": True, "post_operation_drng_state_and_next64_exact": True,
        "offsets": "1..16", "guards_and_input_immutability": True, "independent_arithmetic_cases": 256,
        "sanitized_oracle_cases": 256, "api_binary_sha256": sha(L / "api-installed.bin")},
    "patch": "promotion.patch", "source_manifest": "source-manifest.json", "proof_manifest": "proof-manifest.json",
    "limitations": limitations, "parent_review_required": True, "main_repository_modified_by_lane": False,
    "commit_or_push": False}
result["main_tree_observation"] = load(L / "main-tree-receipt.json")
result["main_tree_observation"]["interpretation"] = "Shared main HEAD advanced externally while lane used frozen archived projects; status clean. Lane performed only readonly git queries."
write(L / "result.json", result)
(L / "RESULT.md").write_text(
    f"# sign-05 / {PARAM}: {decision}\n\nFrozen HEAD `{HEAD}`. One narrow scalar AArch64 GF8 inverse approach; ordinary reference O2 build and real install, candidate unchanged arm_optimization builder. Only assigned parameter selected. One formal 30x3 paired sequence per side, 56-byte messages and original 48-byte seeds.\n\n"
    f"E2E wall mean reduction {gains['wall']['mean']:.6f}%, median {gains['wall']['median']:.6f}%; CPU mean {gains['cpu']['mean']:.6f}%, median {gains['cpu']['median']:.6f}%. All 90 samples per side retained, no filtering or retest.\n\n"
    "Actual installed reference profile identified bf8_inv_sm4 as dominant, not speculative VOLE bulk arithmetic. Kernel preserves polynomial0x1f5 and the original exponent254 chain; fixed linear square and unrolled multiply, no tables/memory/crypto extension/callee-saved registers. All other fields.c bytes are exact except the unused reference inverse symbol rename. DNDEBUG, SM4_SBOX_TABLE, params/domains/witness/DRNG and API rejection code are unchanged.\n\n"
    "Correctness: 100 full generated KAT records per side (1113084 bytes, exact); pk32/sk32/sig4932 exact bytes and lengths; 16 direct cases across message lengths0..1024, offsets1..16, guards/input immutability/cross verification; 255 failures, 12 actual rejected keygen draws; exact post-operation DRNG and next64 with keygen draw replay/sign384. Independent exhaustive inverse search over all256 bytes via carryless product and polynomial long division, repeated under ASan/UBSan.\n\n"
    "Artifacts: promotion.patch and exact patch replay; source-manifest.json dependency/SDK/tool/builder identities; install and source receipts; all formal wall/CPU samples and public checksums; raw stdout/stderr/argv/exits. FINAL-BINDING.json binds final result and all proof files. Parent independently audits and publishes; lane does not modify main or commit/push.\n\n"
    "## Limitations\n\n" + "\n".join("- " + s for s in limitations) + "\n")
proof = {}
roots = [L / "proof-source", L / "candidate/build", L / "candidate/work",
    L / "installed/cmake", L / "installed/prefix", L / "kat-installed", L / "kat-candidate", L / "patch-replay", L / "patch-replay-r3"]
paths = list(L.glob("*"))
for root in roots: paths.extend(root.rglob("*"))
for p in sorted(set(paths)):
    if not p.is_file(): continue
    relative = str(p.relative_to(L))
    if relative in ("FINAL-BINDING.json", "proof-manifest.json") or relative.startswith(("seal.", "verify.")): continue
    proof[relative] = sha(p)
write(L / "proof-manifest.json", {"schema": 1, "files": proof,
    "excludes": "self/binding and seal/verify completion artifacts; archived projects bound by head.tar/reference preservation and dependency snapshots"})
write(L / "FINAL-BINDING.json", {"schema": 1, "sealed": True, "baseline_head": HEAD, "decision": decision,
    "files": {name: sha(L / name) for name in ("result.json", "RESULT.md", "promotion.patch", "source-manifest.json",
        "proof-manifest.json", "timing-review.json", "reference-preservation.json", "commands.json", "kat-parity.json",
        "main-tree-receipt.json")},
    "libraries": {side: sha(lib(side)) for side in ("installed", "candidate")}})
verify()
print(json.dumps({"decision": decision, "reduction_percent": gains, "proof_files": len(proof), "source_files": len(files)}))
