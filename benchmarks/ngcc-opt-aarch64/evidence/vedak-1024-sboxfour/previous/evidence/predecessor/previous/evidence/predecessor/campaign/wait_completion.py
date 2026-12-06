"""Wait for a completion receipt using filesystem events, not process polling."""
import os
from pathlib import Path
import select
import sys
import time

target = Path(sys.argv[1]).resolve()
fd = os.open(target.parent, os.O_EVTONLY)
queue = select.kqueue()
event = select.kevent(fd, filter=select.KQ_FILTER_VNODE,
                     flags=select.KQ_EV_ADD | select.KQ_EV_CLEAR,
                     fflags=select.KQ_NOTE_WRITE)
queue.control([event], 0, 0)
deadline = time.monotonic() + 180
while not target.exists():
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        raise SystemExit("No completion receipt within event wait window")
    queue.control(None, 1, remaining)
print(target.read_text())
queue.close()
os.close(fd)
