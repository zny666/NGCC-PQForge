"""Prepare auditable release summary and verify exact staged bytes before push."""
import csv
import gzip
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path
from next_pair import H,R,save,sha

EV=R/"benchmarks/ngcc-opt-aarch64/evidence"
D=EV/"norm-quartic-cohort"

def prepare():
    audit=json.loads((H/"norm-quartic-report/completed.json").read_text())["audit"]
    assert audit["errors"]==audit["unpaired"]==[]
    D.mkdir()
    for path in (H/"norm-quartic-report/aggregate-audit.py",
                 H/"norm-quartic-report/completed.json",
                 H/"next_focus_norm_quartic_report.py",H/"next_focus_norm_quartic_finalize.py"):
        shutil.copy2(path,D/path.name)
    releases={}
    for name in ("compass-sig-128-norm","polarlac-256-quartic"):
        p=EV/name
        pub=json.loads((p/"publication.json").read_text())
        st=pub["statistics"]["wall"]
        releases[name]=dict(manifest_sha256=sha(p/"manifest.json"),
             parameter=pub["parameter"],statistics=pub["statistics"],
             reductions_percent={m:100*(1-st["candidate"]["end_to_end"][m]/st["current"]["end_to_end"][m])
                                 for m in ("mean_us","median_us")})
    save(D/"summary.json",dict(status="PASS",releases=releases,native_limit=4,
         excluded=["UVW","UVW-KEM"],aggregate_audit=audit))
    (D/"README.md").write_text("""# 无穷范数与四次基乘法优化交付

| 参数 | 完整流程均值下降 | 中位数下降 | 完整证据 |
|---|---:|---:|---|
| COMPASS-SIG-128 | 2.43% | 4.29% | [源码与两轮样本](../compass-sig-128-norm/README.md) |
| PolarLAC-256 | 14.97% | 20.34% | [源码与两轮样本](../polarlac-256-quartic/README.md) |

收益相对于本轮之前的优化实现，主表直接替换为独立二次构建的确认数据。
各侧 90 个样本，三批轮换，单线程，固定公开输入指纹。
完整 API、数学与整数模型、随机数状态、内存边界、ABI、
编译依赖和实际仓库构建全部通过。COMPASS 作者完整 KAT 通过；
PolarLAC 五侧完整生成 KAT 一致，原有作者向量不匹配仍存在。

[未采用范数与 Scloud+ 输出尝试](../norm-squeeze-attempts/README.md)保存完整字节与失败记录。
PolarLAC 首次原语驱动类型错误、父构建路径定位错误、主树 Python 导入路径错误
均由新适配器修复；原适配器和回滚记录保留在证据中。
summary.json 绑定两份交付证据清单及全量汇总核验结果。
""")
    save(D/"manifest.json",{str(p.relative_to(D)):sha(p) for p in D.rglob("*")
                           if p.is_file() and p.name!="manifest.json"})
    print("FINAL RELEASE SUMMARY READY",flush=True)

def staged():
    index=subprocess.check_output(["git","ls-files","--stage","-z"],cwd=R).split(b"\0")
    entries={}
    for line in index:
        if not line:continue
        meta,path=line.split(b"\t",1);mode,oid,stage=meta.split()
        assert stage==b"0"
        entries[path.decode()]=oid.decode()
    changed=subprocess.check_output(["git","diff","--cached","--name-only","-z"],cwd=R).split(b"\0")
    count=0
    for raw in changed:
        if not raw:continue
        rel=raw.decode();path=R/rel
        assert path.is_file() and rel in entries,rel
        content=path.read_bytes()
        digest=hashlib.sha1(b"blob "+str(len(content)).encode()+b"\0"+content).hexdigest()
        assert entries[rel]==digest,rel
        count+=1
    for name in ("compass-sig-128-norm","polarlac-256-quartic","norm-squeeze-attempts","norm-quartic-cohort"):
        d=EV/name
        for rel,digest in json.loads((d/"manifest.json").read_text()).items():
            assert sha(d/rel)==digest,rel
    archive=EV/"norm-squeeze-attempts"
    for label,digest in json.loads((archive/"index.json").read_text()).items():
        assert hashlib.sha256(gzip.decompress((archive/"objects"/(digest+".gz")).read_bytes())).hexdigest()==digest,label
    for name,identity,p in (("compass-sig-128-norm","sign-06","COMPASS-SIG-128"),
                            ("polarlac-256-quartic","kem-30","POLARLAC-256")):
        d=EV/name
        build=json.loads((d/"main/build.json").read_text())
        for rel,digest in build["inputs_sha256"].items():
            if rel.startswith("vendor/ngcc-opt-aarch64/"+identity+"/"):assert sha(R/rel)==digest,rel
        pub=json.loads((d/"publication.json").read_text())
        rows=[r for r in csv.DictReader((R/"benchmarks/ngcc-opt-aarch64/comparison.csv").open())
              if r["candidate_id"]==identity and r["parameter"]==p]
        assert len(rows)==4
        for row in rows:
            st=pub["statistics"]["wall"]["candidate"][row["operation"]]
            for k,v in st.items():
                assert int(row[k])==v if k=="samples" else abs(float(row[k])-v)<1.1e-6
    print("EXACT STAGED BYTES, MAIN SOURCES, RAW ARCHIVE AND TABLE PASS",count,flush=True)

if __name__=="__main__":{"prepare":prepare,"staged":staged}[sys.argv[1]]()
