"""Finish reports only after the owning release continuation exits successfully."""
import fcntl
import json
import os
from pathlib import Path
import select
import subprocess
import traceback
from next_pair import H, PY, R, budget, run, save, sha

WORK = H/"final-report-exit-continuation"


def wait_for_owner():
    found = subprocess.run(
        ["pgrep", "-f", r"python.*next_hash_finalize_on_exit.py"],
        capture_output=True, text=True)
    assert found.returncode in (0, 1)
    pids = [int(line) for line in found.stdout.splitlines()]
    owners = []
    if pids:
        names = subprocess.run(["ps", "-p", ",".join(map(str, pids)), "-o", "pid=,comm="],
                               capture_output=True, text=True)
        for line in names.stdout.splitlines():
            pid, name = line.strip().split(None, 1)
            if "python" in os.path.basename(name).lower():
                owners.append(int(pid))
    assert len(owners) <= 1, owners
    save(WORK/"owner.json", dict(processes=owners, no_live_polling=True))
    if not owners:
        return
    queue = select.kqueue()
    try:
        event = select.kevent(owners[0], filter=select.KQ_FILTER_PROC,
                              flags=select.KQ_EV_ADD|select.KQ_EV_ONESHOT,
                              fflags=select.KQ_NOTE_EXIT)
        try:
            queue.control([event], 0, 0)
        except ProcessLookupError:
            return
        print("FINAL REPORT WAITING FOR RELEASE OWNER EXIT", flush=True)
        events = queue.control(None, 1, None)
        assert len(events) == 1 and events[0].fflags & select.KQ_NOTE_EXIT
    finally:
        queue.close()


def main():
    WORK.mkdir()
    helpers = {name: sha(H/name) for name in
               ("next_hash_report_integration.py", "next_hash_document_refresh.py")}
    save(WORK/"plan.json", dict(helpers=helpers, native_limit=4,
                               display_assertion_command="bgccdbxsjx"))
    try:
        wait_for_owner()
        wave = json.loads((H/"continuous-supervision-wave-01/summary.json").read_text())
        release = json.loads((H/"hash-exit-continuation/summary.json").read_text())
        assert wave["status"] == "PASS", wave.get("failures")
        assert release["status"] == "PASS", release["results"]
        for name, digest in helpers.items():
            assert sha(H/name) == digest, name
        run(WORK, "report-preflight", [PY, "-B", H/"next_hash_report_integration.py", "preflight"])
        run(WORK, "report-install", [PY, "-B", H/"next_hash_report_integration.py", "install"])
        with budget.slot():
            with (H.parent/"main-publication.lock").open("a+b") as lease:
                fcntl.flock(lease, fcntl.LOCK_EX)
                run(WORK, "report-generate", [PY, "-B", "/tmp/pqforge_progress.py"])
        audit = json.loads((R.parent/"deliverables/pqforge-acceleration/audit.json").read_text())
        assert audit["errors"] == [] and audit["unpaired"] == [], audit
        run(WORK, "document-prepare", [PY, "-B", H/"next_hash_document_refresh.py", "prepare"])
        run(WORK, "document-install", [PY, "-B", H/"next_hash_document_refresh.py", "install"])
        save(WORK/"summary.json", dict(status="PASS", audit=audit,
             documents=json.loads((H/"final-document-draft/manifest.json").read_text())))
        print("FINAL REPORT AND DOCUMENTATION COMPLETE", flush=True)
    except Exception:
        save(WORK/"summary.json", dict(status="FAIL", traceback=traceback.format_exc(),
                                      completed_work_preserved=True))
        raise


if __name__ == "__main__":
    main()
