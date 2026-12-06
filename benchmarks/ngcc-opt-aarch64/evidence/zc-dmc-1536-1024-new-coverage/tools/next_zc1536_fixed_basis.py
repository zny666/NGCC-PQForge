"""Validate every fixed-round single-bit state in the actual compiled module."""
import ctypes as CT
import json
import sys
from pathlib import Path
from next_zc1536_model import permutation


def main():
    library, destination = map(Path, sys.argv[1:])
    lib = CT.CDLL(str(library))
    vectors = [bytes(192), bytes([255])*192]
    for bit in range(1536):
        data = bytearray(192)
        data[bit//8] = 1 << (bit % 8)
        vectors.append(bytes(data))
    checks = 0
    for rounds in (6, 12):
        fn = getattr(lib, f"ZuD1536_plain_Permute_{rounds}rounds")
        fn.argtypes, fn.restype = [CT.c_void_p], None
        for data in vectors:
            buf = (CT.c_ubyte*224)(*([0xa5]*224))
            CT.memmove(CT.addressof(buf)+16, data, 192)
            fn(CT.addressof(buf)+16)
            assert bytes(buf) == bytes([0xa5])*16+permutation(data, rounds)+bytes([0xa5])*16
            checks += 1
    import hashlib
    destination.write_text(json.dumps(dict(status="PASS", basis_bits=1536, checks=checks,
        library=str(library), library_sha256=hashlib.sha256(library.read_bytes()).hexdigest(),
        helper_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()), indent=2)+"\n")
    print("FIXED ROUND BASIS PASS", library, checks, flush=True)


if __name__ == "__main__":
    main()
