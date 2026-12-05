import hashlib
import json
from pathlib import Path
import statistics

L=Path(__file__).resolve().parent
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
r=json.loads((L/"result.json").read_text())
p=json.loads((L/"proof-manifest.json").read_text())
assert sha(L/"proof-manifest.json")==r["proof_manifest"]["sha256"]
assert sha(L/"promotion.patch")==r["promotion_patch"]["sha256"]
for name,digest in p["artifact_hashes"].items():
    assert sha(L/name)==digest,name
for group in ("harness_sources","validation_sources"):
    for name,digest in p[group].items():assert sha(L/name)==digest,name
for side in ("installed","candidate"):
    for name,digest in p["sources"][side].items():
        assert sha(L/side/"project"/name)==digest,name
    for original,digest in p["dependencies"][side].items():
        assert sha(L/"dependency-snapshot"/original.lstrip("/"))==digest,original
    lib=p["libraries"][side]
    assert sha(L/lib["lane_path"])==lib["sha256"]
    assert sha(L/side/"audit-build/modules/kem-08/lib/libBW_KEM_C128.so")==lib["audit_build_sha256"]
    for key,label in (("measurements","wall"),("cpu_measurements","cpu")):
        samples=[]
        for batch in range(3):
            name=f"formal-{side}-{batch}"
            d=json.loads((L/(name+".json")).read_text())
            assert json.loads((L/(name+".exit.json")).read_text())["exit"]==0
            command=json.loads((L/(name+".command.json")).read_text())
            assert command["argv"][2]==str(L/lib["lane_path"])
            assert command["argv"][0]==str(L/"timing-runner")
            samples.extend(sum(row.values()) for row in d[key])
        assert len(samples)==90
        assert statistics.mean(samples)==r["summary"][label][side]["mean_ns"]
        assert statistics.median(samples)==r["summary"][label][side]["median_ns"]
for entry in p["formal_raw"]:
    assert sha(L/entry["path"])==entry["sha256"]
assert sha(L/"timing-runner")==p["runner"]["sha256"]
mapping="vendor/ngcc-opt-aarch64/kem-08/implementation.json"
ntt="vendor/ngcc-opt-aarch64/kem-08/glue/BW_KEM_C128/ntt.c"
lines=(L/"promotion.patch").read_text().splitlines()
assert lines[0]=="*** Begin Patch" and lines[-1]=="*** End Patch"
assert lines[1]=="*** Update File: "+mapping
stop=lines.index("*** Add File: "+ntt)
hunk=lines[3:stop]
old=[line[1:] for line in hunk if line[0] in " -"]
new=[line[1:] for line in hunk if line[0] in " +"]
base=(L/"installed/project"/mapping).read_text()
assert base.count("\n".join(old)+"\n")==1
updated=base.replace("\n".join(old)+"\n","\n".join(new)+"\n")
assert updated==(L/"candidate/project"/mapping).read_text()
added="\n".join(line[1:] for line in lines[stop+1:-1])+"\n"
assert added==(L/"candidate/project"/ntt).read_text()
assert not (L/"installed/project"/ntt).exists()
record={"status":"PASS","artifact_hashes":len(p["artifact_hashes"]),
        "harness_source_files":len(p["harness_sources"]),"formal_raw_files":6,
        "patch_reproduces_exact_candidate_two_files":True,
        "result_sha256":sha(L/"result.json"),"manifest_sha256":sha(L/"proof-manifest.json"),
        "patch_sha256":sha(L/"promotion.patch"),
        "no_correctness_or_timing_test_rerun":True}
(L/"verification.json").write_text(json.dumps(record,indent=2)+"\n")
print(json.dumps(record,indent=2),flush=True)
