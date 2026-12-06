"""Wait for a kernel process-exit event without polling live task progress."""
import os
import select
import subprocess


def wait():
    identities = {}
    # Discover process identities once; subsequent waiting uses NOTE_EXIT.
    for label,pattern in (
        ("eijen-cohort",r"python.*next_eijen_direct_resume.py cohort"),
        ("broad-wave",r"python.*next_continuous_supervisor.py"),
    ):
        result = subprocess.run(["pgrep","-f",pattern],capture_output=True,text=True)
        assert result.returncode in (0,1)
        pids = [int(line) for line in result.stdout.splitlines()]
        if not pids:
            print("PROCESS ALREADY ABSENT",label,flush=True)
            return
        names = subprocess.run(["ps","-p",",".join(map(str,pids)),"-o","pid=,comm="],
                               capture_output=True,text=True)
        python_pids = []
        for line in names.stdout.splitlines():
            pid,name = line.strip().split(None,1)
            if "python" in os.path.basename(name).lower():
                python_pids.append(int(pid))
        assert len(python_pids) == 1,(label,python_pids)
        identities[python_pids[0]] = label
    queue = select.kqueue()
    try:
        for pid,label in identities.items():
            event = select.kevent(pid,filter=select.KQ_FILTER_PROC,
                                  flags=select.KQ_EV_ADD|select.KQ_EV_ONESHOT,
                                  fflags=select.KQ_NOTE_EXIT)
            try:
                queue.control([event],0,0)
            except ProcessLookupError:
                print("PROCESS EXIT OBSERVED",label,flush=True)
                return
        print("WAITING FOR KERNEL EXIT EVENT",",".join(identities.values()),flush=True)
        for event in queue.control(None,len(identities),None):
            assert event.ident in identities
            assert event.fflags & select.KQ_NOTE_EXIT
            print("PROCESS EXIT OBSERVED",identities[event.ident],flush=True)
    finally:
        queue.close()


if __name__ == "__main__":
    wait()
