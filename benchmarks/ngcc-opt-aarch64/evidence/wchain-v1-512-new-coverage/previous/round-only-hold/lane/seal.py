"""Seal the completed HOLD direction without spawning any commands."""
import difflib
import hashlib
import json
from pathlib import Path
import shlex
import shutil
from lane import L, S, PRIOR, HEAD, REL, base, ref, lib, sha, save

files = {}


def snapshot(path):
    path = Path(path).resolve(strict=True)
    key = str(path.relative_to(L)) if path.is_relative_to(L) else str(path)
    dest = L / "proof-source" / (key if path.is_relative_to(L) else "external" + key)
    dest.parent.mkdir(parents=True,exist_ok=True)
    if not dest.exists() or sha(dest) != sha(path):
        if dest.exists():
            dest.unlink()
        shutil.copy2(path,dest)
    files[key] = {"sha256":sha(path),"snapshot":str(dest.relative_to(L))}
    return key


assert json.loads((L/"preparation.json").read_text())["head"] == HEAD
baseline = json.loads((L/"baseline.json").read_text())
assert baseline["head"] == HEAD
for relative,digest in baseline["source_hashes"].items():
    if relative.startswith("vendor/ngcc/hash-34/") or relative in ("tools/arm_optimization.py","tools/build_ngcc.py"):
        for side in ("installed","candidate"):
            assert sha(L/side/"project"/relative) == digest, relative
# Exact source replacement audit: every byte outside the one function is retained.
original = (ref("candidate")/"wchain_c.c").read_text()
start = original.index("static inline void round_v1_inject_u64(")
end = original.index("\n}",start)+2
replacement = """extern void wchain_v1_round_aarch64(uint64_t x[9], const uint64_t inject[9], const uint64_t rc[9]);
static inline void round_v1_inject_u64(uint64_t x[9], const uint64_t inject[9], int round_index) {
    wchain_v1_round_aarch64(x, inject, PI16_ROT[round_index]);
}"""
assert (base()/"glue/wchain_c.c").read_text() == original[:start]+replacement+original[end:]
for side in ("installed","candidate"):
    for path in ref(side).glob("*"):
        if path.suffix in (".c",".h"):
            snapshot(path)
            assert path.read_bytes() == (ref("installed")/path.name).read_bytes()
config = json.loads((base()/"implementation.json").read_text())
assert config["parameters"] == ["WChain-V1-512"]
receipt = json.loads((L/"candidate/build/hash-34.build.json").read_text())
assert receipt["build_exit"] == 0 and receipt["backend"] == "AArch64_Assembly"
assert receipt["parameters"] == ["WChain-V1-512"]
for relative,digest in receipt["inputs_sha256"].items():
    assert sha(L/"candidate/project"/relative) == digest
patch = ""
for path in sorted(base().rglob("*")):
    if path.is_file():
        snapshot(path)
        relative = str(path.relative_to(L/"candidate/project"))
        lines = path.read_text().splitlines(keepends=True)
        patch += f"diff --git a/{relative} b/{relative}\nnew file mode 100644\n"
        patch += "".join(difflib.unified_diff([],lines,fromfile="/dev/null",tofile="b/"+relative))
(L/"promotion.patch").write_text(patch)

dependencies = {}
for side in ("installed","candidate","harness"):
    index = json.loads((L/f"dependency-index-{side}.json").read_text())
    for item in index:
        words = shlex.split((L/(item["receipt"]+".stdout")).read_text().replace("\\\n"," "))
        assert words.pop(0) == "proof:"
        item["dependencies"] = [snapshot(Path(item["cwd"])/p) for p in words]
    dependencies[side] = index
for side in ("installed","candidate"):
    for directory in (L/side/"work/api",L/side/"work/hash-34"):
        for path in directory.iterdir():
            if path.is_file() and path.suffix in (".c",".h",".mk",".map") or path.name in ("Makefile","assembly.mk",".pqf-source-query.mk"):
                snapshot(path)
    for name in ("tools/arm_optimization.py","tools/build_ngcc.py","tools/build_selection.py",
                 "tools/source_snapshot.py","vendor/ngcc/upstream.json","metadata/ngcc/candidates.json"):
        snapshot(L/side/"project"/name)
    for path in (L/side/"project/tools/compat").rglob("*"):
        if path.is_file():
            snapshot(path)
for path in (L/"timing-source").rglob("*"):
    if path.is_file():
        assert sha(path) == sha(PRIOR/path.relative_to(L))
        snapshot(path)
assert sha(L/"timing-runner") == sha(PRIOR/"timing-runner")
snapshot(PRIOR/"source-manifest.json")
for path in L.glob("*"):
    if path.suffix in (".py",".c",".S"):
        snapshot(path)
snapshot(PRIOR/"lane.py")
for path in (S/"breadth-r05/contract.md",S/"breadth-r05/baseline.json",
             S/"breadth-r05/review_hash_samples.py",S/"breadth-r05/review_samples.py",
             S/"breadth-r05/parent_hash_api.py",S/"four-worker-budget/budget.py",
             S/"breadth-r05/parent_wchain_oracle.py",
             S/"four-worker-budget/sitecustomize.py",S/"run_four_native.py"):
    snapshot(path)

libraries = {side:{"path":str(lib(side)),"sha256":sha(lib(side)),
             "backend":"Reference_Implementation" if side == "installed" else "AArch64_Assembly"}
             for side in ("installed","candidate")}
assert sha(lib("installed")) == json.loads((L/"reference-install.json").read_text())["module_sha256"]
oracle = json.loads((L/"arithmetic-oracle.json").read_text())
assert oracle["status"] == "PASS"
full = oracle["formal_full_outputs"]
for side in ("installed","candidate"):
    for batch in range(3):
        data = json.loads((L/f"formal-{side}-{batch}.json").read_text())
        assert data["public_case_fnv1a64"] == [full[side]["public_case_fnv1a64"]]*30
save(L/"formal-full-checksums.json",{"schema":1,"status":"PASS","outputs":full})
kat = {}
for path in sorted((L/"kat-installed").glob("*.txt")):
    assert path.read_bytes() == (L/"kat-candidate"/path.name).read_bytes()
    records = sum(line.startswith("Msg_Len = ") for line in path.read_text().splitlines())
    kat[path.name] = {"records":records,"bytes":path.stat().st_size,"sha256":sha(path),"exact_equal":True}
assert kat["KAT_2_12_WChain-V1-512.txt"]["records"] >= 100
save(L/"kat-parity.json",{"schema":1,"generated_only":True,"official_vectors_checked":False,"files":kat})
parent = json.loads((L/"parent-api.json").read_text())
assert parent["status"] == "PASS"
for side in ("installed","candidate"):
    complete_oracle = json.loads((L/f"parent-complete-oracle-{side}.json").read_text())
    assert complete_oracle["status"] == "PASS" and complete_oracle["checks"] == 150
    assert complete_oracle["library_sha256"] == sha(lib(side))
    assert json.loads((L/f"sanitizer-run-{side}.exit.json").read_text())["exit"] == 0
assert (L/"sanitizer-run-installed.stdout").read_bytes() == (L/"sanitizer-run-candidate.stdout").read_bytes()
timing = json.loads((L/"timing-review.json").read_text())
assert timing["parent_timing_gate"] == "HOLD"
tools = {}
for filename in ("/usr/bin/clang","/Library/Developer/CommandLineTools/usr/bin/clang",
                 "/opt/homebrew/bin/python3.12",
                 "/opt/homebrew/opt/openssl@3/lib/libcrypto.3.dylib",
                 "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin/cmake"):
    path = Path(filename).resolve(strict=True)
    tools[filename] = {"resolved":str(path),"sha256":sha(path)}
builds = {}
for side in ("installed","candidate"):
    log = L/side/"build/hash-34.build.log"
    commands = [shlex.split(line) for line in log.read_text().splitlines() if line.startswith("clang ")]
    assert commands and all("-O2" in cmd for cmd in commands if "-c" in cmd)
    assert any("-DWCHAIN_NO_MAIN" in cmd and "-DWCHAIN_DISABLE_SIMD" in cmd for cmd in commands)
    builds[side] = {"compiler_and_linker_argv":commands,"log":str(log.relative_to(L)),"build_exit":0}
save(L/"source-manifest.json",{"schema":1,"id":"hash-34","parameter":"WChain-V1-512",
     "baseline_head":HEAD,"archive_sha256":sha(L/"head.tar"),"only_changed_body":"round_v1_inject_u64",
     "reference_source_bytes_equal":True,"builds":builds,"libraries":libraries,"tools":tools,
     "dependencies":dependencies,"files":files,
     "runner":{"sha256":sha(L/"timing-runner"),"reused_from":str(PRIOR/"timing-runner"),
               "source_manifest":str(PRIOR/"source-manifest.json"),
               "source_manifest_sha256":sha(PRIOR/"source-manifest.json")},
     "provenance_note":"Archive and exact dependency hashes bind frozen HEAD. Ordinary builder source_commit reports enclosing checkout metadata, not archive HEAD; it is retained unchanged.",
     "system_library_note":"libSystem identity retained in otool outputs; macOS shared-cache library."})
limitations = ["Generated KAT parity only; no official-vector claim.",
    "Pre-existing unchanged DRNG shift-by-32 UBSan failure retained in attempt-history. Final DRNG scope is ASan-only; hash, shim and harness use ASan+UBSan. Assembly is not sanitizer-instrumented.",
    "Single-thread timing without hard CPU affinity; exactly one 30x3 paired alternating-order formal collection, 256 full calls per sample.",
    "No NULL, negative, huge, short-allocation or unsupported API probes.",
    "HOLD ends this direction; parent alone applies, commits and pushes. Main repository not modified."]
result = {"schema":1,"id":"hash-34","parameter":"WChain-V1-512","baseline_head":HEAD,
    "decision":"HOLD","approaches":[{"number":1,"name":"scalar injected S-box/mixing round","formal_runs":1,"decision":"HOLD"}],
    "correctness":{"status":"PASS","generated_complete_kat_records":kat["KAT_2_12_WChain-V1-512.txt"]["records"],
        "kat_exact_parity":True,"parent_api_paired_checks":parent["paired_exact_checks"],
        "independent_bitwise_round_cases":600,"alias_parity_cases":240,
        "independent_complete_hash_checks_per_side":150,
        "scoped_sanitizer_cases_per_side":41490,"official_vectors_checked":False},
    "performance":timing,"libraries":libraries,"limitations":limitations,
    "artifacts":{"result":"result.json","report":"RESULT.md","patch":"promotion.patch","source_manifest":"source-manifest.json",
        "proof_manifest":"proof-manifest.json","commands":"commands.json","full_checksums":"formal-full-checksums.json","kat":"kat-parity.json"}}
save(L/"result.json",result)
wall = timing["statistics"]["wall"]
cpu = timing["statistics"]["cpu"]
report = f"""# WChain-V1-512: HOLD

One true scalar AArch64 assembly approach replaces only the injected V1 round.
All remaining C code, 18-round compression schedule, API, padding and DRNG bytes are preserved.
The ordinary shim accepts 512 only; all other requested digest lengths return -1.
The candidate was built by unchanged tools/arm_optimization.py; reference O2 module was installed by real cmake --install.

Complete 56-byte hash calls: 30 samples x 3 paired alternating-order batches per side,
256 calls per sample, raw native wall/CPU elapsed arrays and full output checksums retained.
Wall mean: {wall['installed']['hash']['mean_us']:.9f} -> {wall['candidate']['hash']['mean_us']:.9f} us.
Wall reduction mean/median: {wall['e2e_reduction_percent']['mean']:.6f}% / {wall['e2e_reduction_percent']['median']:.6f}%.
CPU reduction mean/median: {cpu['e2e_reduction_percent']['mean']:.6f}% / {cpu['e2e_reduction_percent']['median']:.6f}%.
Required wall >=1% both and positive CPU both: HOLD. No formal retiming or second approach.

Correctness: {kat['KAT_2_12_WChain-V1-512.txt']['records']} complete generated KAT records, exact file parity;
1,600 parent guarded API checks; 600 independent bitwise round oracle cases;
240 defined alias/compress-byte-offset parity checks; 41,490 scoped sanitized API cases per side.
Parent independent integer oracle: 150 complete digest checks per side, including bit padding,
1152-bit block boundaries, sigma and finalization.
Full sanitizer output bytes and post-operation DRNG bytes match.

ABI: leaf function, 32-byte aligned stack, x19-x21 saved/restored, x18 untouched;
all source operands loaded before output stores. Scalar ROR/ORN/EOR arithmetic is visible in disassembly.
Selected source and full compiler dependency closure, exact flags, module ABI metadata,
external tool identities, libraries and harness hashes are bound in source-manifest.json.
promotion.patch is a review artifact only; it is not recommended for publication.

""" + "\n".join("- "+v for v in limitations)+"\n"
(L/"RESULT.md").write_text(report)
commands = {}
for path in sorted(L.rglob("*.command.json")):
    if path.is_relative_to(L/"proof-source") or "/project/" in str(path):
        continue
    if path.name in ("seal.command.json","verify.command.json"):
        continue
    prefix = str(path)[:-len(".command.json")]
    entry = json.loads(path.read_text())
    entry["exit"] = json.loads(Path(prefix+".exit.json").read_text())
    entry["stdout"] = str(Path(prefix+".stdout").relative_to(L))
    entry["stderr"] = str(Path(prefix+".stderr").relative_to(L))
    entry["stdout_sha256"] = sha(Path(prefix+".stdout"))
    entry["stderr_sha256"] = sha(Path(prefix+".stderr"))
    commands[str(path.relative_to(L))] = entry
save(L/"commands.json",{"schema":1,"commands":commands})
proof_files = {}
for path in L.rglob("*"):
    if not path.is_file() or path.is_relative_to(L/"proof-source"):
        continue
    relative = str(path.relative_to(L))
    if "/project/" in relative or "/work/" in relative or "/cmake/" in relative or "/prefix/" in relative:
        continue
    if path.suffix not in (".json",".md",".py",".c",".S",".patch",".stdout",".stderr",".txt",".log"):
        continue
    if path.name in ("proof-manifest.json","seal-verification.json"):
        continue
    if path.name.startswith(("seal.","verify.")):
        continue
    proof_files[relative] = sha(path)
binaries = {side:libraries[side] for side in libraries}
for name in ("timing-runner","ngcc_kat","sanitizer-installed","sanitizer-candidate","head.tar"):
    binaries[name] = {"path":str(L/name),"sha256":sha(L/name)}
save(L/"proof-manifest.json",{"schema":1,"files":proof_files,"cache_only_binary_identities":binaries})
print(json.dumps({"schema":1,"decision":"HOLD","proof_files":len(proof_files),"source_files":len(files)}))
