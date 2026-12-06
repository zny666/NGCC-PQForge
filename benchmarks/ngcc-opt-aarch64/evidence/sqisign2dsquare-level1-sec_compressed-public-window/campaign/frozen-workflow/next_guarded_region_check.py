"""Check multi-page extents and reject a one-byte read beyond the guard."""
import ctypes as CT
import mmap
import os
import resource
import signal
from next_pair import budget
from next_guarded_region import EndRegion

with budget.slot():
    for size in (0, 1, 13312, mmap.PAGESIZE, mmap.PAGESIZE + 1, 26624,
                 mmap.PAGESIZE * 3 + 7):
        data = bytes(i % 251 for i in range(size))
        region = EndRegion(data)
        try:
            assert region.bytes() == data
            assert region.pointer.value + size == region.guard
            assert region.pointer.value >= region.base
            assert region.active_bytes >= size
            child = os.fork()
            if child == 0:
                resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
                CT.string_at(region.guard, 1)
                os._exit(99)
            _, status = os.waitpid(child, 0)
            assert os.WIFSIGNALED(status)
            assert os.WTERMSIG(status) in (signal.SIGSEGV, signal.SIGBUS)
        finally:
            region.close()
print("PASS seven guarded extents, PIKE2/3 largest batches, seven fault controls",
      flush=True)
