"""Seal the independently confirmed SIG384 sampler without changing other rows."""
import inspect
import csv
import io
import fcntl
import json
import sys
import next_focus_compass_digest_publish as base
from next_pair import H, R, C, sha
sys.path.insert(0, str(R/"tools"))
import verify_compass_rejection_evidence as report
import verify_compass_digest_evidence as prior_report

def main():
    gates = C/"focus-compass-rejection-select-gates-r187"
    assert json.loads((gates/"main-completed.json").read_text())["status"] == "PASS"
    source = inspect.getsource(base.package)
    source = source.replace("focus-compass-digest-kem-r170", "focus-compass-sig-rejection-select-r186")
    source = source.replace("focus-compass-digest-gates-r172", "focus-compass-rejection-select-gates-r187")
    source = source.replace("focus-compass-digest-confirm-r173", "focus-compass-rejection-select-confirm-r188")
    source = source.replace('p.lower() + "-digest"', 'p.lower() + "-rejection"')
    source = source.replace('C / "focus-compass-digest-r169"', 'C / "focus-compass-sig-rejection-r182/8380417"')
    source = source.replace('"-matrix-stream" if is_sig', '"-digest" if is_sig')
    source = source.replace("validator.validate(old)", "prior_report.validate(old)")
    source = source.replace("NEON 四路 SM3 摘要转置", "八系数 NEON 拒绝采样")
    source = source.replace("摘要转置优化", "八系数拒绝采样优化")
    source = source.replace("采用 NEON 四路摘要转置及字节序转换，保留不足四路的输出顺序和边界语义。",
                            "采用 NEON 解码八系数并检测整组接受，拒绝组保持标量筛选顺序，尾部沿用原始边界语义。")
    source = source.replace('"verify_compass_digest_evidence.py", "verify_compass_matrix4_evidence.py",',
                            '"verify_compass_rejection_evidence.py", "verify_compass_digest_evidence.py", "verify_compass_matrix4_evidence.py",')
    scope = dict(vars(base), report=report, prior_report=prior_report)
    exec(compile(source, __file__, "exec"), scope)
    table = R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        rows = list(csv.DictReader(table.open()))
        previous = list(csv.DictReader((C/"focus-compass-sig-rejection-select-r186/previous-comparison.csv").open()))
        keys = lambda rs:[r for r in rs if r["candidate_id"] == "sign-06" and r["parameter"] == "COMPASS-SIG-384"]
        assert keys(rows) == keys(previous)
        st = scope["package"]("sign-06", "COMPASS-SIG-384", previous)
        for row in keys(rows):
            row.update({k:str(v) if k == "samples" else f"{v:.6f}"
                        for k,v in st["wall"]["candidate"][row["operation"]].items()})
        out = io.StringIO()
        writer = csv.DictWriter(out, list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
        table.write_text(out.getvalue())
    print("SIG384 REJECTION RELEASED", flush=True)

if __name__ == "__main__":
    main()
