"""Observe sealed MoFang release phase receipts through vnode events."""
import json
import os
from pathlib import Path
import select

H = Path(__file__).resolve().parent
ROOT = H / "hash-finalization-mofang"
PARAMETERS = ("MoFang-256", "MoFang-512", "MoFang-768", "MoFang-1024",
              "MoFang-256-XOF", "MoFang-768-XOF")
TAGS = ("release-proof", "held-archive", "source-stage", "actual-main", "sealed-finish")


def main():
    queue = select.kqueue()
    descriptors = {}
    receipts = {}

    def watch(path):
        if path in descriptors or not path.exists():
            return
        descriptor = os.open(path, os.O_RDONLY)
        queue.control([select.kevent(
            descriptor, filter=select.KQ_FILTER_VNODE,
            flags=select.KQ_EV_ADD | select.KQ_EV_CLEAR,
            fflags=select.KQ_NOTE_WRITE)], 0, 0)
        descriptors[path] = descriptor

    def scan():
        watch(H)
        watch(ROOT)
        for parameter in PARAMETERS:
            lane = ROOT / parameter
            watch(lane)
            for tag in TAGS:
                path = lane / (tag + ".exit.json")
                if path in receipts or not path.is_file():
                    continue
                watch(path)
                try:
                    record = json.loads(path.read_text())
                except json.JSONDecodeError:
                    continue
                assert isinstance(record["exit"], int)
                receipts[path] = dict(parameter=parameter, tag=tag, **record)

    try:
        scan()
        baseline = set(receipts)
        while set(receipts) == baseline and not (ROOT / "summary.json").exists():
            assert queue.control(None, len(descriptors), None)
            scan()
        print(json.dumps(dict(
            completed_phases=len(receipts),
            newly_completed=[r for path, r in receipts.items() if path not in baseline],
            failed_receipts=[r for r in receipts.values() if r["exit"] != 0],
            completed_by_parameter={
                parameter: [r["tag"] for r in receipts.values()
                            if r["parameter"] == parameter]
                for parameter in PARAMETERS},
            native_compute_workers=0,
            no_live_logs_or_status_read=True), indent=2), flush=True)
    finally:
        queue.close()
        for descriptor in descriptors.values():
            os.close(descriptor)


if __name__ == "__main__":
    main()
