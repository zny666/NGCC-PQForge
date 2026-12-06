"""Observe PIKE recovery using completed child exit receipts only."""
import json
import os
import select
import sys
from next_pair import paths


def main(name):
    lane = paths(name)[2]
    tags = ["api-normal-candidate", "isolated-mutations-candidate"]
    for batch, sides in enumerate((("installed", "current", "candidate"),
                                   ("candidate", "installed", "current"),
                                   ("current", "candidate", "installed"))):
        tags.extend((f"incremental-current-{batch}" if side == "current"
                     else f"formal-{side}-{batch}") for side in sides)
    tags += ["api-normal-candidate-bound", "api-normal-current",
             "api-normal-current-bound", "isolated-mutations-current",
             "current-provenance", "reference-closure", "archive-workflow"]
    receipts = {}
    descriptors = {}
    queue = select.kqueue()

    def watch(path):
        if path in descriptors or not path.exists():
            return
        descriptor = os.open(path, os.O_RDONLY)
        queue.control([select.kevent(descriptor, filter=select.KQ_FILTER_VNODE,
            flags=select.KQ_EV_ADD | select.KQ_EV_CLEAR,
            fflags=select.KQ_NOTE_WRITE)], 0, 0)
        descriptors[path] = descriptor

    def scan():
        watch(lane)
        for tag in tags:
            path = lane / (tag + ".exit.json")
            if tag in receipts or not path.is_file():
                continue
            watch(path)
            try:
                record = json.loads(path.read_text())
            except json.JSONDecodeError:
                continue
            assert isinstance(record["exit"], int)
            receipts[tag] = record

    try:
        scan()
        print(json.dumps(dict(name=name, completed_child_receipts=receipts,
            no_live_logs_or_status_read=True), indent=2), flush=True)
        previous = set(receipts)
        if len(previous) == len(tags):
            return
        while set(receipts) == previous:
            events = queue.control(None, len(descriptors), None)
            assert events
            scan()
        print(json.dumps(dict(name=name, newly_completed={
            tag: record for tag, record in receipts.items() if tag not in previous}),
            indent=2), flush=True)
    finally:
        queue.close()
        for descriptor in descriptors.values():
            os.close(descriptor)


if __name__ == "__main__":
    main(sys.argv[1])
