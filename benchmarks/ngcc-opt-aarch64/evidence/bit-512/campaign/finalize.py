"""Seal the int32 BiT512 campaign without duplicating whole project trees."""
import csv
import hashlib
import json
from pathlib import Path
import shutil
import statistics

L=Path(__file__).resolve().parent
S=L/"sealed"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p): return json.loads(Path(p).read_text())
def save(p,v):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(v,indent=2)+"\n")
def main():
    assert not S.exists()
    head=load(L/"baseline.json")["head"]
    assert head=="f6ebdf430fa4c7bae48007a681d2409fcaf92ade"
    assert load(L/"patch-check.exit.json")["exit"]==0
    full=load(L/"full-binding.json")
    assert full["status"]=="PASS" and full["formal_checksum_samples_bound"]==180
    assert full["sizes"]=={"pk":5824,"sk":7488,"sig":7474}
    correct=load(L/"correctness.json")
    assert correct["api_transcript_sha256"]==correct["sanitized_api_transcript_sha256"]
    assert load(L/"sanitized-api-parity.exit.json")["exit"]==0
    assert all(load(L/(n+".exit.json"))["exit"]==0 for n in ("oracle-plain","oracle-asan-ubsan","api-parity","full-binding"))
    receipt=load(L/"candidate/build/sign-02.build.json")
    assert receipt["build_exit"]==0 and receipt["parameters"]==["BiT-512"]
    libraries={s:L/("installed/prefix/lib/pqforge/modules/sign-02/lib/libBiT-512.so"
                 if s=="installed" else "candidate/build/modules/sign-02/lib/libBiT-512.so")
               for s in ("installed","candidate")}
    for p in libraries.values(): assert full["libraries"][str(p)]==sha(p)
    assert load(L/"install-receipt.json")["sha256"]==sha(libraries["installed"])
    opt="vendor/ngcc-opt-aarch64/sign-02"
    old,new=L/"installed/project"/opt,L/"candidate/project"/opt
    before,after=load(old/"implementation.json"),load(new/"implementation.json")
    assert after["parameters"]==before["parameters"]+["BiT-512"]
    assert after["assembly"]==before["assembly"]+["asm/butterfly512.S"]
    retained=dict(after)
    retained["parameters"]=before["parameters"]
    retained["assembly"]=before["assembly"]
    retained["overrides"]={k:v for k,v in after["overrides"].items() if k!="BiT-512"}
    assert retained==before
    for p in old.rglob("*"):
        if p.is_file() and p.name!="implementation.json": assert sha(p)==sha(new/p.relative_to(old))
    source=L/"installed/project/vendor/ngcc/sign-02/Implementations/Reference_Implementation/BiT-512/ntt.c"
    glue=(new/"glue/ntt512.c").read_text()
    restored=glue.replace(
        "void bit512_forward_block(int32_t *u, int32_t *v, int root, int count);\n"
        "void bit512_inverse_block(int32_t *u, int32_t *v, int root, int count);\n\n","")
    restored=restored.replace("            if (t >= 8) {\n"
        "                bit512_forward_block(a + s, a + e, root, t);\n"
        "                continue;\n            }\n","")
    restored=restored.replace("            if (t >= 8) {\n"
        "                bit512_inverse_block(a + s, a + e, root, t);\n"
        "                s += 2 * t;\n                continue;\n            }\n","")
    assert restored==source.read_text()
    runner=load(L/"runner-binding.json")
    assert sha(L/"timing-runner")==runner["binary_sha256"]
    for rel,digest in runner["source"].items(): assert sha(L/"timing-source"/rel)==digest
    arrays={s:{c:{o:[] for o in ("keygen","sign","verify","end_to_end")} for c in ("wall","cpu")} for s in libraries}
    raw_hashes={}
    for s in libraries:
        for b in range(3):
            name=f"formal-{s}-{b}"
            assert load(L/(name+".exit.json"))["exit"]==0
            d=load(L/(name+".json"))
            assert d["validation"]=="pass" and d["complete"] and d["samples"]==30
            assert d["worker_threads"]==1 and d["message_bytes"]==56
            assert d["seed_schedule"]==runner["seed_schedule"]
            assert d["public_case_fnv1a64"]==full["public_case_fnv1a64"]
            raw_hashes[str(L/(name+".json"))]=sha(L/(name+".json"))
            for clock,key in (("wall","measurements"),("cpu","cpu_measurements")):
                assert len(d[key])==30
                for row in d[key]:
                    assert set(row)=={"keygen","sign","verify"} and min(row.values())>0
                    for op,v in row.items(): arrays[s][clock][op].append(v)
                    arrays[s][clock]["end_to_end"].append(sum(row.values()))
    stats={c:{s:{o:{"samples":len(v),"mean_ns":statistics.mean(v),"median_ns":statistics.median(v)}
                  for o,v in arrays[s][c].items()} for s in libraries} for c in ("wall","cpu")}
    gains={c:{k:100*(1-stats[c]["candidate"]["end_to_end"][k+"_ns"]/stats[c]["installed"]["end_to_end"][k+"_ns"])
              for k in ("mean","median")} for c in stats}
    decision="PROMOTE" if min(gains["wall"].values())>=1 and min(gains["cpu"].values())>0 else "HOLD"
    S.mkdir()
    files={}
    def copy(p,rel):
        target=S/rel; target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(p,target); assert sha(target)==sha(p)
        files[rel]=sha(target)
    for p in L.iterdir():
        if p.is_file() and p.suffix in (".py",".c",".json",".log",".patch",".md"):
            if p.name.startswith("finalize-command"): continue
            copy(p,"lane/"+p.name)
    for folder in ("timing-source","dependency-closure","tool-closure","kat-installed","kat-candidate"):
        for p in (L/folder).rglob("*"):
            if p.is_file(): copy(p,"lane/"+str(p.relative_to(L)))
    for rel,digest in receipt["inputs_sha256"].items():
        p=Path(receipt["source_snapshot"])/rel
        assert sha(p)==sha(L/"candidate/project"/rel)==digest
        copy(p,"accepted-source/"+rel)
    for rel,digest in load(L/"dependency-manifest.json").items():
        assert sha(rel)==digest
        # A content-addressed snapshot retains dependencies without a full tree.
        key="dependencies/"+digest
        if key not in files: copy(Path(rel),key)
    for side in libraries:
        copy(L/side/"build"/("ngcc-reports/build.json" if side=="installed" else "sign-02.build.json"),side+"-build.json")
        copy(L/side/"build"/("ngcc-reports/sign-02.build.log" if side=="installed" else "sign-02.build.log"),side+"-build.log")
    copy(L/"promotion.patch","promotion.patch")
    binary={str(p):sha(p) for p in (*libraries.values(),L/"timing-runner",L/"api-transcript.bin",L/"api-transcript-sanitized.bin")}
    with (L/"baseline.csv").open() as f: count=sum(1 for _ in csv.DictReader(f))
    result={"sealed":True,"decision":decision,"candidate_id":"sign-02","parameter":"BiT-512",
        "baseline_head":head,"baseline_rows":count,"formal_sequences":1,"samples_per_side":90,
        "statistics_ns":stats,"reduction_percent":gains,"correctness":correct,
        "independent_int32_checks":full["arithmetic"],"raw_sha256":raw_hashes,
        "libraries":{s:{"path":str(p),"sha256":sha(p)} for s,p in libraries.items()},
        "accepted_build_path":str(L/"candidate/build/sign-02.build.json"),
        "inputs_sha256":receipt["inputs_sha256"],"patch_outputs_sha256":{r:receipt["inputs_sha256"][r] for r in
            (opt+"/implementation.json",opt+"/asm/butterfly512.S",opt+"/glue/ntt512.c")},
        "limitations":["Generated KAT parity; official vectors not compared.",
            "Full selected C and API ASan/UBSan pass; assembly and system libraries uninstrumented.",
            "Independent parent rebuild required before promotion."]}
    save(S/"result.json",result)
    save(S/"proof-manifest.json",{"files":files,"cache_binary_identities":binary,"archive_sha256":sha(L/"head.tar")})
    (S/"RESULT.md").write_text(f"BiT-512: {decision}. 完整 API 耗时降低：均值 {gains['wall']['mean']:.6f}%，中位数 {gains['wall']['median']:.6f}%。每侧90样本，独立整数模型、100生成KAT、完整API与C ASan/UBSan通过。\\n")
    save(S/"FINAL-BINDING.json",{"decision":decision,"files":{n:sha(S/n) for n in ("result.json","proof-manifest.json","promotion.patch","RESULT.md")}})
    print(json.dumps({"decision":decision,"gains":gains,"proof_files":len(files)}))
if __name__=="__main__": main()
