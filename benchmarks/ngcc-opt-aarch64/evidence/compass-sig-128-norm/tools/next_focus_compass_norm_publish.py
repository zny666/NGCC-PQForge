"""Seal confirmed SIG128 infinity norm; replace its four final table rows."""
import inspect
import csv
import io
import fcntl
import json
import sys
import next_focus_compass_digest_publish as base
from next_pair import H,R,C,sha
sys.path.insert(0,str(R/"tools"))
import verify_compass_norm_evidence as report
import verify_compass_digest_evidence as prior_report

def main():
    gates=C/"focus-compass-norm-gates-r212"
    assert json.loads((gates/"main-completed.json").read_text())["status"]=="PASS"
    source=inspect.getsource(base.package)
    replacements={
        "focus-compass-digest-kem-r170":"focus-compass-norm-select-r211",
        "focus-compass-digest-gates-r172":"focus-compass-norm-gates-r212",
        "focus-compass-digest-confirm-r173":"focus-compass-norm-confirm-r213",
        'p.lower() + "-digest"':'p.lower() + "-norm"',
        'C / "focus-compass-digest-r169"':'C / "focus-compass-norm-r204/256"',
        '"-matrix-stream" if is_sig':'"-digest" if is_sig',
        "validator.validate(old)":"prior_report.validate(old)",
        "NEON 四路 SM3 摘要转置":"八系数 NEON 无穷范数检查",
        "摘要转置优化":"无穷范数优化",
        "采用 NEON 四路摘要转置及字节序转换，保留不足四路的输出顺序和边界语义。":
        "采用 NEON 批量绝对值与最大值归约，保留原始 int32 边界语义和提前返回行为。",
        '"verify_compass_digest_evidence.py", "verify_compass_matrix4_evidence.py",':
        '"verify_compass_norm_evidence.py", "verify_compass_digest_evidence.py", "verify_compass_matrix4_evidence.py",',
    }
    for old,new in replacements.items():
        assert old in source,old
        source=source.replace(old,new)
    source=source.replace('gates / ("checks-"+side) / p if side in ("parent", "main") else lane / p',
                          'gates / ("checks-"+side) / p')
    extra='''    copy(C/"focus-compass-norm-r204/poly_norms.inc", d/"primitive/poly_norms.inc")
    for n in (256,512):
        for file in (C/f"focus-compass-norm-r204/{n}").iterdir():
            if file.is_file() and file.suffix in (".json",".log",".c",".h"):
                copy(file,d/"primitive"/str(n)/file.name)
    for side in ("current","candidate","parent","main"):
        copy(gates/("checks-"+side)/p/"norm-api.json",d/side/"norm-api.json")
'''
    needle='    save(d/"manifest.json",'
    # Existing source uses spaces around division; find its actual manifest line.
    at=source.index('    save(d/"manifest.json",') if needle in source else source.index('    save(d / "manifest.json",')
    source=source[:at]+extra+source[at:]
    scope=dict(vars(base),report=report,prior_report=prior_report)
    exec(compile(source,__file__,"exec"),scope)
    table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        rows=list(csv.DictReader(table.open()))
        previous=list(csv.DictReader((C/"focus-compass-norm-select-r211/previous-comparison.csv").open()))
        keys=lambda rs:[r for r in rs if r["candidate_id"]=="sign-06" and r["parameter"]=="COMPASS-SIG-128"]
        assert keys(rows)==keys(previous)
        st=scope["package"]("sign-06","COMPASS-SIG-128",previous)
        for row in keys(rows):
            row.update({k:str(v) if k=="samples" else f"{v:.6f}"
                        for k,v in st["wall"]["candidate"][row["operation"]].items()})
        out=io.StringIO()
        writer=csv.DictWriter(out,list(rows[0]),lineterminator="\n")
        writer.writeheader();writer.writerows(rows)
        table.write_text(out.getvalue())
    print("SIG128 NORM RELEASED",flush=True)

if __name__=="__main__":
    main()
