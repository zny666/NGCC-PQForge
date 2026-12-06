"""Bind final source, all accepted rows, exact archive and staged Git bytes."""
import csv
import gzip
import hashlib
import json
import shutil
import subprocess
import sys
from next_pair import H,R,sha,save

EV=R/"benchmarks/ngcc-opt-aarch64/evidence"
D=EV/"rowpad-cohort"
PACKAGES=tuple(f"scloudplus-{n}-aes-packed10-rowpad" for n in (128,192))

def prepare():
    done=json.loads((H/"rowpad-report/completed.json").read_text())
    assert done["status"]=="PASS" and done["audit"]["errors"]==done["audit"]["unpaired"]==[]
    D.mkdir()
    for p in (H/"rowpad-report/aggregate-audit.py",H/"rowpad-report/completed.json",
              H/"next_focus_rowpad_report.py",H/"next_focus_rowpad_finalize.py",
              H/"next_focus_rowpad_roundhalf_archive.py",
              R.parent/"deliverables/pqforge-acceleration/audit.json"):
        shutil.copy2(p,D/p.name)
    # Capture completed packaging/archiving output after both commands finished.
    for name in ("pqforge-scloud-rowpad-publish.log","pqforge-rowpad-roundhalf-archive.log"):
        shutil.copy2("/tmp/"+name,D/name)
    releases={}
    for name in PACKAGES:
        p=EV/name
        pub=json.loads((p/"publication.json").read_text())
        w=pub["statistics"]["wall"]
        releases[name]=dict(manifest_sha256=sha(p/"manifest.json"),
            parameter=pub["parameter"],statistics=pub["statistics"],
            reductions_percent={m:100*(1-w["candidate"]["end_to_end"][m]/w["current"]["end_to_end"][m])
                                for m in ("mean_us","median_us")})
    save(D/"summary.json",dict(status="PASS",releases=releases,native_limit=4,
        excluded=["UVW","UVW-KEM"],aggregate_audit=done["audit"],
        final_table_sha256=sha(R/"benchmarks/ngcc-opt-aarch64/comparison.csv"),
        attempts_manifest_sha256=sha(EV/"rowpad-roundhalf-attempts/manifest.json")))
    (D/"README.md").write_text("""# Scloud+ 行尾初始化交付

| 参数 | 完整 KEM 均值下降 | 中位数下降 | 源码与完整证据 |
|---|---:|---:|---|
| AES-128 | 4.12% | 3.10% | [证据](../scloudplus-128-aes-packed10-rowpad/README.md) |
| AES-192 | 4.11% | 3.47% | [证据](../scloudplus-192-aes-packed10-rowpad/README.md) |

收益相对于此前接受实现。最终两参数配置采用新构建和新测量，
每侧 90 个样本、三批轮换、单线程，主表直接替换对应数据。
完整协议、作者 KAT、密钥与 RNG、内存、ABI、干净构建和实际主树验证通过。
源码、三轮原始样本、前序接受证据、真实编译依赖与 KAT 完整保留。
全量汇总覆盖 119 个候选、589 个参考参数，552 个参数有优化测量与配对证据。

[Scloud+ 选择与 COMPASS 未采用尝试](../rowpad-roundhalf-attempts/README.md)
保存全部原始样本和首次失败记录。UVW / UVW-KEM 没有进行新增测试。
summary.json 绑定正式发布、尝试归档、最终表与全量核验结果。
""")
    save(D/"manifest.json",{str(p.relative_to(D)):sha(p) for p in D.rglob("*")
                           if p.is_file() and p.name!="manifest.json"})
    print("ROWPAD FINAL SUMMARY PASS",flush=True)

def staged():
    sys.path.insert(0,str(R/"tools"))
    import verify_scloud_rowpad_evidence as verifier
    entries={}
    for line in subprocess.check_output(["git","ls-files","--stage","-z"],cwd=R).split(b"\0"):
        if not line:continue
        meta,path=line.split(b"\t",1);_,oid,stage=meta.split()
        assert stage==b"0";entries[path.decode()]=oid.decode()
    changed=subprocess.check_output(["git","diff","--cached","--name-only","-z"],cwd=R).split(b"\0")
    count=0
    for raw in changed:
        if not raw:continue
        rel=raw.decode();p=R/rel
        assert p.is_file()
        content=p.read_bytes()
        assert entries[rel]==hashlib.sha1(b"blob "+str(len(content)).encode()+b"\0"+content).hexdigest(),rel
        count+=1
    for name in (*PACKAGES,"rowpad-roundhalf-attempts","rowpad-cohort"):
        root=EV/name
        for rel,digest in json.loads((root/"manifest.json").read_text()).items():assert sha(root/rel)==digest
    archive=EV/"rowpad-roundhalf-attempts"
    for label,digest in json.loads((archive/"index.json").read_text()).items():
        assert hashlib.sha256(gzip.decompress((archive/"objects"/(digest+".gz")).read_bytes())).hexdigest()==digest,label
    rows=list(csv.DictReader((R/"benchmarks/ngcc-opt-aarch64/comparison.csv").open()))
    for name in PACKAGES:
        root=EV/name;verifier.validate(root)
        build=json.loads((root/"main/build.json").read_text())
        for rel,digest in build["inputs_sha256"].items():
            if rel.startswith("vendor/ngcc-opt-aarch64/kem-35/"):assert sha(R/rel)==digest
        assert sha(R/"vendor/ngcc-opt-aarch64/kem-35/implementation.json")==sha(
            root/"main/source/vendor/ngcc-opt-aarch64/kem-35/implementation.json")
        pub=json.loads((root/"publication.json").read_text())
        selected=[r for r in rows if r["candidate_id"]=="kem-35" and r["parameter"]==pub["parameter"]]
        assert len(selected)==4
        for row in selected:
            for key,value in pub["statistics"]["wall"]["candidate"][row["operation"]].items():
                assert abs(float(row[key])-value)<1.1e-6
    assert sha(R/"benchmarks/ngcc-opt-aarch64/comparison.csv")==json.loads((D/"summary.json").read_text())["final_table_sha256"]
    print("EXACT STAGED BYTES, MAIN SOURCES, RAW ARCHIVE AND TABLE PASS",count,flush=True)

if __name__=="__main__":{"prepare":prepare,"staged":staged}[sys.argv[1]]()
