"""Independently seal Duet full API HOLD and all-parameter correctness evidence."""
from next_pair import H,R,budget,save,sha
import next_duet_resume as resumed
import next_duet_trial as trial
import importlib.util
import json
import shutil
import fcntl
from pathlib import Path

def main():
    resumed.check();t=trial.TRIAL
    source=(H/"next_hash_hold_archive.py").read_text()
    old='if "/"+parameter+"/" in rel or rel.endswith("/"+parameter+".c")'
    assert source.count(old)==1
    source=source.replace(old,'if rel.endswith("/asm/duet.S")')
    path=t.lane/"duet-held-audit.py";path.write_text(source)
    spec=importlib.util.spec_from_file_location("duet_held_audit",path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);mod.KINDS["duet"]="next_duet_trial"
    with budget.slot():mod.audit("duet","Duet-512")
    archive=t.lane/"Duet-512/held-archive"
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        dest=R/"benchmarks/ngcc-opt-aarch64/evidence/duet-alternating-api-attempt";shutil.copytree(archive,dest)
        (dest/"manifest.json").rename(dest/"archive-manifest.json")
        def copy(p,q):
            q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
        for p in trial.PARAMETERS:
            for side in ("reference","current","candidate"):
                if side!="reference":
                    rec=t.lane/side/p/"build/hash-08.build.json"
                    copy(rec,dest/"regression"/p/side/"build.json")
                for f in (t.lane/p/("kat-"+side)).glob("KAT_*.txt"):copy(f,dest/"regression"/p/side/"generated-kat"/f.name)
            for side in (("candidate",) if p=="Duet-512" else ("candidate","parent")):
                api=json.loads((t.lane/p/("api-"+side+".json")).read_text())
                extra=json.loads((t.lane/p/("extra-"+side+".json")).read_text())
                assert api["status"]==extra["status"]=="PASS" and extra["api_checks"]==136 and extra["kernel_checks"]==162
                assert api["libraries"][side]==extra["library_sha256"]==sha(t.module(p,side))
                copy(t.lane/p/("api-"+side+".json"),dest/"regression"/p/side/"api.json")
                copy(t.lane/p/("extra-"+side+".json"),dest/"regression"/p/side/"extra.json")
            copy(t.lane/p/"parameter-completed.json",dest/"regression"/p/"parameter-completed.json")
        for name in ("next_duet_resume.py","next_duet_hold.py"):
            copy(H/name,dest/"tools"/name)
        copy(t.lane/"model-correction-01/reason.json",dest/"model-correction/reason.json")
        copy(t.lane/"model-correction-freeze.json",dest/"model-correction/freeze.json")
        copy(path,dest/"tools/duet-held-audit.py")
        copy(H/"duet-alternating-screen-01/summary.json",dest/"direct-screen-summary.json")
        (dest/"README.md").write_text("""# Duet 交替寄存器轮调度完整 API 尝试

Duet-512 的三批完整 API 测量相对冻结当前实现均值慢 1.10%，中位数慢 3.82%，判为 HOLD。
原始九份测量和独立复算、冻结源码、编译与完整 API 检查已归档。
全部三个参数通过独立位真值表模型、57 个完整摘要记录、513 个重叠用例、
136 个扩展输出与页尾用例、162 个内核 ABI/重叠用例和生成 KAT 比较。
原模型的转录纠正记录与补充工具已保留，原冻结文件未修改。
当前仓库优化源码与对比行经检查保持不变。本次筛选的 1920 位变体已另行归档为 HOLD。
""")
        save(dest/"manifest.json",{str(f.relative_to(dest)):sha(f) for f in dest.rglob("*") if f.is_file() and f!=dest/"manifest.json"})
        for rel,v in json.loads((dest/"manifest.json").read_text()).items():assert sha(dest/rel)==v
    save(t.lane/"hold-archived.json",dict(status="PASS",decision="HOLD",archive=str(dest),parameters_checked=trial.PARAMETERS))
    print("DUET FULL API HOLD SEALED",flush=True)

if __name__=="__main__":main()
