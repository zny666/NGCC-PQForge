"""Seal both 512-only cohorts and the actual accepted digest predecessor."""
import inspect
import csv
import io
import fcntl
import json
import sys
import next_focus_compass_digest_publish as base
from next_pair import H, R, C, sha

sys.path.insert(0, str(R/"tools"))
import verify_compass_kem_rejection_evidence as report
import verify_compass_digest_evidence as prior_report

def main():
    gates = C/"focus-compass-kem-rejection-512-gates-r196"
    assert json.loads((gates/"main-completed.json").read_text())["status"] == "PASS"
    source = inspect.getsource(base.package)
    for old, new in (
        ("focus-compass-kem-digest-r171", "focus-compass-kem-rejection-512-r195"),
        ("focus-compass-kem-digest-gates-r174", "focus-compass-kem-rejection-512-gates-r196"),
        ("focus-compass-kem-digest-confirm-r175", "focus-compass-kem-rejection-512-confirm-r197"),
        ('p.lower() + "-digest"', 'p.lower() + "-rejection"'),
        ('else "-matrix4"', 'else "-digest"'),
        ("validator.validate(old)", "prior_report.validate(old)"),
        ("NEON 四路 SM3 摘要转置", "八系数 NEON 拒绝采样"),
        ("摘要转置优化", "八系数拒绝采样优化"),
        ("采用 NEON 四路摘要转置及字节序转换，保留不足四路的输出顺序和边界语义。",
         "13 字节解码八个 13 位系数，整组接受时直接写入；拒绝组与尾部保持原始筛选顺序。"),
        ('"verify_compass_digest_evidence.py", "verify_compass_matrix4_evidence.py",',
         '"verify_compass_kem_rejection_evidence.py", "verify_compass_digest_evidence.py", "verify_compass_matrix4_evidence.py",'),
    ):
        assert old in source, old
        source = source.replace(old, new)
    marker = '    save(d/"manifest.json",'
    assert source.count(marker) == 1
    source = source.replace(marker, '''    for q in ("3329", "7681"):
        for file in (C/"focus-compass-kem-rejection-r189"/q).iterdir():
            if file.suffix in (".c", ".json", ".log"):
                copy(file, d/"primitive"/q/file.name)
'''+marker)
    scope = dict(vars(base), report=report, prior_report=prior_report)
    exec(compile(source, __file__, "exec"), scope)
    table = R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        rows = list(csv.DictReader(table.open()))
        previous = list(csv.DictReader((C/"focus-compass-kem-rejection-512-r195/previous-comparison.csv").open()))
        keys = lambda rs:[r for r in rs if r["candidate_id"] == "kem-11" and r["parameter"] == "COMPASS-KEM-512"]
        assert keys(rows) == keys(previous)
        st = scope["package"]("kem-11", "COMPASS-KEM-512", previous)
        for row in keys(rows):
            row.update({k:str(v) if k == "samples" else f"{v:.6f}"
                        for k,v in st["wall"]["candidate"][row["operation"]].items()})
        out = io.StringIO()
        writer = csv.DictWriter(out, list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
        table.write_text(out.getvalue())
    print("KEM512 REJECTION RELEASED", flush=True)

if __name__ == "__main__":
    main()
