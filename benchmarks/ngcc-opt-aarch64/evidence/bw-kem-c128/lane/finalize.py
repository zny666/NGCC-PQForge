import difflib
import hashlib
import json
from pathlib import Path
import shlex
import shutil
import statistics
import tarfile

L = Path(__file__).resolve().parent
HEAD = "bd54c62f9d3e8eed481ceee80d114abef4a7d232"
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p, d):
    Path(p).write_text(json.dumps(d, indent=2, sort_keys=True)+"\n")
def sums(d, key):
    return [sum(row[op] for op in ("keygen", "encaps", "decaps")) for row in d[key]]
def stats(x):
    return {"mean_ns":statistics.mean(x), "median_ns":statistics.median(x),
            "min_ns":min(x), "max_ns":max(x), "stdev_ns":statistics.stdev(x),
            "p95_ns":sorted(x)[int(.95*(len(x)-1))]}
def reduction(a,b):
    return {k:100*(1-b[k]/a[k]) for k in ("mean_ns","median_ns")}

raw = {side:[] for side in ("installed","candidate")}
pairs = []
for batch in range(3):
    docs = {}
    for side in raw:
        p = L/f"formal-{side}-{batch}.json"
        d = json.loads(p.read_text())
        assert d["validation"]=="pass" and d["complete"] and d["samples"]==30
        assert d["message_bytes"]==56 and d["worker_threads"]==1
        assert d["seed_schedule"]=="original-48-byte-sample-index-v1"
        assert d["id"]=="kem-08" and d["instance"]=="BW_KEM_C128"
        assert len(d["measurements"])==len(d["cpu_measurements"])==len(d["public_case_fnv1a64"])==30
        assert all(set(r)=={"keygen","encaps","decaps"} for r in d["measurements"])
        raw[side].append(d);docs[side]=d
    assert docs["installed"]["public_case_fnv1a64"]==docs["candidate"]["public_case_fnv1a64"]
    a=stats(sums(docs["installed"],"measurements"));b=stats(sums(docs["candidate"],"measurements"))
    pairs.append({"batch":batch,"installed_wall":a,"candidate_wall":b,"wall_reduction_pct":reduction(a,b),
                  "checksum_equal":True})
summary = {}
for key, name in (("measurements","wall"),("cpu_measurements","cpu")):
    values = {s:[x for d in raw[s] for x in sums(d,key)] for s in raw}
    assert all(len(x)==90 for x in values.values())
    summary[name] = {s:stats(values[s]) for s in raw}
    summary[name]["reduction_pct"]=reduction(summary[name]["installed"],summary[name]["candidate"])
    save(L/(name+"-e2e-samples.json"),values)
promote = all(x>=1 for x in summary["wall"]["reduction_pct"].values()) and all(x>0 for x in summary["cpu"]["reduction_pct"].values())

kat = L/"kat-installed/KAT_KEM_BW_KEM_C128.txt"
other = L/"kat-candidate"/kat.name
assert kat.read_bytes()==other.read_bytes()
records = kat.read_text().strip().split("\n\n")
assert len(records)==100
for index, block in enumerate(records):
    fields = dict(line.split(" = ",1) for line in block.splitlines())
    assert int(fields["Count"])==index
    for label,n in (("PK",784),("SK",1585),("CT",768),("SS",16)):
        assert int(fields[label+"_Len"])==len(bytes.fromhex(fields[label]))==n
assert "PASS" in (L/"api-r1.stdout").read_text()
assert "PASS" in (L/"oracle-extended-san.stdout").read_text()

proof = {"schema":1,"baseline_head":HEAD,"archive_sha256":sha(L/"frozen.tar"),
         "formal_samples_per_side":90,"formal_raw":[],"pairs":pairs,"sources":{},"dependencies":{},
         "libraries":{}, "runner":{"path":"timing-runner","sha256":sha(L/"timing-runner")},
         "kat":{"records_per_side":100,"sha256":sha(kat),"exact_pk_sk_ct_ss_length_verified":True},
         "mapping":{}, "normalized_flags":{}, "abi":{}}
with tarfile.open(L/"frozen.tar") as archive:
    for side in raw:
        root=L/side/"project"
        receipt=json.loads((L/side/"build/kem-08.build.json").read_text())
        proof["libraries"][side]=receipt["modules"][0]
        module=L/side/"build/modules/kem-08/lib/libBW_KEM_C128.so"
        assert sha(module)==receipt["modules"][0]["sha256"]
        proof["libraries"][side]["lane_path"]=str(module.relative_to(L))
        proof["libraries"][side]["build_receipt"]=str((L/side/"build/kem-08.build.json").relative_to(L))
        audited=L/side/"audit-build/modules/kem-08/lib/libBW_KEM_C128.so"
        proof["libraries"][side]["audit_build_sha256"]=sha(audited)
        proof["libraries"][side]["audit_build_receipt"]=side+"/audit-build/kem-08.build.json"
        proof["libraries"][side]["audit_byte_identical_to_measured"]=sha(audited)==sha(module)
        proof["mapping"][side]={"path":side+"/expanded-mapping.mk","sha256":sha(L/side/"expanded-mapping.mk")}
        proof["normalized_flags"][side]={k:receipt[k].replace(str(root),"<PROJECT>") for k in ("compile_flags","cxxflags","assembly_flags")}
        inputs = dict(receipt["inputs_sha256"])
        for p in (root/"vendor/ngcc/kem-08/Implementations/Reference_Implementation/BW_KEM_C128").iterdir():
            if p.is_file(): inputs[str(p.relative_to(root))]=sha(p)
        for p in (root/"vendor/ngcc/api").iterdir():
            if p.is_file(): inputs[str(p.relative_to(root))]=sha(p)
        for name in ("arm_optimization.py","build_selection.py","source_snapshot.py"):
            p=root/"tools"/name;inputs[str(p.relative_to(root))]=sha(p)
        for relative,digest in inputs.items():
            p=root/relative;assert sha(p)==digest
            if relative != "vendor/ngcc-opt-aarch64/kem-08/glue/BW_KEM_C128/ntt.c" and not (side=="candidate" and relative=="vendor/ngcc-opt-aarch64/kem-08/implementation.json"):
                member=archive.getmember(relative)
                assert hashlib.sha256(archive.extractfile(member).read()).hexdigest()==digest
        proof["sources"][side]=inputs
        deps={}
        for p in sorted(L.glob(f"source-deps-{side}-*.stdout")):
            text=p.read_text().replace("\\\n"," ")
            files=shlex.split(text.split(":",1)[1])
            cwd=L/side/"work/kem-08"
            for f in files:
                source=Path(f) if Path(f).is_absolute() else cwd/f
                source=source.resolve(strict=True);digest=sha(source)
                deps[str(source)] = digest
                destination=L/"dependency-snapshot"/str(source).lstrip("/")
                destination.parent.mkdir(parents=True,exist_ok=True)
                if not destination.exists():
                    shutil.copy2(source,destination)
                assert sha(destination)==digest
        proof["dependencies"][side]=deps
        symbols=[line.split()[-1] for line in (L/("exports-"+side+".stdout")).read_text().splitlines()]
        imports=(L/("undefined-"+side+".stdout")).read_text().splitlines()
        proof["abi"][side]={"exports":sorted(symbols),"imports":sorted(imports),
                            "dynamic_dependencies_receipt":"dependencies-"+side+".stdout"}
    assert proof["normalized_flags"]["installed"]==proof["normalized_flags"]["candidate"]
    assert proof["abi"]["installed"]["exports"]==proof["abi"]["candidate"]["exports"]
    assert proof["abi"]["installed"]["imports"]==proof["abi"]["candidate"]["imports"]
    assert proof["sources"]["installed"]["vendor/ngcc-opt-aarch64/kem-08/implementation.json"]==sha(L/"installed/project/vendor/ngcc-opt-aarch64/kem-08/implementation.json")
    mapping="vendor/ngcc-opt-aarch64/kem-08/implementation.json"
    source="vendor/ngcc-opt-aarch64/kem-08/glue/BW_KEM_C128/ntt.c"
    installed=(L/"installed/project"/mapping).read_text().splitlines(keepends=True)
    candidate=(L/"candidate/project"/mapping).read_text().splitlines(keepends=True)
    hunks=list(difflib.unified_diff(installed,candidate,n=3))[2:]
    hunks=["@@\n" if line.startswith("@@ ") else line for line in hunks]
    patch="*** Begin Patch\n*** Update File: "+mapping+"\n"+"".join(hunks)
    patch+="*** Add File: "+source+"\n"
    patch+="".join("+"+line+"\n" for line in (L/"candidate/project"/source).read_text().splitlines())
    patch+="*** End Patch\n"
    (L/"promotion.patch").write_text(patch)
    proof["promotion"]={"files":[mapping,source],"patch_sha256":sha(L/"promotion.patch"),
                        "candidate_ntt_sha256":sha(L/"candidate/project"/source),
                        "frozen_mapping_sha256":sha(L/"installed/project"/mapping)}
for side in raw:
    for batch in range(3):
        p=L/f"formal-{side}-{batch}.json"
        proof["formal_raw"].append({"path":p.name,"sha256":sha(p),"library_sha256":proof["libraries"][side]["sha256"],
                                   "runner_sha256":proof["runner"]["sha256"],"command":p.stem+".command.json",
                                   "exit":p.stem+".exit.json"})
proof["harness_sources"]={str(p.relative_to(L)):sha(p) for p in sorted((L/"timing-source").rglob("*")) if p.is_file()}
proof["validation_sources"]={p:sha(L/p) for p in ("api.c","oracle.c","ngcc_kat.c","driver.py","finalize.py")}
proof["artifact_hashes"]={}
for p in sorted(L.iterdir()):
    if p.is_file() and p.name not in ("proof-manifest.json","result.json","RESULT.md") and not (p.name.startswith("finalize") and p.suffix != ".py"):
        proof["artifact_hashes"][p.name]=sha(p)
save(L/"proof-manifest.json",proof)
limitations=[
    "Generated KAT parity only: no matching official submitted vectors supplied; both KAT exits=2 NOKAT.",
    "ASan+UBSan instruments the lane arithmetic harness and included candidate NTT only, not the complete dynamically loaded KEM modules.",
    "Frozen speed-cpu checksum covers public pk/ct plus fixed message; secret sk/ss equality is independently established by direct API and complete KAT comparisons.",
    "AArch64 NEON needs no new AES/PMULL admission; existing required_features FEAT_SHA3 is unchanged. Builder feature admission remains candidate-global.",
    "One 30x3 paired formal campaign under the shared FOUR budget; no exclusive rerun. CPU timer resolution is 1000 ns.",
    "Original builder helper probes were budget-admitted but not separately raw-logged; a subsequent ordinary audited build retains full probe streams and exact argv/exit. Original measured modules and compile/link logs stay immutable. Candidate audit module is byte-identical; installed audit module has changed ordinary object link order (audit-log-diff.stdout), so it is not substituted for the measured installed library.",
    "Setup rejected an unrelated kem-40 absolute KAT symlink, then omitted absolute symlinks; all relevant frozen source bytes are verified directly against git archive.",
    "send_message is unavailable in this tool session; checkpoints were sent as commentary and retained in lane selection/correctness/result artifacts."
]
result={"schema":1,"status":"PROMOTE" if promote else "HOLD","baseline_head":HEAD,
        "id":"kem-08","parameter":"BW_KEM_C128","approaches":1,"summary":summary,"paired_batches":pairs,
        "reason":"E2E wall median and mean reductions >=1%, supported by positive CPU median and mean; exact arithmetic/API/generated KAT parity passed." if promote else "Formal E2E or CPU acceptance threshold not met.",
        "actual_samples_per_side":90,"message_bytes":56,"operations":["keygen","encaps","decaps"],
        "correctness":{"kat_records_per_side":100,"api_cases":12,"cross_decaps":24,
                       "malformed_decaps":120,"invalid_calls":144,"ntt_inverse_cases":16000,
                       "barrett_inputs":65536,"basemul_alias_cases":30000,"schoolbook_products":32},
        "libraries":proof["libraries"],"runner":proof["runner"],"raw":proof["formal_raw"],
        "proof_manifest":{"path":"proof-manifest.json","sha256":sha(L/"proof-manifest.json")},
        "promotion_patch":{"path":"promotion.patch","sha256":sha(L/"promotion.patch")},
        "limitations":limitations,"parent_application_required":True,"repository_modified":False}
save(L/"result.json",result)
w=summary["wall"]["reduction_pct"];c=summary["cpu"]["reduction_pct"]
doc=f"""# {result['status']}: BW_KEM_C128 NTT

Frozen installed HEAD: `{HEAD}`. One bounded approach; no repository edits, commit, push, or extra agents.

## Selection

Parameter-only `glue/BW_KEM_C128/ntt.c` replaces the frozen scalar NTT via one added source mapping.
NEON processes eight exact signed Montgomery butterflies for len >= 8, inverse Barrett reduction and final scaling.
Length-2/4 stages stay scalar; scalar Montgomery arithmetic is inlined. `basemul` algorithm, twiddle bytes,
DRNG consumption, packing, coding, API and reference source contracts stay intact.

## Acceptance

30 samples x 3 paired batches per side; 90 actual complete API samples per side. E2E is the sum of
keygen + encaps + decaps for each actual sample, not a sum of operation medians.
Message bytes=56; original 48-byte sample-index seed schedule; alternating installed/candidate side order.
All six raw files and all 90 paired public checksums pass.

| E2E statistic | Installed ns | Candidate ns | Reduction |
| --- | ---: | ---: | ---: |
| Wall median | {summary['wall']['installed']['median_ns']:.1f} | {summary['wall']['candidate']['median_ns']:.1f} | {w['median_ns']:.4f}% |
| Wall mean | {summary['wall']['installed']['mean_ns']:.1f} | {summary['wall']['candidate']['mean_ns']:.1f} | {w['mean_ns']:.4f}% |
| CPU median | {summary['cpu']['installed']['median_ns']:.1f} | {summary['cpu']['candidate']['median_ns']:.1f} | {c['median_ns']:.4f}% |
| CPU mean | {summary['cpu']['installed']['mean_ns']:.1f} | {summary['cpu']['candidate']['mean_ns']:.1f} | {c['mean_ns']:.4f}% |

{result['reason']}

## Correctness

- Complete 100-record generated KAT files match exactly, including every PK/SK/CT/SS byte and actual length.
- 12 direct cases: pk=784, sk=1585, ct=768, ss=16; 24 cross-decaps; guards and byte-offset buffers.
- 120 valid-length mutated ciphertext decaps: installed and candidate return -1, length=16 and exact matching `rkprf(z,ct)` fallback.
- 144 invalid-argument/length calls preserve output sentinels/lengths and DRNG state; post-failure DRNG streams match.
- Independent int64/modular oracle: 16,000 exact NTT/inverse cases, full signed/noncanonical and realistic inputs,
  eight legal int16 alignments and in-place guards; all 65,536 Barrett inputs; 30,000 basemul cases including sequential r=a/r=b alias behavior.
- 32 independent O(N^2) schoolbook products in Z_3329[X]/(X^256+1) match NTT multiplication.
- Extended arithmetic harness passes ordinary O2 and ASan+UBSan. Exports, imports and dynamic dependency names match.

## Artifacts

`proof-manifest.json` binds frozen archive, actual libraries, all six formal raw files, runner, full harness sources,
all expanded source mappings, normalized identical build flags, reference and overlay source bytes, and compiler-expanded
dependencies with retained `dependency-snapshot/` bytes. `result.json` binds the manifest and minimal apply_patch `promotion.patch`.
Library SHA256 installed: `{proof['libraries']['installed']['sha256']}`.
Library SHA256 candidate: `{proof['libraries']['candidate']['sha256']}`.
Runner SHA256: `{proof['runner']['sha256']}`.

First candidate build failed on a narrowing-shift immediate and was fixed before validation;
failed receipt/log and source snapshot are retained. Initial API harness stopped before any case on a wrong
rkprf export name; fixed lane harness passed, candidate code unchanged.
Audited builder utility probes and replay builds are retained separately; candidate replay is byte-identical.
Installed replay changes ordinary object link order, and its different hash is explicitly distinguished from the original measured module.

## Limitations

"""+ "\n".join("- "+x for x in limitations)+"""

Parent must independently review raw/source proofs and apply the two-file patch against the frozen mapping before repository acceptance.
"""
(L/"RESULT.md").write_text(doc)
print(json.dumps({"status":result["status"],"wall_reduction_pct":w,"cpu_reduction_pct":c,
                  "manifest_sha256":sha(L/"proof-manifest.json")},indent=2),flush=True)
