import csv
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
HEAD="4b3a7cd11303037397425bde4b4fe79fd4db4ef2"
OVERLAY=Path("vendor/ngcc-opt-aarch64/sign-31")
def sha(p):
    h=hashlib.sha256()
    with Path(p).open("rb") as f:
        for block in iter(lambda:f.read(1048576),b""): h.update(block)
    return h.hexdigest()
def load(p): return json.loads(Path(p).read_text())
def save(p,d): Path(p).write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
def lib(side):
    return L/("installed/prefix/lib/pqforge/modules/sign-31/lib/libTSUOV_256.so"
              if side=="installed" else "candidate/build/modules/sign-31/lib/libTSUOV_256.so")
def verify():
    binding=load(L/"FINAL-BINDING.json")
    for name,digest in binding["files"].items(): assert sha(L/name)==digest,name
    for name,digest in load(L/"proof-manifest.json")["files"].items(): assert sha(L/name)==digest,name
    for name,entry in load(L/"source-manifest.json")["files"].items():
        assert sha(L/entry["snapshot"])==entry["sha256"],name
    for side,digest in binding["libraries"].items(): assert sha(lib(side))==digest
    print("PASS final binding, full proof manifest, source closure and selected modules",flush=True)

if "--verify" in sys.argv:
    verify()
    sys.exit(0)

old=L/"installed/project"/OVERLAY
new=L/"candidate/project"/OVERLAY
if "--patch" in sys.argv:
    patch=""; changed=[]
    for p in sorted(new.rglob("*")):
        if not p.is_file(): continue
        name=str(p.relative_to(L/"candidate/project"))
        before=L/"installed/project"/name
        a=before.read_bytes() if before.exists() else b""
        b=p.read_bytes()
        if a==b: continue
        changed.append(name)
        patch+=f"diff --git a/{name} b/{name}\n"
        if not before.exists(): patch+="new file mode 100644\n"
        for line in difflib.unified_diff(a.decode().splitlines(keepends=True),b.decode().splitlines(keepends=True),
            fromfile="a/"+name if before.exists() else "/dev/null",tofile="b/"+name):
            patch+=line if line.endswith("\n") else line+"\n\\ No newline at end of file\n"
    (L/"promotion.patch").write_text(patch)
    save(L/"patch-files.json",{"changed_files":changed,"count":len(changed)})
    print("Prepared parameter-only patch:",len(changed),"files",flush=True)
    sys.exit(0)

assert load(L/"assignments.json")["baseline_head"]==HEAD
assert (L/"frozen-object.log").read_text().strip()=="commit"
runner=load(L/"runner-freeze.json")
assert sha(L/"timing-runner")==runner["runner"]
assert sha(runner["libpqforge"])==runner["libpqforge_sha256"]
assert sha(lib("installed"))==load(L/"install-receipt.json")["sha256"]
receipt=load(L/"candidate/build/sign-31.build.json")
assert receipt["build_exit"]==0 and receipt["parameters"]==["TSUOV_256"]
assert receipt["modules"][0]["sha256"]==sha(lib("candidate"))
for name,digest in receipt["inputs_sha256"].items():
    assert sha(L/"candidate/project"/name)==digest
    assert sha(Path(receipt["source_snapshot"])/name)==digest

preserved={}; old_overlay={}
with tarfile.open(L/"head.tar") as archive:
    for m in archive:
        if not m.isfile(): continue
        if not m.name.startswith(("vendor/ngcc/sign-31/","vendor/ngcc-opt-aarch64/sign-31/")): continue
        digest=hashlib.sha256(archive.extractfile(m).read()).hexdigest()
        assert sha(L/"installed/project"/m.name)==digest,m.name
        if m.name.startswith("vendor/ngcc/sign-31/"):
            assert sha(L/"candidate/project"/m.name)==digest,m.name
            preserved[m.name]=digest
        else:
            old_overlay[m.name]=digest
            if m.name!=str(OVERLAY/"implementation.json"):
                assert sha(L/"candidate/project"/m.name)==digest,m.name
config0=load(old/"implementation.json"); config1=load(new/"implementation.json")
assert config1["overrides"]["TSUOV_128"]==config0["overrides"]["TSUOV_128"]
assert config1["assembly"][:len(config0["assembly"])]==config0["assembly"]
assert config1["parameters"]==["TSUOV_128","TSUOV_256"]
assert set(config1["overrides"])-set(config0["overrides"])=={"TSUOV_256"}
save(L/"reference-preservation.json",{"baseline_head":HEAD,"reference_files":preserved,
    "prior_overlay_files":old_overlay,"tsuov128_source_bytes_exact":True,
    "tsuov128_config_entry_exact":True,"archive_sha256":sha(L/"head.tar")})
replay=load(L/"patch-replay.json")
assert replay["exact_bytes"] and replay["patch_sha256"]==sha(L/"promotion.patch")

sources={}
def snapshot(p):
    p=Path(p).resolve(strict=True)
    key=str(p.relative_to(L)) if p.is_relative_to(L) else str(p)
    target=L/"proof-source"/(key if p.is_relative_to(L) else "external/"+key.lstrip("/"))
    target.parent.mkdir(parents=True,exist_ok=True)
    if not target.exists() or sha(target)!=sha(p): shutil.copy2(p,target)
    assert sha(target)==sha(p),key
    sources[key]={"sha256":sha(p),"snapshot":str(target.relative_to(L))}
    return key
dependencies=[]
for item in load(L/"dependency-index.json"):
    tokens=shlex.split((L/(item["name"]+".log")).read_text().replace("\\\n"," "))
    assert tokens.pop(0)=="proof:"
    deps=[snapshot(Path(item["cwd"])/token) for token in tokens if token!="proof:"]
    assert deps
    dependencies.append({**item,"dependencies":deps})
for p in (L/"installed/cmake/CMakeFiles").rglob("*.o.d"):
    tokens=shlex.split(p.read_text().replace("\\\n"," "))
    assert tokens.pop(0).endswith(":")
    dependencies.append({"name":str(p.relative_to(L)),"dependencies":[snapshot(x) for x in tokens]})
for side in ("installed","candidate"):
    root=L/side/"project"
    for folder in ("tools","cmake","src/core","include","vendor/ngcc/api",str(OVERLAY)):
        for p in (root/folder).rglob("*"):
            if p.is_file(): snapshot(p)
    for name in ("CMakeLists.txt","metadata/ngcc/candidates.json","vendor/ngcc/upstream.json",
                 "vendor/ngcc/sign-31/Makefile","benchmarks/ngcc-opt-aarch64/comparison.csv"):
        snapshot(root/name)
    ref=next((root/"vendor/ngcc/sign-31").rglob("TSUOV_256/tsuov_core.c")).parent
    for p in ref.iterdir():
        if p.is_file(): snapshot(p)
    for p in (new/"glue/TSUOV_256").glob("*.h"):
        assert p.read_bytes()==(ref/p.name).read_bytes()
for folder in ("candidate/work","installed/cmake/ngcc-work","timing-source"):
    for p in (L/folder).rglob("*"):
        if p.is_file() and (p.suffix in (".h",".c",".S",".mk",".map",".py",".json") or p.name=="Makefile"):
            snapshot(p)
for p in L.iterdir():
    if p.is_file() and (p.suffix in (".py",".c") or p.name in
        ("contract.md","contract-r06.md","baseline.json","assignments.json","selection.json","ARITHMETIC.md")):
        snapshot(p)
for name in ("budget.py","sitecustomize.py"):
    snapshot(Path("/Users/bytedance/Library/Caches/pqforge-supervision/four-worker-budget")/name)
snapshot("/Users/bytedance/Library/Caches/pqforge-supervision/run_four_native.py")
sdk=Path((L/"sdk.log").read_text().strip())
for name in ("SDKSettings.json","usr/lib/libSystem.tbd"):
    snapshot(sdk/name)
tools={}
for name in ("/usr/bin/clang","/usr/bin/make","/usr/bin/otool","/usr/bin/nm","/usr/bin/git",
    "/usr/bin/tar","/usr/bin/xcrun","/Library/Developer/CommandLineTools/usr/bin/clang",
    "/Library/Developer/CommandLineTools/usr/bin/ld","/opt/homebrew/bin/python3.12",
    "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin/cmake"):
    p=Path(name).resolve(strict=True)
    tools[name]={"resolved":str(p),"sha256":sha(p)}
for module in list(sys.modules.values()):
    p=getattr(module,"__file__",None)
    if p and Path(p).is_file(): snapshot(p)
asm=re.sub(r"//.*","",(new/"asm/dot4_256.S").read_text())
assert not re.search(r"\b(?:[xw](?:18|19|2[0-9])|[vd](?:8|9|1[0-5])|sp|bl|blr)\b",asm)
table=L/"installed/project/benchmarks/ngcc-opt-aarch64/comparison.csv"
with table.open() as f: count=sum(1 for _ in csv.DictReader(f))
assert count==2070,count
save(L/"source-manifest.json",{"schema":1,"baseline_head":HEAD,"frozen_csv_rows":count,
    "vendor_upstream_pin":receipt["source_commit"],"files":sources,"dependencies":dependencies,"tools":tools,
    "sdk_path":str(sdk),"sdk_version":(L/"sdk-version.log").read_text().strip(),
    "libraries":{side:{"path":str(lib(side)),"sha256":sha(lib(side))} for side in ("installed","candidate")},
    "runner":runner,"preservation":"reference-preservation.json",
    "ABI":{"static_caller_save_leaf_audit":True,"actual_disassembly":"disassembly.log","dynamic_sentinel_probe":False},
    "runtime_dependencies":["dependencies-installed.log","dependencies-candidate.log","runner-dependencies.log","tool-dependencies.log"],
    "sdk_shared_cache_scope":"SDK headers and tbd copied; libSystem shared-cache runtime identity bound to OS and load records, bytes not extracted"})

kat=L/"kat-installed/KAT_SIG_TSUOV_256.txt"
assert kat.read_bytes()==(L/"kat-candidate/KAT_SIG_TSUOV_256.txt").read_bytes()
assert kat.read_text().count("Count = ")==100
assert (L/"api-installed.bin").read_bytes()==(L/"api-candidate.bin").read_bytes()
assert (L/"full-installed.bin").read_bytes()==(L/"full-candidate.bin").read_bytes()
assert "PASS 16" in (L/"api-parity.log").read_text()
for name in ("oracle.log","oracle-sanitized.log"): assert "PASS 131460" in (L/name).read_text()
save(L/"kat-parity.json",{"generated_records_per_side":100,"full_exact":True,"sha256":sha(kat),
    "bytes":kat.stat().st_size,"official_vectors_checked":False,"generation_exits":[2,2],"official_status":"NOKAT"})
data={}; raw=[]; checks=(L/"full-output.log").read_text().splitlines()
ops=("keygen","sign","verify")
for side in ("installed","candidate"):
    data[side]={"wall":[],"cpu":[],"operations":{k:[] for k in ops}}
    for batch in range(3):
        name=f"formal-{side}-{batch}.json"; d=load(L/name); raw.append(name)
        assert d["complete"] and d["validation"]=="pass" and d["samples"]==30
        assert d["worker_threads"]==1 and d["message_bytes"]==56
        assert d["seed_schedule"]=="original-48-byte-sample-index-v1"
        assert d["actual_backend"]==("Reference_Implementation" if side=="installed" else "AArch64_Assembly")
        assert d["instance"]=="TSUOV_256" and d["public_case_fnv1a64"]==checks
        for kind,key in (("wall","measurements"),("cpu","cpu_measurements")):
            assert len(d[key])==30
            for row in d[key]:
                assert set(row)==set(ops) and all(row[k]>0 for k in ops)
                data[side][kind].append(sum(row[k] for k in ops))
                if kind=="wall":
                    for k in ops: data[side]["operations"][k].append(row[k])
stats={}; gains={}
for kind in ("wall","cpu"):
    stats[kind]={side:{"mean_ns":statistics.mean(data[side][kind]),
                      "median_ns":statistics.median(data[side][kind]),"samples":len(data[side][kind])} for side in data}
    gains[kind]={metric:100*(1-stats[kind]["candidate"][metric+"_ns"]/stats[kind]["installed"][metric+"_ns"])
                 for metric in ("mean","median")}
decision="PROMOTE" if min(gains["wall"].values())>=1 and min(gains["cpu"].values())>0 else "HOLD"
save(L/"timing-review.json",{"decision":decision,"stats":stats,"reduction_percent":gains,"raw":raw,
    "formula":"Per-sample complete keygen+sign+verify sum, pooled 90 per side, no filtering or retiming",
    "operation_stats":{s:{k:{"mean_ns":statistics.mean(v),"median_ns":statistics.median(v)}
                        for k,v in data[s]["operations"].items()} for s in data}})
commands={}
for p in L.glob("*.command.json"):
    name=p.name.removesuffix(".command.json")
    if name in ("seal-r2","verify"): continue
    assert (L/(name+".exit.json")).exists(),name
    commands[name]={"command":load(p),"exit":load(L/(name+".exit.json")),"full_merged_output":name+".log"}
save(L/"commands.json",{"commands":commands,"candidate_build":{"command":receipt["command"],"exit":receipt["build_exit"],
    "full_output":"candidate/build/sign-31.build.log","receipt":"candidate/build/sign-31.build.json"},
    "reference_build":{"receipt":"installed/cmake/ngcc-reports/build.json","full_output":"installed/cmake/ngcc-reports/sign-31.build.log"},
    "admission":"existing four-worker-budget; Python coordinator has no outer native lease; all native children admitted"})
limitations=["Official submitted vectors not compared; generated parity is 100 records/side and official status NOKAT.",
    "ASan/UBSan instruments the independent oracle C harness only, not assembly or complete API libraries.",
    "No DRNG allocation-failure injection; actual verification failures and ignored-length contracts tested with fully backed buffers.",
    "ABI is static source and actual-disassembly audit; no dynamic callee-save sentinel probe.",
    "libSystem shared-cache runtime bytes not extracted; OS/SDK and actual load identities retained.",
    "Full timing-seed outputs are an explicitly untimed deterministic replay; the frozen timing runner itself emits checksums only.",
    "macOS single-thread execution is not hard CPU affinity; no exclusive retiming performed."]
result={"schema":1,"decision":decision,"sealed":True,"cache_only":True,"parent_review_required":True,
    "id":"sign-31","parameter":"TSUOV_256","baseline_head":HEAD,"frozen_csv_rows":count,
    "approaches":1,"formal_sequences":1,"batches":3,"samples_per_side":90,"raw":raw,
    "timing":stats,"reduction_percent":gains,"patch_files":load(L/"patch-files.json"),
    "correctness":{"generated_KAT_records_per_side":100,"kat_bytes":kat.stat().st_size,"full_KAT_exact":True,
        "direct_api_cases":16,"verify_rejections":47,"pk_bytes":2170,"sk_bytes":64,"signature_bytes":2412,
        "exact_lengths_and_bytes":True,"cross_verification":True,"guards_offsets_input_immutability":True,
        "post_operation_DRNG_state_and_next64":True,"seed_draw_bits":256,"keygen_draws":2,"sign_draws":3,
        "integer_oracle_cases":131460,"sanitized_oracle_cases":131460,"timing_seed_full_replay_cases_per_side":30,
        "all_formal_checksums_bound_to_full_replay":True},
    "preserved_TSUOV128":True,"main_modified":False,"commit_push_publication":False,"limitations":limitations}
save(L/"result.json",result)
(L/"RESULT.md").write_text(
    f"# TSUOV_256 / sign-31: {decision}\n\n"
    f"Cache-only, pending independent parent review. Frozen HEAD `{HEAD}`, CSV 2070 rows. "
    "One parameter-specific NEON four-dot leaf approach; promoted TSUOV128 source/config entry preserved exactly.\n\n"
    f"E2E wall mean reduction **{gains['wall']['mean']:.4f}%**, median **{gains['wall']['median']:.4f}%**; "
    f"CPU mean **{gains['cpu']['mean']:.4f}%**, median **{gains['cpu']['median']:.4f}%**. "
    "One formal sequence, 30 samples x three paired batches per side. "
    "E2E is each sample's complete keygen+sign+verify sum, without filtering.\n\n"
    "Ordinary O2 reference configure/build/install and unchanged candidate builder passed, jobs=1. "
    "Installed reference bytes equal built bytes. Actual selected physical modules are libTSUOV_256.so, "
    "with Reference_Implementation and AArch64_Assembly metadata respectively.\n\n"
    "Correctness: 100 complete generated KAT records per side, 1043284 bytes each, exact; "
    "16 direct API cases, 47 actual verification rejections; full pk2170/sk64/signature2412 bytes and lengths, "
    "cross-verification, guards, offsets and immutable inputs. Exact 165-byte DRNG state and next64, "
    "two/three 256-bit draws replayed for keygen/sign. Independent integer oracle: 131460 cases, "
    "repeated under ASan/UBSan. Untimed full-output replay: 30 seeds per side, all six formal checksum lists match.\n\n"
    "ARITHMETIC.md records source selection, dimensions, ranges, reduction, alias/tail and ABI reasoning. "
    "promotion.patch is parameter-only and replayed exactly. source-manifest.json, proof-manifest.json, "
    "commands.json and FINAL-BINDING.json bind source closure, tools, SDK, install/build receipts, "
    "actual modules, raw timings and full outputs. No main edits, commits, pushes or publication.\n\n"
    "## Limitations\n\n"+"\n".join("- "+x for x in limitations)+"\n")
proof={}
excluded={"proof-manifest.json","FINAL-BINDING.json",
          "seal-r2.log","seal-r2.command.json","seal-r2.exit.json",
          "verify.log","verify.command.json","verify.exit.json"}
for p in L.rglob("*"):
    if not p.is_file(): continue
    relative=p.relative_to(L)
    if relative.parts[:2] in (("candidate","project"),("installed","project")): continue
    if str(relative) in excluded: continue
    proof[str(relative)]=sha(p)
save(L/"proof-manifest.json",{"schema":1,"files":proof,
    "scope":"All lane artifacts except self/final binding/seal verification logs and frozen project trees; source closure and archive bind those trees."})
save(L/"FINAL-BINDING.json",{"schema":1,"sealed":True,"decision":decision,"baseline_head":HEAD,
    "files":{name:sha(L/name) for name in ("result.json","RESULT.md","ARITHMETIC.md","promotion.patch",
        "source-manifest.json","proof-manifest.json","commands.json","reference-preservation.json",
        "timing-review.json","kat-parity.json","full-output.json","patch-replay.json")},
    "libraries":{side:sha(lib(side)) for side in ("installed","candidate")}})
verify()
print(json.dumps({"decision":decision,"reduction_percent":gains,"proof_files":len(proof),"source_files":len(sources)}),flush=True)
