"""Read immutable phase exit receipts, then react to the next completion event."""
import json
import os
from pathlib import Path
import select

H = Path(__file__).resolve().parent
WAVE = H / "continuous-supervision-wave-01"


def main():
    plan = json.loads((WAVE / "plan.json").read_text())
    jobs = {job["label"]: job["commands"] for job in plan["jobs"]}
    queue = select.kqueue()
    descriptors = {}
    receipts = {}

    def watch(path):
        if path in descriptors or not path.exists():
            return
        descriptor = os.open(path, os.O_RDONLY)
        event = select.kevent(descriptor, filter=select.KQ_FILTER_VNODE,
                              flags=select.KQ_EV_ADD | select.KQ_EV_CLEAR,
                              fflags=select.KQ_NOTE_WRITE)
        queue.control([event], 0, 0)
        descriptors[path] = descriptor

    def completed():
        watch(WAVE)
        for job, commands in jobs.items():
            lane = WAVE / job
            watch(lane)
            for step in range(len(commands)):
                path = lane / f"step-{step:02d}.exit.json"
                if path in receipts or not path.is_file():
                    continue
                watch(path)
                try:
                    receipt = json.loads(path.read_text())
                except json.JSONDecodeError:
                    continue
                assert isinstance(receipt["exit"], int)
                assert receipt["seconds"] >= 0
                receipts[path] = dict(job=job, step=step, argv=commands[step],
                                      **receipt)

    def snapshot(label, previous=()):
        values = list(receipts.values())
        finished = [job for job, commands in jobs.items()
                    if all((WAVE / job / f"step-{step:02d}.exit.json") in receipts
                           for step in range(len(commands)))]
        print(json.dumps(dict(
            observation=label, completed_phases=len(values),
            planned_phases=sum(map(len, jobs.values())),
            all_phase_receipts_present_for_jobs=finished,
            completed_failed_phases=[r for r in values if r["exit"] != 0],
            newly_completed_phases=[receipt for path, receipt in receipts.items()
                                    if previous and path not in previous],
            native_compute_workers=0, no_live_status_or_log_reads=True),
            ensure_ascii=False, indent=2), flush=True)

    try:
        completed()
        snapshot("INITIAL_IMMUTABLE_EXIT_RECEIPTS")
        baseline = len(receipts)
        previous = set(receipts)
        if baseline == sum(map(len, jobs.values())) or (
                WAVE / "summary.json").is_file():
            return
        while len(receipts) == baseline:
            events = queue.control(None, len(descriptors), None)
            assert events and all(event.fflags & select.KQ_NOTE_WRITE
                                  for event in events)
            completed()
            if (WAVE / "summary.json").is_file():
                break
        snapshot("NEW_PHASE_COMPLETION_EVENT", previous)
    finally:
        queue.close()
        for descriptor in descriptors.values():
            os.close(descriptor)


if __name__ == "__main__":
    main()
