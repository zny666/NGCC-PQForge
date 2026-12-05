import hashlib
import json
from pathlib import Path
import re
import shlex
import shutil
import statistics as S

L = Path(__file__).resolve().parent
HEAD = "bd54c62f9d3e8eed481ceee80d114abef4a7d232"

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name, data):
    (L/name).write_text(json.dumps(data, indent=2, sort_keys=True)+"\n")

def load(name):
    return json.loads((L/name).read_text())

def summary(values):
    return {"count":len(values), "median_ns":S.median(values), "mean_ns":S.mean(values),
            "p95_ns":sorted(values)[int(.95*(len(values)-1))], "max_ns":max(values),
            "stdev_ns":S.pstdev(values)}

def reduction(a,b):
    return 100*(1-b/a)

raw = {}
stats = {}
for kind in ("smoke","formal"):
    counts = 1 if kind == "smoke" else 3
    combined = {}
    batches = []
    for batch in range(counts):
        data = {side:load(f"{kind}-{side}-{batch}.json") for side in ("installed","candidate")}
        for side, document in data.items():
            assert document["validation"] == "pass" and document["complete"]
            assert document["samples"] == (10 if kind == "smoke" else 30)
            assert document["worker_threads"] == 1 and document["message_bytes"] == 56
            assert document["seed_schedule"] == "original-48-byte-sample-index-v1"
            raw[f"{kind}-{side}-{batch}.json"] = sha(L/f"{kind}-{side}-{batch}.json")
        assert data["installed"]["public_case_fnv1a64"] == data["candidate"]["public_case_fnv1a64"]
        pair = {}
        for side, document in data.items():
            rows = {}
            for timer, key in (("wall","measurements"),("cpu","cpu_measurements")):
                values = [sum(row[x] for x in ("keygen","encaps","decaps")) for row in document[key]]
                rows[timer] = summary(values)
                combined.setdefault(side,{}).setdefault(timer,[]).extend(values)
            pair[side] = rows
        batches.append(pair)
    totals = {side:{timer:summary(vals) for timer,vals in timers.items()} for side,timers in combined.items()}
    gains = {timer:{field:reduction(totals["installed"][timer][field+"_ns"], totals["candidate"][timer][field+"_ns"])
                    for field in ("median","mean")} for timer in ("wall","cpu")}
    stats[kind] = {"batches":batches, "combined":totals, "reduction_percent":gains}
write("statistics.json", stats)

kat_a = L/"kat-installed/KAT_KEM_Cheetah128.txt"
kat_b = L/"kat-candidate/KAT_KEM_Cheetah128.txt"
assert kat_a.read_bytes() == kat_b.read_bytes()
assert len(re.findall(r"^Count = ",kat_a.read_text(),re.M)) == 100
write("kat-parity.json", {"status":"PASS", "records":100, "bytes":kat_a.stat().st_size,
                       "installed_sha256":sha(kat_a), "candidate_sha256":sha(kat_b),
                       "official_vector_verification":False,
                       "note":"Both generation runs exit 2 NOKAT because matching submitted vectors were not supplied; complete generated files compared exactly, including SK and SS."})

def symbols(name):
    return sorted(line.split()[-1] for line in (L/name).read_text().splitlines() if line.strip())
assert symbols("exports-installed.log") == symbols("exports-candidate.log")
assert symbols("imports-installed.log") == symbols("imports-candidate.log")

references = {}
for folder in ("vendor/ngcc/kem-09","vendor/ngcc/api"):
    a = L/"installed/project"/folder
    b = L/"candidate/project"/folder
    paths_a = sorted(p.relative_to(a) for p in a.rglob("*") if p.is_file())
    paths_b = sorted(p.relative_to(b) for p in b.rglob("*") if p.is_file())
    assert paths_a == paths_b
    for rel in paths_a:
        assert sha(a/rel) == sha(b/rel)
        references[str(Path(folder)/rel)] = sha(a/rel)

relconfig = Path("vendor/ngcc-opt-aarch64/kem-09/implementation.json")
relpoly = Path("vendor/ngcc-opt-aarch64/kem-09/glue/Cheetah128/poly.c")
installed = L/"installed/project"
candidate = L/"candidate/project"
original = (installed/relconfig).read_text()
replacement = (candidate/relconfig).read_text()
old = '        "src/Cheetah128/drng.c": "glue/Cheetah128/drng.c"'
new = old+',\n        "src/Cheetah128/poly.c": "glue/Cheetah128/poly.c"'
assert original.replace(old,new,1) == replacement
original_config = json.loads(original)
candidate_config = json.loads(replacement)
for parameter in ("Cheetah256","Cheetah384","Cheetah512"):
    assert original_config["overrides"][parameter] == candidate_config["overrides"][parameter]
changed = []
overlay = "vendor/ngcc-opt-aarch64/kem-09"
for p in (candidate/overlay).rglob("*"):
    if p.is_file():
        rel = p.relative_to(candidate)
        if not (installed/rel).exists() or sha(p) != sha(installed/rel):
            changed.append(str(rel))
assert sorted(changed) == sorted(map(str,(relconfig,relpoly)))
poly = (candidate/relpoly).read_text()
patch = ("*** Begin Patch\n*** Update File: "+str(relconfig)+"\n@@\n-"+old+"\n"+
         "".join("+"+line+"\n" for line in new.splitlines())+
         "*** Add File: "+str(relpoly)+"\n"+
         "".join("+"+line+"\n" for line in poly.splitlines())+"*** End Patch\n")
(L/"promotion.patch").write_text(patch)
write("patch-validation.json", {"status":"PASS", "format":"apply_patch", "baseline_head":HEAD,
     "changed_paths":changed, "reference_byte_changes":0, "other_parameter_mapping_changes":0,
     "installed_config_sha256":sha(installed/relconfig), "candidate_config_sha256":sha(candidate/relconfig),
     "candidate_poly_sha256":sha(candidate/relpoly), "patch_sha256":sha(L/"promotion.patch")})

source = {"baseline_head":HEAD, "archive_sha256":sha(L/"head.tar"), "references_sha256":references,
          "sides":{}, "external_dependencies":{}}
for side in ("installed","candidate"):
    root = L/side
    receipt = load(f"{side}/build/kem-09.build.json")
    assert receipt["build_exit"] == 0
    normal = lambda text: text.replace(str(root/"project"),"<PROJECT>").replace(str(root/"work"),"<WORK>")
    normalized_flags = {key:normal(receipt[key]) for key in ("compile_flags","cxxflags","assembly_flags")}
    mappings = (root/"work/kem-09/assembly.mk").read_text()
    closure = {}
    translation_units = []
    for item in load(f"dependency-index-{side}.json"):
        text = (L/(item["receipt"]+".log")).read_text()
        deps = shlex.split(text.partition(":")[2].replace("\\\n"," "))
        names = []
        for dep in deps:
            path = (Path(item["cwd"])/dep).resolve()
            digest = sha(path)
            names.append(str(path))
            if path.is_relative_to(L):
                rel = path.relative_to(L)
                snapshot = L/"proof-source"/rel
                snapshot.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(path,snapshot)
                closure[str(rel)] = {"sha256":digest,"snapshot":str(snapshot.relative_to(L))}
            else:
                source["external_dependencies"][str(path)] = digest
        translation_units.append({**item, "dependencies":names})
    for rel in (Path("work/kem-09/Makefile"),Path("work/kem-09/assembly.mk")):
        path = root/rel
        snapshot = L/"proof-source"/side/rel
        snapshot.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(path,snapshot)
        closure[str(path.relative_to(L))] = {"sha256":sha(path),"snapshot":str(snapshot.relative_to(L))}
    # All immutable overlays and their shared include closure are recorded by the ordinary builder.
    for rel,digest in receipt["inputs_sha256"].items():
        assert sha(root/"project"/rel) == digest
    source["sides"][side] = {"build_receipt":f"{side}/build/kem-09.build.json",
       "normalized_flags":normalized_flags, "expanded_mapping":mappings, "dependencies":translation_units,
       "source_closure":closure, "overlay_inputs_sha256":receipt["inputs_sha256"],
       "library":f"{side}/build/modules/kem-09/lib/libCheetah128.so",
       "library_sha256":sha(root/"build/modules/kem-09/lib/libCheetah128.so"),
       "host":receipt["host"]}
assert source["sides"]["installed"]["normalized_flags"] == source["sides"]["candidate"]["normalized_flags"]
# The reference body included by the candidate wrapper must match the actual installed translation unit.
assert sha(installed/"vendor/ngcc/kem-09/Implementations/Reference_Implementation/Cheetah128/poly.c") == sha(L/"installed/work/kem-09/src/Cheetah128/poly.c")
source["harness"] = {"runner_sha256":sha(L/"timing-runner"),"kat_runner_sha256":sha(L/"ngcc_kat"),
                    "timing_source":{str(p.relative_to(L)):sha(p) for p in (L/"timing-source").rglob("*") if p.is_file()},
                    "kat_sources":{str(p.relative_to(L)):sha(p) for p in (installed/"vendor/ngcc/api/ngcc_kat.c",installed/"vendor/ngcc/api/drng.c")}}
write("source-manifest.json", source)

gains = stats["formal"]["reduction_percent"]
promote = gains["wall"]["median"] >= 1 and gains["wall"]["mean"] >= 1 and gains["cpu"]["median"] > 0 and gains["cpu"]["mean"] > 0
status = "PROMOTE" if promote else "HOLD"
reason = "Exact correctness and both required E2E wall reductions >=1%, with positive CPU mean and median evidence." if promote else "Formal complete-API acceptance threshold not met; preserve evidence and stop this bounded direction."
result = {"status":status, "reason":reason, "baseline_head":HEAD, "id":"kem-09", "parameter":"Cheetah128",
          "approaches_tried":1, "source_direction":"10-bit window extraction plus AArch64 CNT population counts in sample_noise_vector",
          "changed_paths":changed, "formal_samples_per_side":90, "formal_batches":3, "samples_per_batch":30,
          "statistics":stats["formal"], "raw_files_sha256":{k:v for k,v in raw.items() if k.startswith("formal")},
          "correctness":{"direct_cases":12,"cross_and_malformed_cases":60,"generated_kat_records":100,
                         "oracle_coefficients":load("correctness.json")["arithmetic_coefficients"],
                         "wrong_declared_lengths_full_backing_cases":6,"sanitizer_scope":"sampler only; ASan+UBSan exact-size input tails"},
          "source_manifest":"source-manifest.json","proof_manifest":"proof-manifest.json","promotion_patch":"promotion.patch",
          "limitations":["No matching submitted official vectors supplied; generated KAT parity only.",
                         "Implicit rejection preserves installed non-Boolean -fail mask and successful return codes.",
                         "No NULL or physically truncated buffers tested; installed APIs ignore declared lengths.",
                         "Existing builder feature admission is candidate-global (FEAT_SHA3); new CNT uses baseline Advanced SIMD, no AES/PMULL added.",
                         "Frozen approved complete-API runner checksum binds pk/ct and fixed message, not sk/ss; direct API bytes and generated KAT bind secrets.",
                         "Formal timings are short native API calls with 1us CPU timer resolution; all raw samples retained, no selected reruns."]}
write("result.json", result)
totals = stats["formal"]["combined"]
report = f"""# {status}: Cheetah128 Bounded Arithmetic Optimization

Frozen installed HEAD: `{HEAD}`. One approach, two parameter-local files.
{reason}

## Change

`glue/Cheetah128/poly.c` includes the unchanged frozen reference body with its
old sampler renamed and hidden, then exports the exact 10-bit-window sampler.
Ordinary O2 AArch64 disassembly confirms `ldrh`, `cnt.8b`, and `addv.8b`.
Only the Cheetah128 `poly.c` replacement mapping is added. Reference bytes,
NTT tables/repairs, DRNG consumption, KEM functions and other parameters are unchanged.

## Correctness

PASS: 12 complete exact pk/sk/ct/ss cases, 60 valid/corrupted cross-decaps cases,
post-decaps DRNG state/next-output equality, output guards, six wrong declared
length cases with full backing buffers, 12 arithmetic overlap cases, independent
bit-stream oracle with all 1024 ten-bit words and {result["correctness"]["oracle_coefficients"]} tested coefficients.
ASan+UBSan exercises only the changed sampler with exact-size buffers and tails.
Complete generated KAT files: 100 records each, 753390 bytes, byte-identical,
including SK/SS. Both runs exit 2 NOKAT; no official submitted-vector claim.
Public export/import symbol sets match; dependency logs retained.

Installed malformed-ct behavior returns 0 and 16 secret bytes; exact bytes match.
The existing `fail=(unsigned char)(-fail)` non-Boolean mask is preserved.
No generic rejection/error, NULL admission or physical-short-buffer claim.

## Formal Complete API

30 samples x 3 paired batches per side, message_bytes=56, original 48-byte
sample-index seeds; actual E2E = keygen + encaps + decaps per sample.
Pair order: installed/candidate, candidate/installed, installed/candidate.
All 90 public checksums per side match. Secret binding is provided by API/KAT.

| E2E Statistic | Installed ns | Candidate ns | Reduction |
|---|---:|---:|---:|
| Wall median | {totals["installed"]["wall"]["median_ns"]:.1f} | {totals["candidate"]["wall"]["median_ns"]:.1f} | {gains["wall"]["median"]:.3f}% |
| Wall mean | {totals["installed"]["wall"]["mean_ns"]:.1f} | {totals["candidate"]["wall"]["mean_ns"]:.1f} | {gains["wall"]["mean"]:.3f}% |
| CPU median | {totals["installed"]["cpu"]["median_ns"]:.1f} | {totals["candidate"]["cpu"]["median_ns"]:.1f} | {gains["cpu"]["median"]:.3f}% |
| CPU mean | {totals["installed"]["cpu"]["mean_ns"]:.1f} | {totals["candidate"]["cpu"]["mean_ns"]:.1f} | {gains["cpu"]["mean"]:.3f}% |

`statistics.json` includes each batch and combined P95/max/stdev. Six
`formal-{{installed,candidate}}-{{0,1,2}}.json` files are the sole formal evidence.

## Handoff

`promotion.patch` is minimal apply_patch format, bound by `patch-validation.json`.
`source-manifest.json` binds archive, actual expanded mapping, compiler
dependency closure/snapshots, equal root-normalized flags, modules and harness.
`proof-manifest.json` binds raw files, receipts, bytes and proof sources.
All work is lane-local; parent independently verifies and applies.

Limitations: generated KAT parity rather than official vectors; short-call timing
with 1us CPU resolution; frozen runner source predates this baseline but uses
the inspected real KEM interfaces. Existing feature admission is candidate-global
FEAT_SHA3; no new AES/PMULL instructions or admission requirements.
"""
(L/"RESULT.md").write_text(report)
proof = {}
for p in L.rglob("*"):
    if not p.is_file() or p.name in ("proof-manifest.json","finish.log","finish.exit.json"):
        continue
    rel = p.relative_to(L)
    # Full isolated archives and build trees are retained; hash their relevant closure, not unrelated candidates.
    if rel.parts[0] in ("installed","candidate") and not (
        str(rel).endswith("build/kem-09.build.json") or
        str(rel).endswith("build/kem-09.build.log") or
        "/build/modules/kem-09/" in str(rel) or
        "/build/sources/" in str(rel)):
        continue
    proof[str(rel)] = {"sha256":sha(p),"bytes":p.stat().st_size}
write("proof-manifest.json", {"baseline_head":HEAD,"status":status,"files":proof,
      "note":"Self manifest and in-flight finish.log/finish.exit.json excluded from fixed proof; finish execution receipt is retained separately."})
print(status)
print(json.dumps(gains,indent=2))
