"""Independent exact hash boundary/API/DRNG verifier; native budget required."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import sys

U8, U64 = C.c_ubyte, C.c_ulonglong
PTR = C.POINTER(U8)


def sha(data):
    return hashlib.sha256(data).hexdigest()


class Guard:
    def __init__(self, size, content=None, offset=0):
        self.size, self.left = size, 32 + offset
        self.storage = (U8 * (self.left + size + 32))(*([0xA5] * (self.left + size + 32)))
        self.pointer = C.cast(C.byref(self.storage, self.left), PTR)
        if content is not None:
            assert len(content) == size
            C.memmove(self.pointer, content, size)

    def bytes(self):
        value = bytes(self.storage)
        assert value[:self.left] == bytes([0xA5]) * self.left
        assert value[-32:] == bytes([0xA5]) * 32
        return value[self.left:self.left + self.size]


class API:
    def __init__(self, path):
        self.path = Path(path).resolve(strict=True)
        self.lib = C.CDLL(str(self.path), mode=C.RTLD_LOCAL)
        self.lib.CryptHash.argtypes = [C.c_int, PTR, U64, PTR]
        self.lib.CryptHash.restype = C.c_int
        for name in ("ngcc_seed", "ngcc_random"):
            fn = getattr(self.lib, name)
            fn.argtypes, fn.restype = [PTR, U64], C.c_int

    def call(self, message, bits, output_bits, offset):
        seed = Guard(48, bytes(range(48)))
        assert self.lib.ngcc_seed(seed.pointer, 48) == 0
        state = (U8 * 165).in_dll(self.lib, "drng_algorithm")
        before = bytes(state)
        source, output = Guard(len(message), message, offset), Guard(256, offset=offset)
        result = self.lib.CryptHash(output_bits, source.pointer, bits, output.pointer)
        assert bytes(state) == before
        random = Guard(37)
        assert self.lib.ngcc_random(random.pointer, 37 * 8) == 0
        assert source.bytes() == message and seed.bytes() == bytes(range(48))
        baseline = Guard(37)
        assert self.lib.ngcc_seed(seed.pointer, 48) == 0
        assert self.lib.ngcc_random(baseline.pointer, 37 * 8) == 0
        assert random.bytes() == baseline.bytes(), "CryptHash consumed DRNG"
        return result, output.bytes(), random.bytes(), before


def main():
    identity, installed, candidate, filename = sys.argv[1:]
    assert identity in ("hash-27", "hash-28", "hash-29", "hash-33")
    apis = [API(installed), API(candidate)]
    lengths = set(range(0, 17))
    rates = {"hash-27": (512, 1024, 1536), "hash-28": (704,), "hash-29": (704,),
             "hash-33": (512,)}[identity]
    for rate in rates:
        for center in (rate, rate * 2, rate * 3):
            lengths.update(center + delta for delta in (-8, -7, -2, -1, 0, 1, 2, 7, 8))
    outputs = (-2147483648, -1, 2147483647, 0, 1, 7, 8, 511, 512, 513, 704, 705, 768, 1024, 1408, 1416, 2048)
    records = []
    for pattern in range(2):
        for bits in sorted(lengths):
            size = max(1, (bits + 7) // 8)
            message = bytes((i * 37 + bits + pattern * 113) % 256 for i in range(size))
            for outbits in outputs:
                offset = (0, 1, 3, 7)[(bits + outbits + pattern) % 4]
                observed = [api.call(message, bits, outbits, offset) for api in apis]
                assert observed[0] == observed[1], (bits, outbits, pattern, offset)
                status, digest, random, state = observed[0]
                if identity == "hash-27":
                    written = outbits // 8 if outbits in (512, 768, 1024) else 0
                    assert (status == 0) == bool(written)
                elif identity == "hash-33":
                    written = 128
                    assert status == 0
                else:
                    written = outbits // 8
                    assert status == 0
                assert digest[written:] == bytes([0xA5]) * (256 - written)
                records.append({"message_bits": bits, "requested_digest_bits": outbits,
                                "pattern": pattern, "byte_offset": offset, "return_code": status,
                                "observed_output_bytes": written, "drng_state_hex": state.hex(), "message_hex": message.hex(), "digest_hex": digest[:written].hex(), "allocation_hex": digest.hex(), "output_sha256": sha(digest),
                                "post_operation_drng_hex": random.hex(), "post_operation_drng_sha256": sha(random), "exact_equal": True})
    result = {"status": "PASS", "id": identity, "paired_exact_checks": len(records),
              "input_lengths_bits": sorted(lengths), "requested_output_bits": list(outputs),
              "guard_bytes_per_boundary": 32,
              "libraries": [{"path": str(api.path), "sha256": sha(api.path.read_bytes())} for api in apis],
              "scope": "Exact full output allocation, actual return codes, input immutability, guards, post-operation DRNG; valid full input allocations and byte offsets.",
              "limitations": "No NULL pointers, enormous bit lengths or short allocations. Preserve the existing Thunder fixed128 output and XRH floor-byte output behavior; no specification repairs.",
              "records": records}
    Path(filename).write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("status", "id", "paired_exact_checks")}))


if __name__ == "__main__":
    main()
