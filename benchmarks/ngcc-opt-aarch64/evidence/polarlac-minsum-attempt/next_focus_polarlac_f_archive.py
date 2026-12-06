"""Preserve full min-sum evidence and the decoder-only performance limitation."""
import gzip
import json
import shutil
from pathlib import Path
import next_focus_more_attempts_archive as archive
import next_focus_polarlac_f_screen as screen
from next_pair import R,H,save,sha

archive.DEST=R/"benchmarks/ngcc-opt-aarch64/evidence/polarlac-minsum-attempt"
archive.LANES=(("focus-polarlac-minsum-kem-r155","kem-30","COMPLETED"),)

if __name__=="__main__":
    archive.main()
    d=archive.DEST
    index=json.loads((d/"index.json").read_text())
    for path in screen.L.rglob("*"):
        if path.is_file() and path.suffix in (".c",".json",".log"):
            digest=sha(path)
            blob=d/"objects"/(digest+".gz")
            if not blob.exists():blob.write_bytes(gzip.compress(path.read_bytes(),mtime=0))
            index["files"]["decoder-screen/"+str(path.relative_to(screen.L))]=digest
    save(d/"index.json",index)
    for file in (Path(__file__),H/"next_focus_polarlac_f_screen.py",
                 H/"next_focus_polarlac_f_trial.py",Path("/tmp/pqforge-polarlac-minsum.log"),
                 Path("/tmp/pqforge-polarlac-minsum-kem.log")):
        shutil.copy2(file,d/file.name)
    (d/"README.md").write_text("""# PolarLAC min-sum 解码运算尝试

简化符号与绝对值运算，保留零值、相等值和 int64 环绕语义。
512 和 512-Star 的独立解码测量分别降低约 13.6%、14.3%，
完整 KEM 平均耗时仅降低 0.48%、0.04%，中位数降低 -0.10%、-1.07%。
两档均为 HOLD；本次局部收益没有转化为采纳所需的整体收益。

每档 10,340 个 min-sum 边界与随机整数检查、512 个独立解码样例，
每侧 768 个完整模块解码样例、页面保护和 ABI 检查通过。
完整 KEM API、SM3/XOF/DRNG、随机数状态、分配及辅助代码 sanitizer
检查通过，三方各 90 个端到端样本完整封存。

三方生成 KAT 相同，但作者摘要检查均以退出码 2 结束，
沿用此前已记录的限制；这些记录不表示作者 KAT 验收通过。
index.json 对应 objects/<SHA256>.gz，可恢复原始内容并校验摘要。
""")
    decision=json.loads((d/"decision.json").read_text())
    decision["kat_scope"]="Generated candidate/current/reference equal; inherited author manifest mismatch (all exit 2)."
    save(d/"decision.json",decision)
    save(d/"manifest.json",{str(p.relative_to(d)):sha(p) for p in d.rglob("*")
                           if p.is_file() and p.name!="manifest.json"})
    print("POLAR MIN-SUM HOLD ARCHIVED",flush=True)
