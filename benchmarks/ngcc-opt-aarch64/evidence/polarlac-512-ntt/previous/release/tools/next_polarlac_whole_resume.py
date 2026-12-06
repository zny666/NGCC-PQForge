"""KEM-specific KAT adapter, preserves completed cohort steps and hash helper."""
from next_pair import H, PY, run, save, sha
import next_polarlac_whole_trial as original
import json


def kat(t,p,side):
    work=t.lane/p;out=work/("kat-"+side);out.mkdir(exist_ok=True)
    tag="kat-"+side
    if not (work/(tag+".exit.json")).exists():
        run(work,tag,[t.lane/"ngcc_kat","--out-dir",out,"--count","100","--timeout","0",t.module(p,side)],allowed=(0,2))
    assert json.loads((work/(tag+".exit.json")).read_text())["exit"] in (0,2)
    files=sorted(out.glob("KAT_*.txt"))
    assert len(files)==1 and files[0].name=="KAT_KEM_"+p+".txt"
    import re
    assert list(map(int,re.findall(r"^Count = (\d+)$",files[0].read_text(),re.M)))==list(range(100))
    values={f.name:sha(f) for f in files}
    receipt=work/"kat-reference-hashes.json"
    if side=="reference":
        if receipt.exists(): assert json.loads(receipt.read_text())==values
        else: save(receipt,values)
    else: assert values==json.loads(receipt.read_text())
    print("POLARLAC COMPLETE KEM KAT PASS",side,flush=True)


def main():
    t=original.TRIAL;p=original.PARAMETER;work=t.lane/p;t.frozen()
    recovery=t.lane/"kem-kat-helper-recovery";recovery.mkdir()
    save(recovery/"reason.json",dict(
        reason="Hash KAT helper expected two hash files; KEM produces one file with 100 records.",
        original_coordinator_sha256=sha(H/"next_polarlac_whole_trial.py"),
        original_kat_helper_sha256=sha(H/"next_hash_trial_verify.py"),
        resume_helper_sha256=sha(__file__),source_or_measurement_changes=False))
    # Reuse sealed API/oracle receipts, never rerun completed native validation.
    for tag in ("api-candidate","oracle-candidate","runner-abi-candidate"):
        assert json.loads((work/(tag+".json")).read_text())["status"]=="PASS"
    fp=json.loads((work/"runner-abi-candidate.json").read_text())["fingerprints"]
    for side in ("reference","current","candidate"):kat(t,p,side)
    accept=original.timing(t,p,fp)
    if accept:
        t.build(p,"parent")
        assert original.verify(t,p,"parent")==fp
        kat(t,p,"parent")
    t.frozen()
    save(t.lane/"cohort-completed.json",dict(status="PASS",decisions={p:"PROMOTE" if accept else "HOLD"},
        publication_pending=True,kem_kat_adapter=True))


if __name__=="__main__":main()
