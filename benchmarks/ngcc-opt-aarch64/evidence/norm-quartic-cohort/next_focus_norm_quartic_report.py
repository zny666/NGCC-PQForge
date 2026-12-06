"""Extend the complete aggregate audit with selective norm and quartic releases."""
import json
from pathlib import Path
from next_pair import H,R,budget,run,save,sha,PY

W=H/"norm-quartic-report"

def main():
    W.mkdir()
    source=Path("/tmp/pqforge_kem_rejection_audit_source.py").read_text()
    needle="import verify_compass_kem_rejection_evidence as kem_rejection_report"
    assert source.count(needle)==1
    source=source.replace(needle,needle+"\nimport verify_compass_norm_evidence as norm_report"
                          "\nimport verify_polarlac_quartic_evidence as quartic_report")
    marker='    if d.get("workflow") == "signature-compass-matrix-stream":'
    assert source.count(marker)==1
    source=source.replace(marker,'''    if d.get("workflow") in ("signature-compass-norm","kem-polarlac-quartic"):
        try:
            validator=norm_report if d["workflow"]=="signature-compass-norm" else quartic_report
            sealed=validator.validate(p.parent)
            audit[d["workflow"]+"_release_packages"]+=1
            audit[d["workflow"]+"_initial_raws"]+=sealed["initial_raw_records"]
        except (AssertionError,KeyError,ValueError,FileNotFoundError) as error:
            errors.append("Norm/quartic validation failed: "+str(p)+": "+str(error))
            continue
'''+marker)
    needle='"signature-compass-rejection", "kem-compass-rejection"):'
    assert source.count(needle)==1
    source=source.replace(needle,'"signature-compass-rejection", "kem-compass-rejection", "signature-compass-norm", "kem-polarlac-quartic"):')
    path=W/"aggregate-audit.py";path.write_text(source)
    with budget.slot():run(W,"report",[PY,"-B",path])
    audit=json.loads((R.parent/"deliverables/pqforge-acceleration/audit.json").read_text())
    assert audit["errors"]==audit["unpaired"]==[]
    assert audit["candidates"]==119 and audit["parameters"]==589
    assert audit["audits"]["signature-compass-norm_release_packages"]==1
    assert audit["audits"]["kem-polarlac-quartic_release_packages"]==1
    save(W/"completed.json",dict(status="PASS",audit=audit,source_sha256=sha(path)))
    print("NORM QUARTIC COMPLETE AGGREGATE AUDIT",audit,flush=True)

if __name__=="__main__":main()
