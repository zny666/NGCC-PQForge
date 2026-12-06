"""Preserve rowpad selections, rejected roundhalf trials and driver failures."""
import gzip
import hashlib
import json
from pathlib import Path
from next_pair import C,H,R,sha,save
from next_focus_small_products_archive import SKIP,MAGIC

D=R/"benchmarks/ngcc-opt-aarch64/evidence/rowpad-roundhalf-attempts"
LANES=("focus-scloud-rowpad-r227","focus-scloud-rowpad-r228",
       "focus-scloud-rowpad-kem-r229","focus-scloud-rowpad-select-r232",
       "focus-scloud-rowpad-aes-final-r234",
       "focus-compass-roundhalf-r230","focus-compass-roundhalf-kem-r231")

def main():
    D.mkdir();(D/"objects").mkdir()
    files={};reviews={}
    def add(p,label):
        if p.is_symlink() or p.suffix in SKIP:return
        content=p.read_bytes()
        if content[:4] in MAGIC:return
        digest=hashlib.sha256(content).hexdigest()
        assert label not in files or files[label]==digest
        files[label]=digest
        out=D/"objects"/(digest+".gz")
        if not out.exists():out.write_bytes(gzip.compress(content,mtime=0))
    for lane in LANES:
        root=C/lane
        assert root.is_dir()
        for name in ("freeze.json","frozen-inputs.json"):
            if not (root/name).exists():continue
            rec=json.loads((root/name).read_text())
            for rel,digest in rec["sources"].items():assert sha(root/rel)==digest
            for path,digest in rec.get("helpers",{}).items():assert sha(path)==digest
        for p in sorted(root.rglob("*")):
            if p.is_file():add(p,"trials/"+lane+"/"+str(p.relative_to(root)))
            if p.name=="timing-review.json":
                rec=json.loads(p.read_text())
                assert rec["status"]=="PASS"
                for tag,digest in rec["raw_sha256"].items():assert sha(p.parent/(tag+".json"))==digest
                reviews[lane+"/"+p.parent.name]=rec
    assert len(reviews)==16
    compass=json.loads((C/LANES[-1]/"completed.json").read_text())
    assert compass["status"]=="PASS" and all(v=="HOLD" for v in compass["decisions"].values())
    assert json.loads((C/LANES[-1]/"kat-completion.json").read_text())["timing_rerun"] is False
    for identity in ("kem-35","kem-11"):
        for p in (R/"vendor/ngcc"/identity).rglob("*"):
            if p.is_file() and (p.suffix in (".c",".h",".S",".s",".mk",".json",".py") or p.name in ("Makefile","kat.sha256")):
                add(p,"reference/"+identity+"/"+str(p.relative_to(R/"vendor/ngcc"/identity)))
    for pattern in ("next_focus_scloud_rowpad*.py","next_focus_compass_roundhalf*.py"):
        for p in H.glob(pattern):add(p,"helpers/"+p.name)
    for name in ("next_focus_scloud_fused.py","next_focus_scloud_secret_transpose_trial.py",
                 "next_focus_compass_matrix4.py","next_focus_compass_matrix4_kem.py",
                 "next_pair.py","next_guarded_region.py",Path(__file__).name):
        add(H/name,"helpers/"+name)
    for p in Path("/tmp").glob("pqforge-*"):
        if p.is_file() and ("rowpad" in p.name or "roundhalf" in p.name) and p.suffix==".log":
            add(p,"logs/"+p.name)
    save(D/"index.json",files)
    save(D/"decision.json",dict(status="PASS",archive_integrity="PASS",reviews=reviews,
        native_limit=4,excluded=["UVW","UVW-KEM"],compass_source_promoted=False,
        final_scloud_profiles=["Scloudplus-128-AES-packed10","Scloudplus-192-AES-packed10"],
        previous_comparison_sha256=sha(C/"focus-scloud-rowpad-aes-final-r234/previous-comparison.csv"),
        driver_failures=["r227 function extractor","r231 dictionary hashing after timing",
                         "r235 legacy import order before binding"]))
    (D/"README.md").write_text("""# Scloud+ 行尾与 COMPASS 舍入半差尝试

Scloud+ 保存 20 个原语配置、六参数首轮、四参数选择性第二轮和
最终 AES-128/192 两参数独立确认的完整数据。第二轮 SHAKE-128/192
均值改善不足 1%，SM3 首轮未达门槛，保留此前实现与主表数据。
AES 最终参数的正式交付证据另见对应 rowpad 目录。

COMPASS 舍入半差原语通过 2,097,152 组模型乘积和 4,608 组
实际汇编、别名、页面与 ASan/UBSan 检查，局部耗时下降约 16%–23%；
四组完整 KEM 均判 HOLD，未安装源码或替换主表。
全部完整 API、整数与 ABI 验证通过，作者 KAT 全部通过且三侧内容一致。
512 的长尾样本完整保留，不剔除异常值。

保留原语提取失败、COMPASS KAT 驱动字典比较错误以及最终门禁导入错误；
修复使用新适配器，COMPASS 补齐 KAT 时没有重跑计时。
index.json 绑定原始路径至 SHA256；objects/<SHA256>.gz 保存精确原文，
包括源码、原始两时钟样本、验证和编译记录，编译二进制不入库。
""")
    for label,digest in files.items():
        assert hashlib.sha256(gzip.decompress((D/"objects"/(digest+".gz")).read_bytes())).hexdigest()==digest,label
    save(D/"manifest.json",{str(p.relative_to(D)):sha(p) for p in D.rglob("*")
                           if p.is_file() and p.name!="manifest.json"})
    print("ROWPAD ROUNDHALF ARCHIVE PASS",len(files),len(reviews),flush=True)

if __name__=="__main__":main()
