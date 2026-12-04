"""Check the public hash ABI with protected input and output boundaries."""
import argparse
import ctypes as C
import json
from pathlib import Path
import random

import oracle as o


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--modules", type=Path, required=True)
    parser.add_argument("--abi", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    assert not args.output.exists(), "fresh receipt required"
    probe_lib = C.CDLL(str(args.abi.resolve()))
    probe = o.bind(probe_lib, "pqf_check_abi",
        [C.c_void_p, C.c_void_p, C.c_void_p, C.c_void_p, C.c_void_p], C.c_int)
    rng = random.Random(0xD0E70803)
    records = []
    for label, rate in (("Duet-512", 48), ("Duet-768", 136), ("Duet-1024", 96)):
        module = args.modules / "hash-08/lib" / f"lib{label}.so"
        lib = C.CDLL(str(module.resolve()))
        fn = o.bind(lib, "CryptHash",
            [C.c_int, C.c_void_p, C.c_ulonglong, C.c_void_p], C.c_int)
        checks = 0
        for offset in range(16):
            for end in (False, True):
                for bits in (0, 1, 7, 8, 448, rate * 8 - 1, rate * 8,
                             rate * 8 + 1, 2 * rate * 8 + 7, 32768):
                    for outbits in (1, 7, 8, 256, 512, 768, 1024, 1025, 2048):
                        n, m = (bits + 7) // 8, (outbits + 7) // 8
                        data = rng.randbytes(n)
                        expected = (C.c_ubyte * m)()
                        inp = (C.c_ubyte * n).from_buffer_copy(data)
                        assert fn(outbits, inp, bits, expected) == 0
                        src, dst = o.Pages(), o.Pages()
                        try:
                            ip = src.base + (2 * src.size - n - offset
                                if end else src.size + offset)
                            op = dst.base + (2 * dst.size - m - offset
                                if end else dst.size + offset)
                            C.memmove(ip, data, n)
                            assert src.protect(src.base + src.size, src.size, 1) == 0
                            before = C.string_at(dst.base + dst.size, dst.size)
                            assert probe(C.cast(fn, C.c_void_p), outbits, ip, bits, op) == 0
                            assert C.string_at(op, m) == bytes(expected)
                            assert C.string_at(ip, n) == data
                            position = op - dst.base - dst.size
                            assert C.string_at(dst.base + dst.size, dst.size) == (
                                before[:position] + bytes(expected) + before[position + m:])
                            checks += 1
                        finally:
                            src.close()
                            dst.close()
        records.append({"parameter": label, "abi_page_checks": checks,
                        "module_sha256": o.sha(module)})
        print(label, "public ABI/pages PASS", checks, flush=True)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({"status": "pass", "results": records,
        "probe_sha256": o.sha(args.abi), "driver_sha256": o.sha(Path(__file__)),
        "oracle_sha256": o.sha(Path(o.__file__))}, indent=2) + "\n")


if __name__ == "__main__":
    main()
