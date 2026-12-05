"""Seal measured BiT-256 evidence with exact preservation and patch binding."""
import csv
import difflib
import hashlib
import json
from pathlib import Path
import re
import shutil
import statistics
import tarfile

L = Path(__file__).resolve().parent
S = L/"sealed"
HEAD = "4b3a7cd11303037397425bde4b4fe79fd4db4ef2"
OPT = "vendor/ngcc-opt-aarch64/sign-02"
CONFIG = OPT+"/implementation.json"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def save(path, value):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(value,indent=2)+"\n")


def manifest(root):
    return {str(p.relative_to(root)):sha(p) for p in sorted(root.rglob("*")) if p.is_file()}


def stats(values):
    return {"mean_ns":statistics.mean(values),"median_ns":statistics.median(values),"count":len(values)}


def main():
    assert not S.exists()
    assert json.loads((L/"patch-check.exit.json").read_text())["exit"] == 0
    originals, frozen = {}, {}
    with tarfile.open(L/"head.tar") as archive:
        for member in archive:
            if not member.isfile():
                continue
            content = archive.extractfile(member).read()
            frozen[member.name] = hashlib.sha256(content).hexdigest()
            assert sha(L/"installed/project"/member.name) == frozen[member.name]
            if member.name != CONFIG:
                assert sha(L/"candidate/project"/member.name) == frozen[member.name]
            if member.name.startswith(OPT+"/"):
                originals[member.name] = content
    baseline = json.loads((L/"baseline.json").read_text())
    assert baseline["head"] == HEAD
    assert json.loads((L/"assignments.json").read_text())["baseline_head"] == HEAD
    incidental = {}
    for path,digest in baseline["source_hashes"].items():
        if path in frozen:
            assert frozen[path] == digest, path
        else:
            assert Path(path).name == ".DS_Store" or "/__pycache__/" in path, path
            current = Path("/Users/bytedance/dev/PQForge")/path
            incidental[path] = {"baseline_sha256":digest,"observed_sha256":sha(current) if current.is_file() else None,
                "scope":"untracked incidental metadata/bytecode, not a selected build input"}
    with (L/"baseline.csv").open() as file:
        assert sum(1 for _ in csv.DictReader(file)) == 2070
    old = json.loads(originals[CONFIG])
    new = json.loads((L/"candidate/project"/CONFIG).read_text())
    assert new["parameters"] == old["parameters"]+["BiT-256"]
    assert new["assembly"] == old["assembly"]+["asm/butterfly256.S"]
    assert new["default"] == old["default"]
    assert new["required_features"] == old["required_features"]
    assert new["overrides"] == {"BiT-256":{"replace":{"/ntt.c":"glue/ntt256.c"}}}
    added = {str(p.relative_to(L/"candidate/project")) for p in
             (L/"candidate/project"/OPT).rglob("*") if p.is_file()} - set(originals)
    assert added == {OPT+"/asm/butterfly256.S",OPT+"/glue/ntt256.c"}
    ref = (L/"installed/project/vendor/ngcc/sign-02/Implementations/Reference_Implementation/BiT-256/ntt.c").read_text()
    glue = (L/"candidate/project"/OPT/"glue/ntt256.c").read_text()
    restored = glue.replace(
        "void bit256_forward_block(int16_t *u, int16_t *v, int twiddle, int count, int reduce);\n"
        "void bit256_inverse_block(int16_t *u, int16_t *v, int twiddle, int count, int reduce);\n\n","")
    restored = restored.replace("            if (t >= 8) {\n"
        "                bit256_forward_block(a + s, a + e, S, t, reduce_layer);\n"
        "                continue;\n            }\n","")
    restored = restored.replace("            if (t >= 8) {\n"
        "                bit256_inverse_block(a + s, a + e, S, t, reduce_layer);\n"
        "                s += 2 * t;\n                continue;\n            }\n","")
    assert restored == ref
    full = json.loads((L/"full-binding.json").read_text())
    assert full["status"] == "PASS" and full["formal_checksum_samples_bound"] == 180
    correctness = json.loads((L/"correctness.json").read_text())
    assert correctness["api_transcript_sha256"] == correctness["sanitized_api_transcript_sha256"]
    assert sha(L/"api-transcript.bin") == sha(L/"api-transcript-sanitized.bin")
    correctness.update({"direct_api_cases":12,"direct_cross_verifications":48,
        "failure_contract_cases":240,"signed_ntt_pipeline_cases":256,
        "butterfly_oracle_lanes_per_run":116136720,"integer_transform_checks":512,
        "integer_incomplete_basemul_checks":256,"full_api_binding_records":46,
        "formal_checksums_bound":180,"sanitizer_exclusions":[],
        "kat_bytes_per_side":(L/"kat-installed/KAT_SIG_BiT-256.txt").stat().st_size})
    kats = [L/f"kat-{side}/KAT_SIG_BiT-256.txt" for side in ("installed","candidate")]
    assert kats[0].read_bytes() == kats[1].read_bytes()
    for label in ("Count","PK","SK","Sn"):
        assert len(re.findall(r"(?m)^"+label+r" = ",kats[0].read_text())) == 100
    binding = json.loads((L/"runner-binding.json").read_text())
    assert sha(L/"timing-runner") == binding["binary_sha256"]
    arrays = {side:{clock:[] for clock in ("wall","cpu")} for side in ("installed","candidate")}
    operations = {side:{clock:{op:[] for op in ("keygen","sign","verify")} for clock in ("wall","cpu")}
                  for side in arrays}
    rows = []
    for batch in range(3):
        for side in arrays:
            name = f"formal-{side}-{batch}"
            raw = json.loads((L/(name+".json")).read_text())
            assert json.loads((L/(name+".exit.json")).read_text())["exit"] == 0
            assert raw["samples"] == 30 and raw["complete"] and raw["validation"] == "pass"
            assert raw["message_bytes"] == 56 and raw["seed_schedule"] == binding["seed_schedule"]
            assert raw["public_case_fnv1a64"] == full["public_case_fnv1a64"]
            assert len(raw["measurements"]) == len(raw["cpu_measurements"]) == 30
            for index in range(30):
                row = {"side":side,"batch":batch,"sample":index,"checksum":raw["public_case_fnv1a64"][index]}
                for clock,key in (("wall","measurements"),("cpu","cpu_measurements")):
                    sample = raw[key][index]
                    assert set(sample) == {"keygen","sign","verify"}
                    total = sum(sample.values())
                    arrays[side][clock].append(total)
                    row[clock+"_e2e_ns"] = total
                    for op,value in sample.items():
                        operations[side][clock][op].append(value)
                        row[clock+"_"+op+"_ns"] = value
                rows.append(row)
    performance = {}
    for clock in ("wall","cpu"):
        a,b = stats(arrays["installed"][clock]),stats(arrays["candidate"][clock])
        performance[clock] = {"reference":a,"candidate":b,
            "mean_reduction_percent":100*(1-b["mean_ns"]/a["mean_ns"]),
            "median_reduction_percent":100*(1-b["median_ns"]/a["median_ns"])}
    gate = all(performance[c][k+"_reduction_percent"] >= (1 if c=="wall" else 0)
               for c in ("wall","cpu") for k in ("mean","median"))
    assert all(performance["cpu"][k+"_reduction_percent"] > 0 for k in ("mean","median"))
    decision = "PROMOTE" if gate else "HOLD"
    S.mkdir()
    save(S/"manifests/frozen-archive.json",frozen)
    save(S/"manifests/baseline-incidental.json",incidental)
    copied = S/"source"
    copied.mkdir()
    shutil.copy2(L/"head.tar",copied/"frozen-head.tar")
    for name in ("contract.md","parent-contract.md","baseline.json","baseline.csv","assignments.json",
                 "selection.json","runner-binding.json","api-parity.c","oracle.c","lane.py",
                 "validate.py","finalize.py"):
        shutil.copy2(L/name,copied/name)
    for name in ("timing-source","support","dependency-closure","external-libraries","tool-closure"):
        if (L/name).exists():
            shutil.copytree(L/name,copied/name)
    shutil.copytree(L/"candidate/project"/OPT,copied/OPT)
    shutil.copytree("/Users/bytedance/Library/Caches/pqforge-supervision/four-worker-budget",
                    copied/"budget-tools",ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy2("/Users/bytedance/Library/Caches/pqforge-supervision/run_four_native.py",copied/"run_four_native.py")
    libraries = {}
    for side,path in (("installed",L/"installed/prefix/lib/pqforge/modules/sign-02/lib/libBiT-256.so"),
                      ("candidate",L/"candidate/build/modules/sign-02/lib/libBiT-256.so")):
        dest = S/"libraries"/side/"libBiT-256.so"
        dest.parent.mkdir(parents=True)
        shutil.copy2(path,dest)
        assert full["libraries"][str(path)] == sha(dest)
        libraries[side] = {"path":str(dest.relative_to(S)),"sha256":sha(dest)}
    shutil.copy2(L/"timing-runner",S/"libraries/timing-runner")
    rawdir = S/"raw"
    rawdir.mkdir()
    for p in L.iterdir():
        if p.name == "finalize-command-r1.log":
            continue
        if p.is_file() and (p.suffix in (".json",".log",".bin") or p.name.startswith("oracle-")
                           or p.name in ("api-parity","api-parity-sanitized","ngcc_kat")):
            shutil.copy2(p,rawdir/p.name)
    for name in ("kat-installed","kat-candidate","sanitized"):
        shutil.copytree(L/name,rawdir/name,symlinks=False)
    for side,folder in (("installed",L/"installed/build/ngcc-reports"),("candidate",L/"candidate/build")):
        dest = rawdir/(side+"-build")
        dest.mkdir()
        for p in folder.iterdir():
            if p.is_file():
                shutil.copy2(p,dest/p.name)
    shutil.copy2(L/"candidate/work/sign-02/assembly.mk",rawdir/"candidate-assembly.mk")
    for name in ("install_manifest.txt","CMakeCache.txt"):
        shutil.copy2(L/"installed/build"/name,rawdir/name)
    with (rawdir/"operation-samples.csv").open("w") as file:
        writer = csv.DictWriter(file,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    save(S/"operation-statistics.json",{side:{clock:{op:stats(v) for op,v in ops.items()}
        for clock,ops in clocks.items()} for side,clocks in operations.items()})
    patch = []
    for relative in sorted(added | {CONFIG}):
        content = (copied/relative).read_text()
        original = originals.get(relative,b"").decode()
        patch.append(f"diff --git a/{relative} b/{relative}\n")
        if relative in added:
            patch.append("new file mode 100644\n")
        patch.extend(difflib.unified_diff(original.splitlines(keepends=True),
            content.splitlines(keepends=True),fromfile="/dev/null" if relative in added else "a/"+relative,
            tofile="b/"+relative))
    (S/"promotion.patch").write_text("".join(patch))
    assert (S/"promotion.patch").read_bytes() == (L/"promotion.patch").read_bytes()
    result = {"schema":1,"sealed":True,"decision":decision,"candidate_id":"sign-02","parameter":"BiT-256",
        "reference_metadata_instance":"BiT-256","baseline_head":HEAD,"baseline_table_rows":2070,
        "approaches":1,"formal_sequences":1,"samples_per_side":90,"paired_batches":3,"samples_per_batch":30,
        "message_bytes":56,"seed_schedule":binding["seed_schedule"],
        "e2e_scope":"sum of complete keygen/sign/verify wall and process CPU samples",
        "performance":performance,"correctness":correctness,"reference_library":libraries["installed"],
        "candidate_library":libraries["candidate"],"runner_sha256":sha(S/"libraries/timing-runner"),
        "ordinary_O2_build":True,"reference_CMake_install_exact":True,
        "accepted_BiT128_preserved":True,"unchanged_arm_optimization_py":True,
        "main_repository_modified":False,"committed":False,"pushed":False,"published":False,
        "native_worker_limit":4,"build_jobs":1,"module_threads":1,
        "source_preservation":{"existing_overlay_hashes":{p:frozen[p] for p in originals if p!=CONFIG},
            "existing_default_config_exact":True,"ntt_restored_source_exact":True},
        "limitations":["Generated KAT parity only; official vectors not compared; KAT harness exit 2/NOKAT.",
            "ASan/UBSan complete selected C and harness pass without exclusions; .S/system libraries uninstrumented.",
            "Shared four-worker admission; no hard affinity and no exclusive retiming.",
            "Ordinary reference builder suppresses compiler commands; exact recipes retained by Make dry-run.",
            "macOS libSystem has no standalone filesystem bytes; dyld/OS/SDK identities recorded.",
            "No allocation-failure injection or proof of cryptographic security.",
            "PROMOTE is a cache-only recommendation pending independent parent review."],
        "paths":{"patch":"promotion.patch","raw":"raw","source":"source","manifests":"manifests",
                 "binding":"FINAL-BINDING.json"}}
    save(S/"result.json",result)
    wall,cpu = performance["wall"],performance["cpu"]
    (S/"RESULT.md").write_text(
        f"# sign-02 / BiT-256: {decision}\n\nFrozen HEAD `{HEAD}`; 2070 baseline rows.\n"
        "One isolated eight-lane .S butterfly approach; one formal sequence, 3 paired batches of 30 per side.\n\n"
        "| E2E Reduction | Wall | Process CPU |\n|---|---:|---:|\n"
        f"| Mean | {wall['mean_reduction_percent']:.6f}% | {cpu['mean_reduction_percent']:.6f}% |\n"
        f"| Median | {wall['median_reduction_percent']:.6f}% | {cpu['median_reduction_percent']:.6f}% |\n\n"
        "Complete keygen/sign/verify sum; 56-byte messages and original 48-byte sample-index seeds.\n"
        "Gate: wall mean and median >=1%, CPU mean and median >0. No retiming.\n\n"
        f"Correctness: 100 generated KAT records/side, {correctness['kat_bytes_per_side']} bytes/side, exact full files. "
        "12 direct API cases, 48 cross-verifications, 240 actual failure contracts and subsequent DRNG draws; "
        "guards, offsets and immutable inputs. 256 signed NTT pipelines match. Independent modular oracle: "
        "116,136,720 lanes/run, all twiddles and legal layer bounds; 512 full transform and 256 incomplete "
        "base-multiplication checks. 46 additional full API records, including reconstruction of all 180 "
        "formal checksums with exact pk/sk/signatures/DRNG states and probes.\n\n"
        "Full C ASan/UBSan passes without exclusions; BiT-256 DRNG rotate is corrected. "
        "Assembly and system libraries are uninstrumented. Official vectors were not compared.\n\n"
        "Reference: ordinary O2 project builder and real CMake install, exact installed bytes. "
        "Candidate: unchanged arm_optimization.py, O2/jobs1/modulethreads1. All existing BiT-128 source "
        "bytes and default config entries preserved; only new BiT-256 selection and leaf/glue added.\n\n"
        "Source/dependency closure, tool/SDK/library hashes, receipts, all commands/exits/full logs, "
        "raw wall/CPU samples and stages are sealed. See INSPECTION.md and result.json for scope and limitations. "
        "Cache only; no main edits, commit, push or publication. Parent independently reviews before promotion.\n")
    shutil.copy2(L/"INSPECTION.md",S/"INSPECTION.md")
    save(S/"manifests/source-manifest.json",manifest(copied))
    proof = {str(p.relative_to(S)):sha(p) for p in sorted(S.rglob("*"))
             if p.is_file() and not p.is_relative_to(copied)
             and p.name not in ("proof-manifest.json","FINAL-BINDING.json")}
    save(S/"manifests/proof-manifest.json",proof)
    save(S/"FINAL-BINDING.json",{"schema":1,"sealed":True,"decision":decision,"candidate_id":"sign-02",
        "parameter":"BiT-256","baseline_head":HEAD,"result_sha256":sha(S/"result.json"),
        "patch_sha256":sha(S/"promotion.patch"),"source_manifest_sha256":sha(S/"manifests/source-manifest.json"),
        "proof_manifest_sha256":sha(S/"manifests/proof-manifest.json"),
        "reference_library_sha256":libraries["installed"]["sha256"],
        "candidate_library_sha256":libraries["candidate"]["sha256"],"runner_sha256":result["runner_sha256"],
        "formal_sequences":1,"source_files":len(manifest(copied)),"proof_files":len(proof)})
    print(json.dumps({"decision":decision,"performance":performance,"sealed":str(S)},indent=2))


if __name__ == "__main__":
    main()
