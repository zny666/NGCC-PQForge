"""Attach untouched prior raw measurements to a replacement evidence package."""
import json
import csv
import statistics
from pathlib import Path
import sys
from next_pair import R,paths,sha,save,evidence_folder
name=sys.argv[1]
identity,parameter,lane=paths(name)
dest=R/"benchmarks/ngcc-opt-aarch64/evidence"/evidence_folder(name)
publication=json.loads((dest/"publication.json").read_text())
rows=publication["replaced_rows"]
old=next(r for r in rows if r["operation"]=="end_to_end")
cache=Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization")
paths_to_check=list((cache/"repo-compat/qualified-all").glob("*/results.json"))
paths_to_check+=list((cache/"repo-compat").glob("qualified-kem-*/results.json"))
stable=cache/"qualification-stable/paired/results.json"
if stable.exists(): paths_to_check.append(stable)
files={}
if name in ("resolved160s","resolved256s"):
    from next_resolved_s_prior_collect import collect
    files=collect(rows,lane)
for prior in (dest.parent).glob("*/publication.json"):
    if files: break
    if prior.parent==dest: continue
    data=json.loads(prior.read_text())
    if (data.get("candidate_id"),data.get("parameter"))!=(identity,parameter): continue
    stat=data["statistics"]["wall"]["candidate"]["end_to_end"]
    if not all(abs(float(old[k+"_us"])-stat[k+"_us"])<1.1e-6 for k in ("mean","median")): continue
    manifest=json.loads((prior.parent/"manifest.json").read_text())
    for rel in ("publication.json","parent-review.json"):
        q=prior.parent/rel
        assert sha(q)==manifest[rel]
        files["previous/prior-publication/"+rel]=q.read_bytes()
    for q in sorted((prior.parent/"raw").glob("*.json")):
        assert sha(q)==manifest[str(q.relative_to(prior.parent))]
        files["previous/raw/"+q.name]=q.read_bytes()
    raw_names=[p for p in files if p.startswith("previous/raw/")]
    assert len(raw_names) in (6,9)
    if len(raw_names)==9:
        assert len([p for p in raw_names if "/formal-" in p])==6
        assert len([p for p in raw_names if "/incremental-current-" in p])==3
    break
if not files and name=="cedrus512s":
    from next_cedrus_fors_prior import collect
    files=collect(old,lane/"installed/project")
selected=dest.parent/"selected-release"
if not files and (selected/"raw.csv").exists():
    raw_rows=list(csv.DictReader((selected/"raw.csv").open()))
    selected_rows=[r for r in raw_rows if (r["candidate_id"],r["parameter"])==(identity,parameter)]
    groups={side:[r for r in selected_rows if r["kind"]==side] for side in ("baseline","optimized")}
    if all(groups.values()):
        values=[float(r["end_to_end_ns"])/1000 for r in groups["optimized"]]
        stat={"mean":statistics.mean(values),"median":statistics.median(values)}
        if all(abs(float(old[k+"_us"])-stat[k])<1.1e-6 for k in ("mean","median")):
            assert all(len(g)==90 for g in groups.values())
            for batch in range(3):
                fingerprints=[{r["sample"]:r["public_case_fnv1a64"] for r in groups[side] if int(r["batch"])==batch} for side in groups]
                assert fingerprints[0]==fingerprints[1] and len(fingerprints[0])==30
            for filename in ("raw.csv","publication.json","report-receipt.json","manifest.json"):
                q=selected/filename
                files["previous/selected-release/"+filename]=q.read_bytes()
            files["previous/measurement-record.json"]=(json.dumps(dict(
                source=str(selected/"raw.csv"),source_sha256=sha(selected/"raw.csv"),
                candidate_id=identity,parameter=parameter,samples_per_side=90,
                current_mean_us=stat["mean"],current_median_us=stat["median"],
                all_public_fingerprints_paired=True,
                raw_file_preserved_entirely=True),indent=2)+"\n").encode()
for p in paths_to_check:
    if files: break
    data=json.loads(p.read_text())
    for record in data.get("results",[]):
        if (record.get("id"),record.get("parameter"))!=(identity,parameter): continue
        stats=next((s for s in record.get("summary",[]) if s.get("operation")=="end_to_end"),None)
        if not stats: continue
        if not all(abs(float(old[k+"_us"])-stats["optimized_wall_"+k+"_ns"]/1000)<1.1e-6 for k in ("mean","median")): continue
        files["previous/measurement-record.json"]=(json.dumps(dict(source=str(p),source_sha256=sha(p),record=record),indent=2)+"\n").encode()
        for i,raw in enumerate(record.get("records",[])):
            q=p.parent/raw["raw"]
            assert sha(q)==raw["sha256"]
            files[f"previous/raw/{i:02d}-{q.name}"]=q.read_bytes()
        break
    if files: break
assert files, (identity,parameter,"previous raw record not found")
manifest=json.loads((dest/"manifest.json").read_text())
origins=json.loads((dest/"artifact-origins.json").read_text())
import hashlib
for rel,data in files.items():
    p=dest/rel; p.parent.mkdir(parents=True,exist_ok=True)
    p.write_bytes(data)
    manifest[rel]=hashlib.sha256(data).hexdigest()
    origins[rel]=dict(sha256=manifest[rel],generated_by=str(Path(__file__).resolve()))
save(dest/"artifact-origins.json",origins)
manifest["artifact-origins.json"]=sha(dest/"artifact-origins.json")
save(dest/"manifest.json",manifest)
for rel,digest in manifest.items(): assert sha(dest/rel)==digest
print(json.dumps(dict(name=name,status="PASS",prior_files=len(files))),flush=True)
