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

L=Path(__file__).resolve().parent
HEAD="fb1d694e4e8101b6a2ab44c3dc97a789a1b67f73"
def sha(p):
    h=hashlib.sha256()
    with Path(p).open("rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""): h.update(block)
    return h.hexdigest()
def load(p): return json.loads(Path(p).read_text())
def write(p,d): Path(p).write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
def lib(side):
    return L/("installed/prefix/lib/pqforge/modules/sign-31/lib/libTSUOV_128.so" if side=="installed" else "candidate/build/modules/sign-31/lib/libTSUOV_128.so")
def verify():
    binding=load(L/"FINAL-BINDING.json")
    for name,digest in binding["files"].items(): assert sha(L/name)==digest,name
    manifest=load(L/"proof-manifest.json")
    for name,digest in manifest["files"].items(): assert sha(L/name)==digest,name
    source=load(L/"source-manifest.json")
    for name,entry in source["files"].items():
        assert sha(L/entry["snapshot"])==entry["sha256"],name
    assert sha(lib("installed"))==binding["libraries"]["installed"]
    assert sha(lib("candidate"))==binding["libraries"]["candidate"]
    print("PASS sealed binding, proof files, dependency snapshots and selected library hashes",flush=True)
if "--verify" in sys.argv:
    verify(); sys.exit(0)

assert load(L/"assignments.json")["baseline_head"]==HEAD
assert (L/"head.log").read_text().strip()==HEAD
assert sha(L/"timing-runner")==load(L/"runner-freeze.json")["runner"]
assert sha(lib("installed"))==load(L/"install-receipt.json")["sha256"]
receipt=load(L/"candidate/build/sign-31.build.json")
assert receipt["build_exit"]==0 and receipt["parameters"]==["TSUOV_128"]
assert sha(lib("candidate"))==receipt["modules"][0]["sha256"]
files={}
def snapshot(path):
    path=Path(path).resolve(strict=True)
    key=str(path.relative_to(L)) if path.is_relative_to(L) else str(path)
    target=L/"proof-source"/(key if path.is_relative_to(L) else "external/"+key.lstrip("/"))
    target.parent.mkdir(parents=True,exist_ok=True)
    if not target.exists() or sha(target)!=sha(path): shutil.copy2(path,target)
    assert sha(target)==sha(path)
    files[key]={"sha256":sha(path),"snapshot":str(target.relative_to(L))}
    return key
preserved={}
with tarfile.open(L/"head.tar") as archive:
    for member in archive:
        if not member.isfile() or not member.name.startswith("vendor/ngcc/sign-31/"): continue
        original=archive.extractfile(member).read()
        digest=hashlib.sha256(original).hexdigest()
        for side in ("installed","candidate"):
            path=L/side/"project"/member.name
            assert sha(path)==digest,member.name
        preserved[member.name]=digest
write(L/"reference-preservation.json",{"baseline_head":HEAD,"files":preserved,"archive_sha256":sha(L/"head.tar")})

base=L/"candidate/project/vendor/ngcc-opt-aarch64/sign-31"
assert not (L/"installed/project/vendor/ngcc-opt-aarch64/sign-31").exists()
for name,digest in receipt["inputs_sha256"].items():
    assert sha(L/"candidate/project"/name)==digest
    assert sha(Path(receipt["source_snapshot"])/name)==digest
ref=next((L/"candidate/project/vendor/ngcc/sign-31").rglob("TSUOV_128/tsuov_core.c")).parent
for p in (base/"glue/TSUOV_128").glob("*.h"):
    assert p.read_bytes()==(ref/p.name).read_bytes()
patch=""
for path in sorted(base.rglob("*")):
    if not path.is_file(): continue
    snapshot(path)
    name=str(path.relative_to(L/"candidate/project"))
    text=path.read_bytes().decode("utf-8")
    patch+=f"diff --git a/{name} b/{name}\nnew file mode 100644\n"
    for line in difflib.unified_diff([],text.splitlines(keepends=True),fromfile="/dev/null",tofile="b/"+name):
        patch+=line if line.endswith("\n") else line+"\n\\ No newline at end of file\n"
(L/"promotion.patch").write_text(patch)

dependencies=[]
for item in load(L/"dependency-index.json"):
    tokens=shlex.split((L/(item["name"]+".log")).read_text().replace("\\\n"," "))
    deps=[]; started=False
    for token in tokens:
        if token=="proof:": started=True; continue
        if started: deps.append(snapshot(Path(item["cwd"])/token))
    assert deps
    dependencies.append({**item,"dependencies":deps})
for p in (L/"installed/cmake/CMakeFiles").rglob("*.o.d"):
    tokens=shlex.split(p.read_text().replace("\\\n"," "))
    assert tokens.pop(0).endswith(":")
    dependencies.append({"name":str(p.relative_to(L)),"dependencies":[snapshot(p) for p in tokens]})
for side in ("installed","candidate"):
    root=L/side/"project"
    for folder in ("tools","cmake","src/core","include"):
        for p in (root/folder).rglob("*"):
            if p.is_file(): snapshot(p)
    for name in ("CMakeLists.txt","vendor/ngcc/upstream.json","metadata/ngcc/candidates.json","vendor/ngcc/sign-31/Makefile"):
        snapshot(root/name)
    for p in (root/"vendor/ngcc/api").rglob("*"):
        if p.is_file(): snapshot(p)
    for p in ref.iterdir():
        if p.is_file() and p.suffix in (".h",".c"): snapshot(p)
for p in (L/"candidate/work").rglob("*"):
    if p.is_file() and p.suffix in (".mk",".h",".c",".map"): snapshot(p)
snapshot(L/"candidate/work/sign-31/Makefile")
for p in (L/"installed/cmake/ngcc-work/sign-31").glob("*.mk"): snapshot(p)
snapshot(L/"installed/cmake/ngcc-work/sign-31/Makefile")
for p in (L/"timing-source").rglob("*"):
    if p.is_file(): snapshot(p)
for p in L.glob("*.py"): snapshot(p)
for name in ("api-parity.c","oracle.c","selection.json","contract.md","baseline.json","assignments.json"):
    snapshot(L/name)
snapshot("/Users/bytedance/Library/Caches/pqforge-supervision/four-worker-budget/budget.py")
sdk=Path((L/"sdk.log").read_text().strip())
for p in (sdk/"SDKSettings.json",sdk/"usr/lib/libSystem.tbd"):
    if p.exists(): snapshot(p)
tools={}
for name in ("/usr/bin/clang","/usr/bin/make","/usr/bin/otool","/usr/bin/nm",
    "/Library/Developer/CommandLineTools/usr/bin/clang",
    "/Library/Developer/CommandLineTools/usr/bin/ld",
    "/opt/homebrew/bin/python3.12",
    "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin/cmake"):
    path=Path(name).resolve(strict=True)
    tools[name]={"resolved":str(path),"sha256":sha(path)}
asm=(base/"asm/dot4.S").read_text()
code=re.sub(r"//.*","",asm)
assert not re.search(r"\b(?:[xw](?:18|19|2[0-9])|[vd](?:8|9|1[0-5])|sp|bl|blr)\b",code)
write(L/"source-manifest.json",{"schema":1,"baseline_head":HEAD,"vendor_upstream_pin":receipt["source_commit"],
    "archive_sha256":sha(L/"head.tar"),"files":files,"dependencies":dependencies,"tools":tools,
    "libraries":{side:{"path":str(lib(side)),"sha256":sha(lib(side))} for side in ("installed","candidate")},
    "build_receipts":["installed/cmake/ngcc-reports/build.json","candidate/build/sign-31.build.json","install-receipt.json"],
    "preservation":"reference-preservation.json","headers_exact":True,
    "abi":{"static_leaf_audit":True,"uses_only_caller_saved_registers":True,"x18_unused":True,"stack_untouched":True,
           "dynamic_register_sentinel_probe":False},
    "external_libraries":"Only libSystem and frozen libpqforge are loaded; macOS shared-cache identity recorded by otool and sw_vers. No OpenSSL/GMP runtime dependency.",
    "sdk_path":str(sdk),"sdk_version":(L/"sdk-version.log").read_text().strip()})

assert (L/"api-installed.bin").read_bytes()==(L/"api-candidate.bin").read_bytes()
assert (L/"kat-installed/KAT_SIG_TSUOV_128.txt").read_bytes()==(L/"kat-candidate/KAT_SIG_TSUOV_128.txt").read_bytes()
assert "PASS 16" in (L/"api-parity.log").read_text()
assert "PASS 131460" in (L/"oracle.log").read_text()
assert "PASS 131460" in (L/"oracle-sanitized.log").read_text()
kat=L/"kat-installed/KAT_SIG_TSUOV_128.txt"
assert kat.read_text().count("Count = ")==100
write(L/"kat-parity.json",{"status":"PASS","generated_records_per_side":100,"bytes":kat.stat().st_size,
    "sha256":sha(kat),"official_vectors_checked":False,"official_status":"NOKAT","generation_exits":[2,2]})

ops=("keygen","sign","verify"); data={}; raw=[]; checks=[]
for side in ("installed","candidate"):
    data[side]={"wall":[],"cpu":[],"operations":{k:[] for k in ops},"cpu_operations":{k:[] for k in ops}}
    for batch in range(3):
        name=f"formal-{side}-{batch}.json"; d=load(L/name)
        assert d["validation"]=="pass" and d["complete"] and d["samples"]==30
        assert d["message_bytes"]==56 and d["worker_threads"]==1
        assert d["seed_schedule"]=="original-48-byte-sample-index-v1"
        assert d["actual_backend"]==("Reference_Implementation" if side=="installed" else "AArch64_Assembly")
        raw.append(name); checks.append(d["public_case_fnv1a64"])
        for kind,key in (("wall","measurements"),("cpu","cpu_measurements")):
            assert len(d[key])==30
            for row in d[key]:
                assert set(row)==set(ops) and all(row[k]>0 for k in ops)
                data[side][kind].append(sum(row[k] for k in ops))
                for k in ops: data[side]["operations" if kind=="wall" else "cpu_operations"][k].append(row[k])
assert all(c==checks[0] for c in checks)
stats={}; gains={}
for kind in ("wall","cpu"):
    stats[kind]={side:{"mean_ns":statistics.mean(data[side][kind]),"median_ns":statistics.median(data[side][kind]),
                       "samples":len(data[side][kind])} for side in data}
    gains[kind]={key:100*(1-stats[kind]["candidate"][key+"_ns"]/stats[kind]["installed"][key+"_ns"]) for key in ("mean","median")}
decision="PROMOTE" if gains["wall"]["mean"]>=1 and gains["wall"]["median"]>=1 and min(gains["cpu"].values())>0 else "HOLD"
write(L/"timing-review.json",{"stats":stats,"reduction_percent":gains,"decision":decision,
    "raw":raw,"formula":"E2E per sample = actual keygen + sign + verify ns; pooled 90 per side, no filtering",
    "operation_stats":{side:{k:{"mean_ns":statistics.mean(v),"median_ns":statistics.median(v)} for k,v in data[side]["operations"].items()} for side in data}})
commands={}
for p in L.glob("*.command.json"):
    name=p.name.removesuffix(".command.json")
    if name.startswith("seal") or name=="verify": continue
    exitpath=L/(name+".exit.json")
    e=load(exitpath) if exitpath.exists() else {"exit":None,"record_missing":True,
        "note":"Early unsuccessful launch has no exit receipt. Not treated as a completed command."}
    commands[name]={"command":load(p),"exit":e,"merged_output":name+".log" if (L/(name+".log")).exists() else None}
write(L/"commands.json",{"commands":commands,
    "candidate_native_build":{"receipt":"candidate/build/sign-31.build.json","output":"candidate/build/sign-31.build.log","exit":0},
    "reference_native_build":{"receipt":"installed/cmake/ngcc-reports/build.json","output":"installed/cmake/ngcc-reports/sign-31.build.log","exit":0},
    "initial_failures":"Early configure launch failures and post-install receipt path failure are retained. Successful configure-r2/build/install and reference-receipt bind actual installed artifacts."})
limitations=["No submitted official KAT vectors compared (NOKAT).",
    "ASan/UBSan instrument oracle C only; assembly and full API libraries are not instrumented. Protected pages cover assembly read boundaries.",
    "No allocation-failure injection into DRNG; actual verification rejection and its post-operation DRNG state/next64 bytes are tested.",
    "ABI caller-save and leaf behavior statically audited from .S and disassembly; no dynamic register sentinel probe.",
    "macOS libSystem shared-cache bytes not separately copied; OS/SDK/load identities retained.",
    "The first unsuccessful configure launch has no exit receipt; later configure-r1 captures missing-cmake error and configure-r2/build/install all pass."]
replay=load(L/"patch-replay.json")
assert replay["exact_bytes"] and replay["patch_sha256"]==sha(L/"promotion.patch")
result={"schema":1,"sealed":True,"decision":decision,"id":"sign-31","parameter":"TSUOV_128",
    "baseline_head":HEAD,"approaches":1,"formal_sequences":1,"samples_per_side":90,"batches":3,
    "timing":stats,"reduction_percent":gains,"raw":raw,
    "correctness":{"status":"PASS","generated_kat_per_side":100,"full_kat_exact":True,"official_vectors_checked":False,
        "direct_api_cases":16,"actual_verify_rejections":47,"exact_pk_sk_sig_lengths_bytes":True,
        "cross_verification":True,"post_operation_drng_state_and_next64_exact":True,
        "keygen_draws":2,"sign_draws":3,"independent_arithmetic_cases":131460,"sanitized_oracle_cases":131460,
        "api_binary_sha256":sha(L/"api-installed.bin")},
    "patch":"promotion.patch","source_manifest":"source-manifest.json","proof_manifest":"proof-manifest.json",
    "limitations":limitations,"parent_review_required":True,"main_repository_modified":False,"commit_or_push":False}
write(L/"result.json",result)
(L/"RESULT.md").write_text(
    f"# sign-31 / TSUOV_128: {decision}\n\nFrozen project HEAD `{HEAD}`. One NEON four-dot-product leaf approach; one formal sequence, 30 samples x three paired batches per side. O2 builds, jobs=1, maththreads=1, shared existing budget.\n\n"
    f"E2E wall mean reduction {gains['wall']['mean']:.6f}%, median {gains['wall']['median']:.6f}%; CPU mean {gains['cpu']['mean']:.6f}%, median {gains['cpu']['median']:.6f}%. E2E is sum of actual keygen/sign/verify for each sample; no filtering or retest.\n\n"
    "Kernel: unsigned-byte products widen to 16 bits, accumulate into 32 bits and reduce horizontally; scalar tail. All input planes may alias; output is a local nonoverlapping four-word buffer. uint32 wrap is preserved. C q31 reductions, layout, padding, signature encoding, seeds and rejection remain unchanged. The sequential alias semantics of phi_t2_q31_planar are untouched. Hot callsites are MATRIX_mul_MATRIX and VECTOR_mul_MATRIX; KeyGen calls the kernel 16592 times at padded length64.\n\n"
    "Evidence: 100 complete generated KAT records per side (455284 bytes, exact); 16 direct API cases, 47 actual verify rejections; full pk779/sk32/sig896 bytes and lengths, offsets1..16, guards, immutable inputs, cross verification, ignored-length behavior. Exact post-operation DRNG state and next64 bytes, keygen2/sign3 draw replay. Independent uint64 arithmetic oracle: 131460 cases, repeated under ASan/UBSan, includes full byte and field range, scalar tails, aliases, wrap and protected boundaries.\n\n"
    "Ordinary reference CMake O2 configure/build/install passed; installed bytes equal built library. Candidate unchanged arm_optimization builder passed and input snapshots/hash receipts match. Source/SDK dependencies, tools, runner source and library identities are bound in source-manifest.json; raw samples and full command outputs remain in this lane. promotion.patch contains only this parameter's new assembly overlay. Parent alone reviews and publishes.\n\n"
    "## Limitations\n\n"+"\n".join("- "+s for s in limitations)+"\n")

proof={}
roots=[L/"proof-source",L/"candidate/build",L/"candidate/work",L/"installed/cmake",L/"installed/prefix",L/"timing-source"]
paths=list(L.glob("*"))
for root in roots: paths.extend(root.rglob("*"))
for p in sorted(set(paths)):
    if not p.is_file(): continue
    relative=str(p.relative_to(L))
    if relative in ("FINAL-BINDING.json","proof-manifest.json","verify.log","verify.exit.json","verify.command.json") or relative.startswith("seal-r2.") or relative.startswith("seal-r2-"): continue
    proof[relative]=sha(p)
write(L/"proof-manifest.json",{"schema":1,"files":proof,"excludes":"Self, final binding, seal/verify command completion artifacts, archived project trees (covered by head.tar and reference-preservation)."})
write(L/"FINAL-BINDING.json",{"schema":1,"sealed":True,"baseline_head":HEAD,"decision":decision,
    "files":{name:sha(L/name) for name in ("result.json","RESULT.md","promotion.patch","source-manifest.json","proof-manifest.json","timing-review.json","reference-preservation.json","commands.json","kat-parity.json")},
    "libraries":{side:sha(lib(side)) for side in ("installed","candidate")}})
verify()
print(json.dumps({"decision":decision,"reduction_percent":gains,"proof_files":len(proof),"source_files":len(files)}),flush=True)
