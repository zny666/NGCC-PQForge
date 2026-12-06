"""Repair ABI fixture sentinel; reuse completed frozen builds and exact API receipts."""
from next_pair import H,save,sha
import next_phoenix_sm3_trial as original
import inspect
import json
from pathlib import Path

def prepare():
    t=original.TRIAL;t.frozen()
    recovery=t.lane/"verification-recovery-01";recovery.mkdir()
    save(recovery/"original-failure.json",dict(
        assertion='assert bytes(sn).hex()==record["full_signature_buffer"] and nl.value==record["signature_length"]',
        reason="Exact API fixture initializes output to A5; ABI fixture initialized output to zero. Variable signature tails retain that sentinel.",
        original_helper_sha256=sha(H/"next_phoenix_sm3_trial.py"),candidate_source_changed=False))
    source=inspect.getsource(original.verify)
    before='''        component=checks(t.module(p,"reference"),t.module(p,side),t.lane/"abi.dylib")
        save(t.lane/p/("oracle-"+side+".json"),component)
        scope=dict(API=API,checksum=checksum,save=save,sha=sha)
        exec(compile((t.lane/"exact-signature-api.py").read_text(),"exact-signature-api.py","exec"),scope)
        fp=scope["exact_api"](t,p,side)'''
    after='''        if (t.lane/p/("api-"+side+".json")).exists():
            api_record=json.loads((t.lane/p/("api-"+side+".json")).read_text())
            component=json.loads((t.lane/p/("oracle-"+side+".json")).read_text())
            assert api_record["status"]==component["status"]=="PASS"
            assert api_record["libraries"][1]["sha256"]==sha(t.module(p,side))
            assert component["libraries"][1]["sha256"]==sha(t.module(p,side))
            fp=api_record["runner_fingerprints"]
        else:
            component=checks(t.module(p,"reference"),t.module(p,side),t.lane/"abi.dylib")
            save(t.lane/p/("oracle-"+side+".json"),component)
            scope=dict(API=API,checksum=checksum,save=save,sha=sha)
            exec(compile((t.lane/"exact-signature-api.py").read_text(),"exact-signature-api.py","exec"),scope)
            fp=scope["exact_api"](t,p,side)'''
    assert source.count(before)==1;source=source.replace(before,after)
    before='        message=(B*56)(*range(56));pl,sl,nl=U(),U(),U()'
    after='        CT.memset(sn,0xA5,api.sizes["sig"])\n'+before
    assert source.count(before)==1;source=source.replace(before,after)
    (recovery/"verified-api-abi.py").write_text(source)
    source2=inspect.getsource(original.cohort)
    begin=source2.index('    fp=verify(t,P,"current")')
    source2='def resume_cohort():\n    t=TRIAL;t.frozen();work=t.lane/P\n'+source2[begin:]
    (recovery/"resumed-cohort.py").write_text(source2)
    save(recovery/"helper-freeze.json",{str(p):sha(p) for p in (Path(__file__),recovery/"verified-api-abi.py",recovery/"resumed-cohort.py")})
    return recovery

def scope():
    t=original.TRIAL;recovery=t.lane/"verification-recovery-01"
    for path,value in json.loads((recovery/"helper-freeze.json").read_text()).items():assert sha(path)==value
    namespace=dict(vars(original))
    exec(compile((recovery/"verified-api-abi.py").read_text(),"verified-api-abi.py","exec"),namespace)
    return namespace

def main():
    recovery=prepare()
    t=original.TRIAL;work=t.lane/original.P
    # Reuse successful compile and native runner smoke receipts.
    for side in ("current","candidate"):
        path=t.lane/side/original.P/"build"/(t.identity+".build.json")
        record=json.loads(path.read_text());assert record["build_exit"]==0
        assert record["modules"][0]["sha256"]==sha(t.module(original.P,side))
    for side in ("reference","current","candidate"):
        assert json.loads((work/("smoke-"+side+".exit.json")).read_text())["exit"]==0
    namespace=scope()
    exec(compile((recovery/"resumed-cohort.py").read_text(),"resumed-cohort.py","exec"),namespace)
    namespace["resume_cohort"]()
    save(recovery/"summary.json",dict(status="PASS",original_failure_preserved=True,completed_builds_reused=True))

if __name__=="__main__":main()
