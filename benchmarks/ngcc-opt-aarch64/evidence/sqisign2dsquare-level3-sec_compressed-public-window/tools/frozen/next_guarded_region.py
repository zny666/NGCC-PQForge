"""Place arbitrary-length active bytes immediately before an inaccessible page."""
import ctypes as CT
import mmap


class EndRegion:
    def __init__(self, data):
        self.size = len(data)
        self.page = mmap.PAGESIZE
        self.active_pages = max(1, (self.size + self.page - 1) // self.page)
        self.active_bytes = self.active_pages * self.page
        self.mapping = mmap.mmap(-1, self.active_bytes + self.page,
                                 prot=mmap.PROT_READ | mmap.PROT_WRITE)
        self.anchor = CT.c_char.from_buffer(self.mapping)
        self.base = CT.addressof(self.anchor)
        self.libc = CT.CDLL(None)
        self.libc.mprotect.argtypes = [CT.c_void_p, CT.c_size_t, CT.c_int]
        self.libc.mprotect.restype = CT.c_int
        self.guard = self.base + self.active_bytes
        assert self.libc.mprotect(self.guard, self.page, 0) == 0
        self.pointer = CT.c_void_p(self.guard - self.size)
        assert self.base <= self.pointer.value <= self.guard
        if data:
            CT.memmove(self.pointer, data, self.size)

    def bytes(self):
        return CT.string_at(self.pointer, self.size)

    def close(self):
        assert self.libc.mprotect(self.guard, self.page,
                                 mmap.PROT_READ | mmap.PROT_WRITE) == 0
        del self.anchor
        self.mapping.close()
