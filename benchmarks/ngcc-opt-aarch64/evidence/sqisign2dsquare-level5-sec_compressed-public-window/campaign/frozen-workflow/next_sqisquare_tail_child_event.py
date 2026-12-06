"""Observe sealed SQISquare validation receipts without reading live logs."""
import json
import os
import select
from pathlib import Path

C = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume")
PARAMETERS = (
    "SQISign2Dsquare-Level5-eff_compressed",
    "SQISign2Dsquare-Level5-sec_uncompressed",
    "SQISign2Dsquare-Level5-sec_compressed",
)
TAGS = ["kat-installed", "kat-candidate", "abi-candidate"]
for batch, order in enumerate(
    (("installed", "current", "candidate"),
     ("candidate", "installed", "current"),
     ("current", "candidate", "installed"))
):
    TAGS.extend(f"incremental-current-{batch}" if side == "current"
                else f"formal-{side}-{batch}" for side in order)
TAGS += ["api-candidate-bound", "abi-current"]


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
        watch(C)
        for parameter in PARAMETERS:
            lane = C / (parameter.lower() + "-window")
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
        if len(receipts) != len(PARAMETERS) * len(TAGS):
            while set(receipts) == baseline:
                assert queue.control(None, len(descriptors), None)
                scan()
        print(json.dumps(dict(
            completed_children=len(receipts),
            new_receipts=[r for path, r in receipts.items() if path not in baseline],
            completed_by_parameter={
                parameter: sum(r["parameter"] == parameter
                               for r in receipts.values())
                for parameter in PARAMETERS},
            native_compute_workers=0,
            no_live_logs_or_status_read=True), indent=2), flush=True)
    finally:
        queue.close()
        for descriptor in descriptors.values():
            os.close(descriptor)


if __name__ == "__main__":
    main()
