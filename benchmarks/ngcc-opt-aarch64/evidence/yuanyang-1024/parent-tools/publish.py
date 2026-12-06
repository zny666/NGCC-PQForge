"""Publish four independently rebuilt candidates and their complete evidence."""
import csv
import io
import json
from pathlib import Path
import re
import sys
H=Path(__file__).resolve().parent
R=Path("/Users/bytedance/dev/PQForge")
C=Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume")
sys.path.insert(0,str(H.parent/"breadth-r04"))
from publish import Archive, encode, digest, sha, archivable, nonbinary
TABLE=R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
CASES=(
    ("yuanyang1024","kem-40","yuanyang-1024","YuanYang.KEM","kem","yuanyang1024-breadth-r08","yuanyang-1024"),
    ("vedak1024","hash-27","Vedak-1024","Vedak","hash","vedak1024-breadth-r09","vedak-1024"),
    ("thunder1024","hash-33","Thunder-1024","Thunder","hash","thunder1024-breadth-r10","thunder-1024"),
    ("bit512","sign-02","BiT-512","BiT","sign","bit512-breadth-r11","bit-512"),
)
def load(p): return json.loads(Path(p).read_text())
def identity(r): return tuple(r[k] for k in ("candidate_id","parameter","backend","api","operation"))
def bindings(archive,lane,value):
    if isinstance(value,dict):
        if value.get("sha256") and value.get("path"):
            archive.bound(lane,value["path"],value["sha256"])
        if value.get("sha256") and value.get("snapshot"):
            archive.bound(lane,value["snapshot"],value["sha256"])
        for v in value.values(): bindings(archive,lane,v)
    elif isinstance(value,list):
        for v in value: bindings(archive,lane,v)
before=TABLE.read_bytes()
reader=csv.DictReader(io.StringIO(before.decode()))
fields=reader.fieldnames
old=list(reader)
old_ids={identity(r) for r in old}
assert len(old)==len(old_ids)
prepared=[]
for name,identity_id,parameter,algorithm,category,dirname,folder in CASES:
    lane=C/dirname
    sealed=lane/"sealed" if name=="bit512" else lane
    parent=load(H/(name+"-parent-review.json"))
    result=load(sealed/"result.json")
    assert parent["decision"]==result.get("decision",result.get("status"))=="PROMOTE"
    assert sha(sealed/"result.json")==parent["result_sha256"]
    assert all(parent[k]=="PASS" for k in ("parent_source_gate","parent_evidence_gate","parent_correctness_gate","parent_timing_gate"))
    out=H/(name+"-parent-build")
    verified=load(out/"verified.json")
    assert verified==parent["parent_verification"] and verified["status"]=="PASS"
    assert all(verified[k] for k in ("source_inputs_equal_accepted","normal_flags_equal","exports_equal","undefined_symbols_equal","native_dependencies_equal"))
    assert load(out/"build-exit.json")["exit"]==0
    accepted=load(Path(parent["accepted_build_path"]))
    rebuilt=load(Path(verified["build_receipt"]["path"]))
    assert rebuilt["inputs_sha256"]==accepted["inputs_sha256"]==parent["accepted_overlay_sha256"]
    inputs={}
    for rel,d in parent["patch_outputs_sha256"].items():
        assert rel.startswith("vendor/ngcc-opt-aarch64/"+identity_id+"/")
        data=(Path(accepted["source_snapshot"])/rel).read_bytes()
        assert digest(data)==d
        frozen=lane/"installed/project"/rel
        if frozen.exists(): assert (R/rel).read_bytes()==frozen.read_bytes()
        else: assert not (R/rel).exists()
        inputs[rel]=data
    for rel,d in accepted["inputs_sha256"].items():
        if rel not in inputs: assert sha(R/rel)==d
    archive=Archive()
    proof=load(sealed/"proof-manifest.json")
    for rel,d in proof.get("files",proof.get("artifact_hashes",{})).items():
        archive.bound(sealed,rel,d)
    for rel,d in proof.get("cache_binary_identities",{}).items():
        archive.bound(lane,rel,d)
    final=load(sealed/"FINAL-BINDING.json")
    for rel,d in final.get("files",final.get("artifacts",{})).items():
        archive.bound(sealed,rel,d)
    if (lane/"source-manifest.json").exists():
        source=load(lane/"source-manifest.json")
        bindings(archive,lane,source)
        for rel,value in source.get("files",{}).items():
            if isinstance(value,str): archive.bound(lane,rel,value)
    for rel,d in parent["raw_sha256"].items():
        archive.copy(Path(rel),"raw/"+Path(rel).name,d)
    for rel,d in accepted["inputs_sha256"].items():
        archive.copy(Path(accepted["source_snapshot"])/rel,"accepted-source/"+rel,d)
    for side,lib in parent["libraries"].items(): archive.bound(lane,lib["path"],lib["sha256"])
    archive.bound(lane,str(lane/"timing-runner"),sha(lane/"timing-runner"))
    for p in lane.iterdir():
        if p.is_file() and archivable(p) and nonbinary(p):
            archive.copy(p,"campaign/"+p.name)
    katfolder="complete-kat" if name=="thunder1024" else "kat"
    kats=sorted((lane/(katfolder+"-installed")).glob("KAT_*.txt"))
    assert kats
    for a in kats:
        b=lane/(katfolder+"-candidate")/a.name
        assert a.read_bytes()==b.read_bytes()
        for side,p in (("installed",a),("candidate",b)):
            archive.copy(p,"generated-kat/"+side+"/"+p.name)
    for directory in ("timing-source","runner-provenance"):
        if (lane/directory).is_dir(): archive.tree(lane/directory,"campaign/"+directory,full=True)
    archive.copy(Path(parent["accepted_build_path"]),"accepted-build.json")
    archive.copy(Path(verified["build_receipt"]["path"]),"parent/build.json",verified["build_receipt"]["sha256"])
    for p in out.iterdir():
        if p.is_file() and nonbinary(p) and archivable(p): archive.copy(p,"parent/"+p.name)
    archive.copy(H/(name+"-parent-review.json"),"parent-review.json")
    for p in H.glob("*.py"): archive.copy(p,"parent-tools/"+p.name)
    rows=[]
    operations={"kem":("keygen","encaps","decaps"),"sign":("keygen","sign","verify"),"hash":("hash",)}[category]
    for op in (*operations,"end_to_end"):
        stat=parent["statistics"]["wall"]["candidate"][op]
        assert stat["samples"]==90
        row=dict.fromkeys(fields,"")
        row.update(category=category,candidate_id=identity_id,algorithm=algorithm,parameter=parameter,
            backend="AArch64_Assembly",api="reference",operation=op,samples="90")
        for key in ("mean_us","median_us","p95_us","stdev_us","min_us","max_us"): row[key]=f"{stat[key]:.6f}"
        assert identity(row) not in old_ids
        rows.append(row)
    wall=parent["statistics"]["wall"]["e2e_reduction_percent"]
    cpu=parent["statistics"]["cpu"]["e2e_reduction_percent"]
    archive.files["README.md"]=(f"# {parameter} AArch64 优化证据\n\n"
        f"完整 API 耗时：均值降低 {wall['mean']:.6f}%，中位数降低 {wall['median']:.6f}%；"
        f"CPU 均值降低 {cpu['mean']:.6f}%，中位数降低 {cpu['median']:.6f}%。每侧 30×3，共90样本。\n\n"
        "源码、完整输出、原始样本和编译选项已绑定；独立普通 O2 重建、整数模型、接口输出与导出符号检查通过。\n\n"
        "[独立验收](parent-review.json) · [普通重建核验](parent/verified.json) · "
        "[完整接口与整数模型记录](parent/integer-api.json) · [原始样本](raw/) · [生成KAT](generated-kat/)\n\n"
        "完整验证范围和限制见 parent-review.json 与 campaign/RESULT.md；二进制身份保留于原始缓存，源文件及测量文本随本目录保存。\n").encode()
    publication={"candidate_id":identity_id,"parameter":parameter,"decision":"PROMOTE",
        "rows":rows,"statistics":parent["statistics"],"sealed_result_sha256":parent["result_sha256"],
        "accepted_source_inputs_sha256":accepted["inputs_sha256"],"parent_source_inputs_sha256":rebuilt["inputs_sha256"],
        "cache_only_identities":archive.cache_only,"full_cache_proof":str(lane),"parent_verification":verified,
        "source_table_sha256":digest(before),"preserved_rows":len(old)}
    assert not (TABLE.parent/"evidence"/folder).exists()
    prepared.append((folder,archive,publication,inputs))
newrows=[r for _,_,p,_ in prepared for r in p["rows"]]
assert len(newrows)==12 and len({identity(r) for r in newrows})==12
stream=io.StringIO(newline="")
csv.DictWriter(stream,fieldnames=fields,lineterminator="\n").writerows(newrows)
after=before+stream.getvalue().encode()
index=TABLE.parent/"README.md"
index_before=index.read_text()
total=old+newrows
counts=(len({r["candidate_id"] for r in total}),len({(r["candidate_id"],r["parameter"]) for r in total}),len(total))
updated,n=re.subn(r"当前包含 \d+ 个候选、\d+ 个参数、\d+ 行操作统计。",
                 f"当前包含 {counts[0]} 个候选、{counts[1]} 个参数、{counts[2]} 行操作统计。",index_before)
assert n==1 and TABLE.read_bytes()==before
for folder,archive,publication,inputs in prepared:
    publication["published_table_sha256"]=digest(after)
    archive.files["publication.json"]=encode(publication)
    archive.files["artifact-origins.json"]=encode(archive.origins)
    archive.files["manifest.json"]=encode({r:digest(v) for r,v in archive.files.items()})
    for rel,data in archive.files.items():
        p=TABLE.parent/"evidence"/folder/rel
        p.parent.mkdir(parents=True,exist_ok=True)
        with p.open("xb") as f: f.write(data)
    for rel,data in inputs.items():
        p=R/rel; p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(data)
TABLE.write_bytes(after)
index.write_text(updated+"\n\n"+"\n\n".join(f"[{p['parameter']} 优化证据](evidence/{folder}/README.md)。" for folder,_,p,_ in prepared)+"\n")
for folder,archive,publication,inputs in prepared:
    root=TABLE.parent/"evidence"/folder
    for rel,d in load(root/"manifest.json").items(): assert sha(root/rel)==d
    for rel,data in inputs.items(): assert (R/rel).read_bytes()==data
assert TABLE.read_bytes().startswith(before) and len(list(csv.DictReader(TABLE.open())))==counts[2]
receipt={"status":"PASS","added_rows":12,"total_rows":counts[2],"parameters":counts[1],
    "existing_rows_preserved":True,"publication_table_sha256":digest(after),
    "evidence_files":{f:len(a.files) for f,a,_,_ in prepared},"committed":False,"pushed":False}
(H/"publication-review.json").write_bytes(encode(receipt))
print(json.dumps(receipt))
