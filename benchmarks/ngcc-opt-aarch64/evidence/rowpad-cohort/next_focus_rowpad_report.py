"""Extend complete performance audit to exact-source rowpad publication."""
import json
from next_pair import H,R,PY,run,save,sha,budget

W=H/"rowpad-report"

def main():
    W.mkdir()
    previous=H/"norm-quartic-report/aggregate-audit.py"
    source=previous.read_text()
    needle="import verify_scloud_transpose_evidence as transpose_report"
    assert source.count(needle)==1
    source=source.replace(needle,needle+"\nimport verify_scloud_rowpad_evidence as rowpad_report")
    marker='    if d.get("workflow") == "signature-compass-matrix-stream":'
    assert source.count(marker)==1
    source=source.replace(marker,'''    if d.get("workflow") == "kem-scloud-rowpad":
        try:
            sealed=rowpad_report.validate(p.parent)
            audit["scloud_rowpad_release_packages"]+=1
            audit["scloud_rowpad_preserved_prior_raws"]+=sealed["prior_raw_records"]
        except (AssertionError,KeyError,ValueError,FileNotFoundError) as error:
            errors.append("Rowpad release validation failed: "+str(p)+": "+str(error))
            continue
'''+marker)
    needle='"signature-compass-norm", "kem-polarlac-quartic"):'
    assert source.count(needle)==1
    source=source.replace(needle,'"signature-compass-norm", "kem-polarlac-quartic", "kem-scloud-rowpad"):')
    source=source.replace('    ("*-pair-transpose/publication.json", "Scloud+ 成对矩阵转置",',
        '''    ("*-rowpad/publication.json", "Scloud+ 行尾初始化",
     "AES-128/192 仅初始化解码窗口需要的行尾；三轮测量、完整提交 KAT 与主树构建通过。"),
    ("*-pair-transpose/publication.json", "Scloud+ 成对矩阵转置",''')
    path=W/"aggregate-audit.py";path.write_text(source)
    with budget.slot():run(W,"report",[PY,"-B",path])
    audit=json.loads((R.parent/"deliverables/pqforge-acceleration/audit.json").read_text())
    assert audit["errors"]==audit["unpaired"]==[]
    assert audit["candidates"]==119 and audit["parameters"]==589
    assert audit["audits"]["scloud_rowpad_release_packages"]==2
    assert audit["audits"]["signature-compass-norm_release_packages"]==1
    assert audit["audits"]["kem-polarlac-quartic_release_packages"]==1
    save(W/"completed.json",dict(status="PASS",audit=audit,source_sha256=sha(path),
         predecessor_audit_sha256=sha(previous)))
    print("ROWPAD COMPLETE AGGREGATE AUDIT PASS",audit,flush=True)

if __name__=="__main__":main()
