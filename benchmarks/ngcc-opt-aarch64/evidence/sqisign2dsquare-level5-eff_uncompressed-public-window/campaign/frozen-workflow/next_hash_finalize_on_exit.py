"""React to actual process exits and run the authorized hash release gates."""
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import select
import subprocess
from next_pair import H, PY, run, save, sha


def discover():
    result = {}
    for kind,pattern in (
        ("eijen",r"python.*next_eijen_direct_resume.py cohort"),
        ("mofang",r"python.*next_continuous_supervisor.py"),
    ):
        found = subprocess.run(["pgrep","-f",pattern],capture_output=True,text=True)
        assert found.returncode in (0,1)
        pids = [int(line) for line in found.stdout.splitlines()]
        if not pids:
            result[kind] = None
            continue
        names = subprocess.run(["ps","-p",",".join(map(str,pids)),"-o","pid=,comm="],
                               capture_output=True,text=True)
        python_pids = []
        for line in names.stdout.splitlines():
            pid,name = line.strip().split(None,1)
            if "python" in os.path.basename(name).lower():
                python_pids.append(int(pid))
        assert len(python_pids) == 1,(kind,python_pids)
        result[kind] = python_pids[0]
    return result


def supervise():
    work = H/"hash-exit-continuation"
    work.mkdir()
    identities = discover()
    helpers = {name:sha(H/name) for name in (
        "next_hash_finalize_completed.py","next_hash_direct_release.py",
        "next_hash_direct_finish.py","next_hash_direct_report_evidence.py",
        "next_mofang_release_adapter.py","next_mofang_release_proof.py",
        "next_hash_hold_archive.py","next_hash_direct_acceptance_resume.py")}
    save(work/"start.json",dict(status="WAITING_FOR_EXIT_EVENTS",processes=identities,
         helpers=helpers,native_limit=4,display_assertion_command="bgccdbxsjx"))

    def finalize(kind):
        try:
            for name,value in helpers.items():
                assert sha(H/name) == value,name
            run(work,"finalize-"+kind,[PY,"-B",H/"next_hash_finalize_completed.py",kind])
            result = dict(kind=kind,status="PASS")
        except Exception as error:
            result = dict(kind=kind,status="FAIL",error=repr(error),
                          full_log=str(work/("finalize-"+kind+".log")))
        save(work/(kind+"-result.json"),result)
        print("EXIT CONTINUATION FINISHED",kind,result["status"],flush=True)
        return result

    queue = select.kqueue()
    futures = []
    pending = {}
    try:
        with ThreadPoolExecutor(max_workers=2) as executor:
            for kind,pid in identities.items():
                if pid is None:
                    futures.append(executor.submit(finalize,kind))
                    continue
                event = select.kevent(pid,filter=select.KQ_FILTER_PROC,
                    flags=select.KQ_EV_ADD|select.KQ_EV_ONESHOT,fflags=select.KQ_NOTE_EXIT)
                try:
                    queue.control([event],0,0)
                    pending[pid] = kind
                except ProcessLookupError:
                    futures.append(executor.submit(finalize,kind))
            print("EXIT CONTINUATION ARMED",",".join(pending.values()),flush=True)
            while pending:
                for event in queue.control(None,len(pending),None):
                    assert event.fflags & select.KQ_NOTE_EXIT
                    kind = pending.pop(event.ident)
                    print("KERNEL PROCESS EXIT",kind,flush=True)
                    futures.append(executor.submit(finalize,kind))
            results = [future.result() for future in futures]
    finally:
        queue.close()
    save(work/"summary.json",dict(status="PASS" if all(r["status"] == "PASS" for r in results)
         else "PARTIAL",results=results,report_refresh_pending=True))
    assert all(r["status"] == "PASS" for r in results),results
    print("HASH EXIT CONTINUATION COMPLETE; REPORT REFRESH READY",flush=True)


if __name__ == "__main__":
    supervise()
