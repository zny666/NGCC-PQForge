"""Observe sealed Eijen phase results through directory events, never polling."""
import json
import os
from pathlib import Path
import select

H = Path(__file__).resolve().parent
ROOT = H / "hash-finalization-eijen"
PARAMETERS = tuple("Eijen-" + str(width) for width in (256, 384, 512, 768, 1024))


def main():
    queue = select.kqueue()
    streams = {}
    results = {}

    def watch(path):
        if path in streams or not path.exists():
            return
        # Directory descriptors are needed for macOS vnode notifications.
        descriptor = os.open(path, os.O_RDONLY)
        event = select.kevent(descriptor, filter=select.KQ_FILTER_VNODE,
                              flags=select.KQ_EV_ADD | select.KQ_EV_CLEAR,
                              fflags=select.KQ_NOTE_WRITE)
        queue.control([event], 0, 0)
        streams[path] = descriptor

    def attach_and_read_completed():
        watch(ROOT)
        for parameter in PARAMETERS:
            directory = ROOT / parameter
            watch(directory)
            receipt = directory / "result.json"
            if parameter not in results and receipt.is_file():
                # Register before reading so an in-progress write cannot be missed.
                watch(receipt)
                try:
                    result = json.loads(receipt.read_text())
                except json.JSONDecodeError:
                    continue
                assert result["parameter"] == parameter
                assert result["status"] in ("PASS", "FAIL")
                results[parameter] = result
                print("COMPLETED EIJEN RELEASE RESULT",
                      json.dumps(result, ensure_ascii=False), flush=True)

    try:
        watch(H)
        attach_and_read_completed()
        print("EIJEN RELEASE DIRECTORY EVENTS ARMED; no live status/log reads", flush=True)
        while len(results) < len(PARAMETERS):
            if any(result["status"] == "FAIL" for result in results.values()):
                break
            events = queue.control(None, len(streams), None)
            assert events and all(event.fflags & select.KQ_NOTE_WRITE for event in events)
            attach_and_read_completed()
        print(json.dumps(dict(status="PASS" if len(results) == len(PARAMETERS)
              and all(result["status"] == "PASS" for result in results.values()) else "FAIL",
              results=results, native_compute_workers=0,
              no_publication_commands=True), ensure_ascii=False, indent=2), flush=True)
        assert len(results) == len(PARAMETERS) and all(
            result["status"] == "PASS" for result in results.values()), results
    finally:
        queue.close()
        for descriptor in streams.values():
            os.close(descriptor)


if __name__ == "__main__":
    main()
