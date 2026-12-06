"""Attach untouched prior raw measurements to a replacement evidence package."""
import json
from pathlib import Path
import sys
from next_pair import R,paths,sha,save
name=sys.argv[1]
identity,parameter,lane=paths(name)
dest=R/"benchmarks/ngcc-opt-aarch64/evidence"/parameter.lower()
publication=json.loads((dest/"publication.json").read_text())
rows=publication["replaced_rows"]
old=next(r for r in rows if r["operation"]=="end_to_end")
cache=Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization")
paths_to_check=list((cache/"repo-compat/qualified-all").glob("*/results.json"))
paths_to_check+=list((cache/"repo-compat").glob("qualified-kem-*/results.json"))
stable=cache/"qualification-stable/paired/results.json"
if stable.exists(): paths_to_check.append(stable)
files={}
for p in paths_to_check:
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
