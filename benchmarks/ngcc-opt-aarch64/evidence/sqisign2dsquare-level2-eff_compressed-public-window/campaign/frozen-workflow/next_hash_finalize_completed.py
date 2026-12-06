"""Finalize an observed-complete hash cohort, preserving failed phase outputs."""
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path
import sys
from next_pair import H, PY, run, save, sha
from next_hash_direct_release import selected


def finalize(kind):
    assert kind in ("eijen","mofang")
    if kind == "mofang":
        wave = json.loads((H/"continuous-supervision-wave-01/summary.json").read_text())
        job = next(j for j in wave["jobs"] if j["job"] == "mofang-independent-acceptance")
        assert job["status"] == "PASS",job
        from next_mofang_release_adapter import PARAMETERS
    else:
        from next_eijen_direct_trial import PARAMETERS
    _,trial = selected(kind,PARAMETERS[0])
    cohort = json.loads((trial.lane/"cohort-completed.json").read_text())
    assert cohort["status"] == "PASS"
    complete = H/("hash-finalization-"+kind)
    complete.mkdir()
    files = ["next_pair.py","next_hash_direct_release.py","next_hash_direct_finish.py",
             "next_hash_direct_report_evidence.py","next_hash_hold_archive.py",
             "next_hash_direct_acceptance_resume.py"]
    if kind == "mofang":
        files += ["next_mofang_release_adapter.py","next_mofang_release_proof.py"]
    freeze = {name:sha(H/name) for name in files}
    save(complete/"plan.json",dict(kind=kind,parameters=list(PARAMETERS),helpers=freeze,
         native_limit=4,jobs_per_build=1,source_stage_after_all_proofs=True))

    def phase(parameter,label,script,*args):
        for name,value in freeze.items():
            assert sha(H/name) == value,name
        work = complete/parameter
        work.mkdir(exist_ok=True)
        run(work,label,[PY,"-B",H/script,*args])

    promoted,held = [],[]
    # Finish every proof before staging any source in this shared directory.
    for parameter in PARAMETERS:
        decision = cohort["decisions"][parameter]
        assert decision in ("PROMOTE","HOLD")
        if decision == "HOLD":
            phase(parameter,"held-archive","next_hash_hold_archive.py",kind,parameter)
            held.append(parameter)
        else:
            if kind == "mofang":
                phase(parameter,"release-proof","next_mofang_release_proof.py",parameter)
            else:
                phase(parameter,"release-proof","next_hash_direct_acceptance_resume.py",kind,parameter)
            promoted.append(parameter)
    for parameter in promoted:
        phase(parameter,"source-stage","next_hash_direct_release.py","stage",kind,parameter)

    def publish(parameter):
        try:
            phase(parameter,"actual-main","next_hash_direct_release.py","main",kind,parameter)
            phase(parameter,"sealed-finish","next_hash_direct_finish.py",kind,parameter)
            result = dict(parameter=parameter,status="PASS")
        except Exception as error:
            result = dict(parameter=parameter,status="FAIL",error=repr(error),
                          logs=str(complete/parameter))
        save(complete/parameter/"result.json",result)
        print("HASH FINALIZATION",kind,parameter,result["status"],flush=True)
        return result

    results = []
    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = [executor.submit(publish,p) for p in promoted]
        for future in as_completed(futures):
            results.append(future.result())
    save(complete/"summary.json",dict(status="PASS" if all(r["status"] == "PASS" for r in results)
         else "PARTIAL",kind=kind,promoted=promoted,held=held,results=results))
    assert all(r["status"] == "PASS" for r in results),results
    print("HASH FINALIZATION COMPLETE",kind,len(promoted),"RELEASED",len(held),"HELD",flush=True)


if __name__ == "__main__":
    finalize(sys.argv[1])
