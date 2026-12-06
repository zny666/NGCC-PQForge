"""Archive all predecode measurements, including final selector HOLD."""
import gzip
import json
import shutil
from pathlib import Path
import next_focus_more_attempts_archive as archive
from next_pair import R,C,H,save,sha

archive.DEST=R/"benchmarks/ngcc-opt-aarch64/evidence/compass-predecode-attempt"
archive.LANES=(("focus-compass-predecode-r151","kem-11","COMPLETED"),
               ("focus-compass-predecode-selected-r159","kem-11","COMPLETED"))
if __name__=="__main__":
    archive.main()
    d=archive.DEST
    index=json.loads((d/"index.json").read_text())
    for name in ("focus-compass-predecode-gates-r153","focus-compass-predecode-confirm-r156"):
        for file in (C/name).rglob("*"):
            if not file.is_file() or file.is_symlink() or file.suffix not in (
                    ".c",".h",".S",".py",".json",".log",".txt",".csv",".bin"):
                continue
            digest=sha(file)
            blob=d/"objects"/(digest+".gz")
            if not blob.exists():blob.write_bytes(gzip.compress(file.read_bytes(),mtime=0))
            index["files"][name+"/"+str(file.relative_to(C/name))]=digest
    save(d/"index.json",index)
    for name in ("next_focus_compass_predecode.py","next_focus_compass_predecode_gates.py",
                 "next_focus_compass_predecode_confirm.py","next_focus_compass_predecode_selected.py",
                 "next_focus_compass_predecode_archive.py"):
        shutil.copy2(H/name,d/name)
    for name in ("pqforge-compass-predecode.log","pqforge-compass-predecode-gates.log",
                 "pqforge-compass-predecode-confirm.log","pqforge-compass-predecode-selected.log"):
        shutil.copy2(Path("/tmp")/name,d/name)
    decision=json.loads((d/"decision.json").read_text())
    decision.update(final_decision="HOLD",source_promoted=False,
        rationale="128 clean-build confirmation HOLD; 384 final parameter selector HOLD; 256/512 initial HOLD.")
    save(d/"decision.json",decision)
    (d/"README.md").write_text("""# COMPASS-KEM 种子预解码尝试

将矩阵种子的大端解析移至 absorb，复用预解码字与 nonce。
首轮 128、384 暂时达到门槛；独立第二次构建复测后 128 转为 HOLD，
384 的最终参数选择版本再次低于门槛。256、512 首轮即为 HOLD。
最终全部暂不采纳，正式源码和主性能表保留现有四路矩阵流。

首轮四档完整 API、独立 SM3/矩阵数学、随机数状态、页面与 ABI、
矩阵流拒绝采样/余量/计数器回绕检查、完整作者 KAT、独立第二次构建
及编译依赖核对全部通过；最终 384 选择版本完成 API 与正式测量，
因性能门槛未通过而没有进入实际主树发布验证。
全部首轮、第二次构建、确认测量和最终选择源码及原始数据封存，
decision.json 区分首轮临时晋级与最终 HOLD。
""")
    save(d/"manifest.json",{str(p.relative_to(d)):sha(p) for p in d.rglob("*")
                           if p.is_file() and p.name!="manifest.json"})
    print("COMPASS PREDECODE FINAL HOLD ARCHIVED",flush=True)
