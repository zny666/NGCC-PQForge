#!/usr/bin/env python3
"""Differential API and XOF tests; write evidence only to an external cache."""
import argparse
import ctypes
import hashlib
import json
from pathlib import Path
import random


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--baseline", type=Path, required=True)
    p.add_argument("--optimized", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--id", choices=("hash-03", "hash-05", "hash-13"), default="hash-03")
    args = p.parse_args()
    identity = args.id
    directory = Path(__file__).parent.parent / identity
    config = json.loads((directory / "implementation.json").read_text())
    rng = random.Random(0x4D3450524F)
    records = []
    lengths = sorted(set(range(257)) | {
        edge + d for edge in (256, 512, 736, 768, 1024, 1472, 1536, 2048, 4096, 8192)
        for d in (-9, -8, -7, -1, 0, 1, 7, 8, 9)
    } | {rng.randrange(16385) for _ in range(128)})
    for parameter in config["parameters"]:
        relative = Path(identity) / "lib" / f"lib{parameter}.so"
        basepath, optpath = args.baseline / relative, args.optimized / relative
        base, opt = ctypes.CDLL(str(basepath)), ctypes.CDLL(str(optpath))
        for lib in (base, opt):
            lib.CryptHash.argtypes = [ctypes.c_int, ctypes.c_void_p,
                                      ctypes.c_ulonglong, ctypes.c_void_p]
            lib.CryptHash.restype = ctypes.c_int
        bits = int(parameter.split("_")[-1] if "_" in parameter else parameter.split("-")[-1])
        checks = 0
        digest = hashlib.sha256()
        for length in lengths:
            for pattern in (0, 255, None):
                data = bytes([pattern]) * (length // 8 + 1) if pattern is not None else rng.randbytes(length // 8 + 1)
                msg = ctypes.create_string_buffer(data)
                before = msg.raw
                outputs = []
                for lib in (base, opt):
                    out = ctypes.create_string_buffer(b"\xa5" * (bits // 8 + 32), bits // 8 + 32)
                    rc = lib.CryptHash(bits, msg, length, ctypes.byref(out, 16))
                    assert out.raw[:16] == b"\xa5" * 16 and out.raw[-16:] == b"\xa5" * 16
                    assert msg.raw == before
                    outputs.append((rc, out.raw[16:-16]))
                assert outputs[0] == outputs[1], (parameter, length, pattern, outputs)
                digest.update(outputs[0][1])
                checks += 1
        if identity != "hash-05":
            for b, msg, length, out in ((bits, None, 0, True), (bits, None, 1, True),
                                       (0, None, 0, True), (bits, None, 0, False)):
                results = []
                for lib in (base, opt):
                    target = ctypes.create_string_buffer(128) if out else None
                    results.append((lib.CryptHash(b, msg, length, target), target.raw if target else None))
                assert results[0] == results[1]
                checks += 1
        if identity == "hash-03":
            for lib in (base, opt):
                lib.C_HASH_LDXOF.argtypes = [ctypes.c_int, ctypes.c_void_p, ctypes.c_uint64,
                                            ctypes.c_uint32, ctypes.c_void_p]
                lib.C_HASH_LDXOF.restype = ctypes.c_size_t
            for length in (0, 1, 7, 8, 447, 1471):
                for size in (0, 1, 183, 184, 185, 368, 513):
                    msg = ctypes.create_string_buffer(rng.randbytes(184))
                    outputs = []
                    for lib in (base, opt):
                        out = ctypes.create_string_buffer(b"\xa5" * (size + 32), size + 32)
                        rc = lib.C_HASH_LDXOF(bits, msg, length, size, ctypes.byref(out, 16))
                        assert out.raw[:16] == b"\xa5" * 16 and out.raw[-16:] == b"\xa5" * 16
                        outputs.append((rc, out.raw))
                    assert outputs[0] == outputs[1], (parameter, "XOF", length, size)
                    checks += 1
        records.append({"parameter": parameter, "checks": checks, "status": "pass",
                        "output_digest": digest.hexdigest(),
                        "baseline_sha256": hashlib.sha256(basepath.read_bytes()).hexdigest(),
                        "optimized_sha256": hashlib.sha256(optpath.read_bytes()).hexdigest()})
        print(parameter, checks, "pass", flush=True)
    assert not args.output.resolve().is_relative_to(Path("/Users/bytedance/dev"))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({"schema": 1, "id": identity, "results": records}, indent=2) + "\n")


if __name__ == "__main__":
    main()
