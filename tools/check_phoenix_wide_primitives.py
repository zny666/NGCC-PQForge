#!/usr/bin/env python3
"""Check the experimental expansion and complete hash outputs against OpenSSL."""
import argparse
import ctypes as C
import hashlib
import json
from pathlib import Path
import subprocess


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--trial", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    openssl = "/opt/homebrew/opt/openssl@3/bin/openssl"
    def digest(data, key=None):
        command = [openssl, "dgst", "-sm3", "-binary"]
        if key is not None:
            command += ["-mac", "HMAC", "-macopt", "hexkey:" + key.hex()]
        return subprocess.run(command, input=data, capture_output=True, check=True).stdout
    def mgf(data, length):
        return b"".join(digest(data + i.to_bytes(4, "big"))
                        for i in range((length + 31) // 32))[:length]
    def expand(domain, hashed, n):
        return mgf(b"PQForge/Phoenix/SM3Wide/v1/" + domain +
                   n.to_bytes(2, "big") + hashed, n)
    def array(data):
        return (C.c_ubyte * max(1, len(data))).from_buffer_copy(data or b"\0")
    def guarded(n):
        output = (C.c_ubyte * (n + 32))(*([0xa5] * (n + 32)))
        return output, C.cast(C.byref(output, 16), C.c_void_p)
    def check(output, expected):
        assert bytes(output)[:16] == b"\xa5" * 16
        assert bytes(output)[-16:] == b"\xa5" * 16
        assert bytes(output)[16:-16] == expected
    build = json.loads((a.trial / "build.json").read_text())
    rows = []
    for module in build["candidates"][0]["libraries"]:
        path = Path(module)
        n = int(path.name.split("-")[2][:-1]) // 8
        class Context(C.Structure):
            _fields_ = [("pub", C.c_ubyte * n), ("sk", C.c_ubyte * n),
                        ("state", C.c_ubyte * 40),
                        ("rc512", (C.c_uint64 * 8) * 10),
                        ("rc256", (C.c_uint32 * 8) * 10)]
        lib = C.CDLL(str(path))
        pub = bytes((j * 7 + 3) & 255 for j in range(n))
        sk = bytes((j * 11 + 13) & 255 for j in range(n))
        ctx = Context()
        ctx.pub[:] = pub
        ctx.sk[:] = sk
        lib.SPX_initialize_hash_function.argtypes = [C.c_void_p]
        lib.SPX_initialize_hash_function(C.byref(ctx))
        lib.pqforge_sm3wide_expand.argtypes = [C.c_void_p, C.c_void_p, C.c_char_p]
        lib.mgf1_sm3.argtypes = [C.c_void_p, C.c_ulong, C.c_void_p, C.c_ulong]
        lib.SPX_prf_addr.argtypes = [C.c_void_p, C.c_void_p, C.c_void_p]
        lib.SPX_thash.argtypes = [C.c_void_p, C.c_void_p, C.c_uint,
                                  C.c_void_p, C.c_void_p]
        lib.thash_fin.argtypes = [C.c_void_p, C.c_void_p, C.c_uint,
                                      C.c_void_p, C.c_void_p, C.c_void_p]
        lib.SPX_gen_message_random.argtypes = [C.c_void_p, C.c_void_p, C.c_void_p,
                                              C.c_void_p, C.c_ulonglong, C.c_void_p]
        counts = dict.fromkeys(("expand", "mgf", "prf", "thash", "thash_fin", "hmac"), 0)
        for domain in (b"PRF", b"R", b"THASH"):
            hashed = digest(b"independent fixed expansion input")
            output, pointer = guarded(n)
            lib.pqforge_sm3wide_expand(pointer, array(hashed), domain)
            check(output, expand(domain, hashed, n))
            counts["expand"] += 1
        for length in (0, 1, 55, 56, 63, 64, 65, 119, 120, 127, 128, 129, 255):
            message = bytes((j * 19 + 11) & 255 for j in range(length))
            for size in (0, 1, 31, 32, 33, 48, 64, 65):
                output, pointer = guarded(size)
                lib.mgf1_sm3(pointer, size, array(message), length)
                check(output, mgf(message, size))
                counts["mgf"] += 1
            optrand = bytes((j + 29) & 255 for j in range(n))
            output, pointer = guarded(n)
            lib.SPX_gen_message_random(pointer, array(sk), array(optrand),
                                      array(message), length, C.byref(ctx))
            check(output, expand(b"R", digest(optrand + message, sk), n))
            counts["hmac"] += 1
        addr = (C.c_uint32 * 8)(*range(8))
        addr_bytes = bytes(addr)
        prefix = pub + b"\0" * (64 - n)
        output, pointer = guarded(n)
        lib.SPX_prf_addr(pointer, C.byref(ctx), addr)
        check(output, expand(b"PRF", digest(prefix + addr_bytes + sk), n))
        counts["prf"] += 1
        for blocks in (1, 2, 3, 17):
            data = bytes((j * 23 + 17) & 255 for j in range(n * blocks))
            mask = bytes((j * 3 + 31) & 255 for j in range(n * blocks))
            output, pointer = guarded(n)
            lib.SPX_thash(pointer, array(data), blocks, C.byref(ctx), addr)
            check(output, expand(b"THASH", digest(prefix + addr_bytes + data), n))
            counts["thash"] += 1
            output, pointer = guarded(n)
            lib.thash_fin(pointer, array(data), blocks, C.byref(ctx), addr, array(mask))
            mixed = bytes(x ^ y for x, y in zip(data, mask))
            check(output, expand(b"THASH", digest(prefix + addr_bytes + mixed), n))
            counts["thash_fin"] += 1
        rows.append({"module": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                     "status": "PASS", "oracle_matches": counts,
                     "output_canaries": "PASS", "experimental": True})
        print(f"{path.name}: OpenSSL primitive oracle PASS {sum(counts.values())} cases", flush=True)
    if len(rows) != 4:
        raise ValueError("expected four experimental instances")
    a.output.write_text(json.dumps({"status": "PASS", "modules": rows,
        "oracle": subprocess.check_output([openssl, "version"], text=True).strip()}, indent=2) + "\n")


if __name__ == "__main__":
    main()
