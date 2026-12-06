"""Seal the NTT-only HOLD, including source, raw timing and helper recovery."""
from next_pair import H,R,budget,save,sha
from next_polarlac_whole_trial import TRIAL,PARAMETER,recompute
import fcntl
import json
from pathlib import Path
import shutil


def copy(source,dest):
    dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(source,dest)


def main():
    t=TRIAL;p=PARAMETER;work=t.lane/p;t.frozen()
    stats,hashes,fp,decision=recompute(work);assert decision=="HOLD"
    review=json.loads((work/"timing-review.json").read_text())
    assert review["statistics"]==stats and review["raw_sha256"]==hashes
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        dest=R/"benchmarks/ngcc-opt-aarch64/evidence/polarlaclight-whole-ntt-hold"
        dest.mkdir()
        for file in ("frozen-inputs.json","runner-freeze.json","previous-table-rows.json","api-helper-adaptation.json","kem_api_check.py","cohort-completed.json"):
            copy(t.lane/file,dest/file)
        for path in (t.lane/"candidate/project/vendor/ngcc-opt-aarch64/kem-30").rglob("*"):
            if path.is_file():copy(path,dest/"source"/path.relative_to(t.lane/"candidate/project/vendor/ngcc-opt-aarch64/kem-30"))
        for path in work.rglob("*"):
            if path.is_file() and path.suffix in (".json",".txt",".log"):copy(path,dest/"checks"/path.relative_to(work))
        for path in (t.lane/"kem-kat-helper-recovery").iterdir():copy(path,dest/"helper-recovery"/path.name)
        for path in (t.lane/"candidate"/p/"build").iterdir():
            if path.suffix in (".json",".log"):copy(path,dest/"build"/path.name)
        for path in (H/"polarlac-whole-screen-01").iterdir():
            if path.suffix in (".json",".log",".S"):copy(path,dest/"direct-screen"/path.name)
        for helper in (Path(__file__),H/"next_polarlac_whole_trial.py",H/"next_polarlac_whole_resume.py",H/"next_polarlac_whole_screen.py",H/"next_polarlac_whole_micro.c",H/"next_pair.py",H/"next_small_hash_trial.py",H/"next_hash_trial_verify.py"):
            copy(helper,dest/"tools"/helper.name)
        save(dest/"publication.json",dict(workflow="kem-whole-transform-hold",state="HOLD",
            candidate_id=t.identity,parameter=p,decision=decision,statistics=stats,
            raw_sha256=hashes,public_fingerprints=fp,source_promoted=False))
        (dest/"README.md").write_text("""# POLARLAC-Light 整段 NTT 尝试

整段 NTT/INTT 的 12,292 次独立整数与参考实现一致性检查、输入偏移、页边界及完整 KEM API/ABI 验证通过。
局部正变换均值降低 66.40%，逆变换降低 64.80%。
完整 KEM 的三批轮换测量中，均值降低 6.40%，中位数增加 1.66%，未满足均值和中位数同时改善的门槛，因此标记为 HOLD。
本目录保留候选源码、原始测量、API 检查、生成 KAT、构建记录及 KEM KAT 辅助函数适配记录。
生成 KAT 与参考模块逐字节相同；未宣称官方向量核对。主对比表未采用本次结果。
""")
        save(dest/"manifest.json",{str(path.relative_to(dest)):sha(path) for path in dest.rglob("*") if path.is_file() and path.name!="manifest.json"})
        for relative,value in json.loads((dest/"manifest.json").read_text()).items():assert sha(dest/relative)==value
        for tag,value in hashes.items():assert sha(dest/"checks"/(tag+".json"))==value
        save(t.lane/"archived.json",dict(status="PASS",decision="HOLD",path=str(dest),manifest_sha256=sha(dest/"manifest.json")))
    print("POLARLAC WHOLE HOLD ARCHIVED",flush=True)


if __name__=="__main__":main()
