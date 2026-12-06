"""Seal incremental compact-loop HOLD with immutable adapted hash audit."""
from next_pair import H,R,budget,save,sha
from next_wchain_v2_loop_trial import TRIAL,PARAMETER
import importlib.util
import json
import shutil
import fcntl


def main():
    source=(H/"next_hash_hold_archive.py").read_text()
    old='if "/"+parameter+"/" in rel or rel.endswith("/"+parameter+".c")'
    assert source.count(old)==1
    source=source.replace(old,'if rel.endswith("/compression-v2.S")')
    path=TRIAL.lane/"wchain-loop-held-audit.py";path.write_text(source)
    spec=importlib.util.spec_from_file_location("wchain_loop_held_audit",path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    mod.KINDS["wchain"]="next_wchain_v2_loop_trial"
    with budget.slot():mod.audit("wchain",PARAMETER)
    archive=TRIAL.lane/PARAMETER/"held-archive"
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        dest=R/"benchmarks/ngcc-opt-aarch64/evidence/wchain-v2-loop-attempt"
        shutil.copytree(archive,dest)
        (dest/"manifest.json").rename(dest/"archive-manifest.json")
        for folder in ("wchain-v2-loop-screen-01","wchain-v2-loop-compare-01"):
            for f in (H/folder).iterdir():
                if f.suffix in (".json",".log",".S",".c"):
                    target=dest/"direct-screen"/folder/f.name;target.parent.mkdir(parents=True,exist_ok=True)
                    shutil.copy2(f,target)
        shutil.copy2(H/"next_wchain_v2_loop_hold.py",dest/"tools/next_wchain_v2_loop_hold.py")
        (dest/"README.md").write_text("""# WChain-V2 循环压缩尝试

循环变体通过独立整数模型、3,456 个基向量、ABI、页边界、
完整 Hash API、RNG 状态和生成 KAT 检查。
三批轮换的完整 API 测量未满足相对当前版本均值与中位数同时降低至少 1% 的门槛，结果为 HOLD。
本目录保留源码、九份原始测量、编译记录与独立复算；当前优化源码和对比表保持原验收结果。
""")
        save(dest/"manifest.json",{str(f.relative_to(dest)):sha(f) for f in dest.rglob("*") if f.is_file() and f.name!="manifest.json"})
        for rel,value in json.loads((dest/"manifest.json").read_text()).items():assert sha(dest/rel)==value
    save(TRIAL.lane/"hold-archived.json",dict(status="PASS",decision="HOLD",archive=str(dest)))
    print("WCHAIN V2 LOOP HOLD SEALED",flush=True)


if __name__=="__main__":main()
