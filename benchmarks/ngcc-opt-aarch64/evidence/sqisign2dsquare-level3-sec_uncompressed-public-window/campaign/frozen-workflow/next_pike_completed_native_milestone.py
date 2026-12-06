"""Observe only immutable PIKE native exit receipts via vnode events."""
import json
import os
import select
from next_pair import paths

lane = paths("pike2")[2]
descriptors = {}
receipts = {}
queue = select.kqueue()


def watch(path):
    if path in descriptors or not path.exists():
        return
    fd = os.open(path, os.O_RDONLY)
    queue.control([select.kevent(fd, filter=select.KQ_FILTER_VNODE,
        flags=select.KQ_EV_ADD | select.KQ_EV_CLEAR, fflags=select.KQ_NOTE_WRITE)], 0, 0)
    descriptors[path] = fd


def collect():
    watch(lane)
    for path in lane.glob("*.exit.json"):
        if path in receipts:
            continue
        watch(path)
        try:
            data = json.loads(path.read_text())
        except json.JSONDecodeError:
            continue
        assert isinstance(data["exit"], int)
        receipts[path] = data


def report(label, previous):
    added = {p.name: data for p, data in receipts.items() if p not in previous}
    print(json.dumps(dict(observation=label, parameter="PIKE2",
        completed_native_receipts=len(receipts), new_receipts=added,
        native_compute_workers=0, no_live_log_or_status_reads=True), indent=2), flush=True)


try:
    collect()
    previous = set(receipts)
    report("INITIAL_COMPLETED_RECEIPTS", previous)
    while set(receipts) == previous:
        queue.control(None, len(descriptors), None)
        collect()
    report("NEW_NATIVE_COMPLETION_EVENT", previous)
finally:
    queue.close()
    for fd in descriptors.values():
        os.close(fd)
