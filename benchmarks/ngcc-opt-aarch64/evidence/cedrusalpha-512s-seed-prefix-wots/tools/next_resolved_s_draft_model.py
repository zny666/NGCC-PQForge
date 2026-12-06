"""Header-specific reuse proof for existing ReSolveD 160/256 acceleration.

Direct Python coordinator: compiler subprocesses and the integer/native model
acquire the existing four-worker budget separately. No main or table mutation.
"""
import ctypes as CT
import json
import mmap
from pathlib import Path
import random
import re
import shlex
import sys
from next_pair import H, R, budget, run, save, sha

base = R / "vendor/ngcc-opt-aarch64/sign-21"
sys.path.insert(0, str(base / "tests"))
from protocol_oracle import aes
from math_oracle import MOD, ABI_BYTES, RHS_BITS, multiply
sys.path.insert(0, str(H.parent / "breadth-r06"))
from parent_signature_api import Buffer


class EndPage:
    """Exact-length trailing guard, including empty and multiple-page buffers."""
    def __init__(self, data):
        self.length = len(data)
        page = mmap.PAGESIZE
        body = max(page, ((self.length + page - 1) // page) * page)
        self.mapping = mmap.mmap(-1, body + page,
            prot=mmap.PROT_READ | mmap.PROT_WRITE)
        self.anchor = CT.c_char.from_buffer(self.mapping)
        self.base = CT.addressof(self.anchor)
        self.guard = self.base + body
        self.libc = CT.CDLL(None)
        self.libc.mprotect.argtypes = [CT.c_void_p, CT.c_size_t, CT.c_int]
        self.libc.mprotect.restype = CT.c_int
        assert self.libc.mprotect(self.guard, page, 0) == 0
        self.pointer = CT.c_void_p(self.guard - self.length)
        if data:
            CT.memmove(self.pointer, data, self.length)

    def bytes(self):
        return CT.string_at(self.pointer, self.length)

    def close(self):
        assert self.libc.mprotect(self.guard, mmap.PAGESIZE,
            mmap.PROT_READ | mmap.PROT_WRITE) == 0
        del self.anchor
        self.mapping.close()


def model(dest, csp):
    libraries = [CT.CDLL(str(dest / (side + ".dylib")))
                 for side in ("reference", "fused")]
    for lib in libraries:
        for name, types in {
            "enc": [CT.c_void_p, CT.c_void_p, CT.c_void_p, CT.c_uint],
            "prg": [CT.c_void_p, CT.c_void_p, CT.c_uint32, CT.c_void_p,
                    CT.c_uint, CT.c_size_t],
            "tccr_hash": [CT.c_void_p] * 4 + [CT.c_uint],
        }.items():
            getattr(lib, name).argtypes = types
            getattr(lib, name).restype = None
    for n, expected in (
        (24, "dda97ca4864cdfe06eaf70a0ec0d7191"),
        (32, "8ea2b7ca516745bfeafc49904b496089"),
    ):
        assert aes(bytes(range(n)), bytes.fromhex(
            "00112233445566778899aabbccddeeff")) == bytes.fromhex(expected)
    rng = random.Random(0x521075 + csp)
    keybytes, n = (24 if csp == 160 else 32), csp // 8
    records, guarded = [], []

    def exercise(op, inputs, expected, tweak=0, alias=None):
        for side, lib in zip(("reference", "fused"), libraries):
            args = [Buffer(len(data), data, offset=(len(records) % 16))
                    for data in inputs]
            out = args[alias] if alias is not None else Buffer(
                len(expected), offset=(len(records) + 7) % 16)
            if op == "enc":
                lib.enc(args[0].pointer, args[1].pointer, out.pointer, csp)
            elif op == "prg":
                lib.prg(args[0].pointer, args[1].pointer, tweak, out.pointer,
                        csp, len(expected))
            else:
                lib.tccr_hash(*(arg.pointer for arg in args), out.pointer, csp)
            assert out.bytes() == expected, (side, op, len(records), alias)
            for i, (arg, data) in enumerate(zip(args, inputs)):
                if i != alias:
                    assert arg.bytes() == data
            records.append(dict(side=side, op=op, size=len(expected), alias=alias))

    for case in range(16):
        key = bytes(rng.randrange(256) for _ in range(keybytes))
        pt = bytes(rng.randrange(256) for _ in range(16))
        expected = aes(key, pt)
        exercise("enc", [key, pt], expected)
        exercise("enc", [key, pt], expected, alias=1)
    lengths = (0, 1, 15, 16, 17, 31, 32, 33, 63, 64, 65, 4095, 4096, 4113)
    key = bytes(range(n))
    iv = bytes(range(15))
    padded = key + bytes(keybytes - n)
    # All repeated counters are intentional: the reference wraps one byte.
    blocks = [aes(padded, iv + bytes([i])) for i in range(256)]
    for tweak in (0, 1, 254, 255, 256, 0xffffffff):
        for length in lengths:
            expected = b"".join(blocks[(tweak + i) & 255]
                                for i in range((length + 15) // 16))[:length]
            exercise("prg", [key, iv], expected, tweak=tweak)
    for case in range(24):
        x = bytes(rng.randrange(256) for _ in range(n))
        s = bytes(rng.randrange(256) for _ in range(n))
        iv = bytes(rng.randrange(256) for _ in range(15))
        xb = bytes(a ^ b for a, b in zip(x, s))
        k = xb[15:] + iv
        k += bytes(keybytes - len(k))
        expected = b"".join(bytes(a ^ b for a, b in zip(
            aes(k, bytes([i]) + xb[:15]), bytes([i]) + xb[:15]))
            for i in range(2))[:n]
        for alias in (None, 0, 1):
            exercise("tccr", [x, s, iv], expected, alias=alias)
    # EndPage places the end of each exact allocation against PROT_NONE.
    for side, lib in zip(("reference", "fused"), libraries):
        for length in lengths:
            pages = [EndPage(data) for data in (key, bytes(range(15)), bytes(length))]
            try:
                lib.prg(pages[0].pointer, pages[1].pointer, 255,
                        pages[2].pointer, csp, length)
                expected = b"".join(blocks[(255 + i) & 255]
                    for i in range((length + 15) // 16))[:length]
                assert pages[2].bytes() == expected
                assert pages[0].bytes() == key
                assert pages[1].bytes() == bytes(range(15))
            finally:
                for page in pages:
                    page.close()
            guarded.append(dict(side=side, length=length, trailing_guard=True))
    bridge = CT.CDLL(str(dest / "bridge.dylib"))
    bridge.pqf_open.argtypes, bridge.pqf_open.restype = [CT.c_char_p], CT.c_int
    bridge.pqf_mul.argtypes = [CT.c_uint, CT.c_int] + [CT.c_void_p] * 3
    bridge.pqf_mul.restype = CT.c_int
    bridge.pqf_field_size.argtypes = [CT.c_uint]
    bridge.pqf_field_size.restype = CT.c_size_t
    fields = {}
    for side in ("reference", "fused"):
        assert bridge.pqf_open(str(dest / (side + ".dylib")).encode()) == 0
        counts = {}
        for bits in MOD:
            assert bridge.pqf_field_size(bits) == ABI_BYTES[bits]
            width, rhs = bits // 8, RHS_BITS.get(bits, bits)
            count = 0

            def check(a, b, narrow=0):
                nonlocal count
                bw = 8 if narrow else rhs // 8
                expected = multiply(a, b, bits).to_bytes(width, "little")
                for alias in (None, 0, 1):
                    lhs = Buffer(width, a.to_bytes(width, "little"), offset=1)
                    right = Buffer(max(width, bw) if alias == 1 else bw,
                        b.to_bytes(bw, "little") +
                        bytes(max(width, bw) - bw if alias == 1 else 0), offset=7)
                    output = (lhs if alias == 0 else right if alias == 1 else
                              Buffer(width, offset=15))
                    assert bridge.pqf_mul(bits, narrow, lhs.pointer, right.pointer,
                                          output.pointer) == 0
                    observed = output.bytes()
                    assert observed[:width] == expected, (side, bits, a, b, alias)
                    if alias != 0:
                        assert lhs.bytes() == a.to_bytes(width, "little")
                    if alias != 1:
                        assert right.bytes() == b.to_bytes(bw, "little")
                    count += 1
            edge = [0, 1, (1 << bits) - 1, 1 << (bits - 1)]
            for a in edge:
                for b in (0, 1, (1 << rhs) - 1, 1 << (rhs - 1)):
                    check(a, b)
            exponents = range(bits) if bits in (64, 160, 256) else (
                0, 1, 31, 32, 63, rhs - 1)
            for i in exponents:
                for j in exponents:
                    check(1 << i, 1 << j)
            for _ in range(64):
                check(rng.getrandbits(bits), rng.getrandbits(rhs))
                if bits in (128, 160, 192, 256):
                    check(rng.getrandbits(bits), rng.getrandbits(64), 1)
            counts[str(bits)] = count
        fields[side] = counts
    return dict(status="PASS", csp=csp, protocol_records=records,
        guarded_prg_records=guarded, integer_field_checks=fields,
        full_api_acceptance_pending=True,
        scope="Exact-header component modules; independent AES/PRG/TCCR, offset guards, supported aliases, exact-length PRG trailing guard pages; nine binary fields with header-typed aggregate bridge.",
        limitations="Draft components only; no signature, KAT, timing, main publication, sanitizer or independent assembly ABI claim.")


def main():
    assert len(sys.argv) == 2 and sys.argv[1] in ("160", "256")
    csp = int(sys.argv[1])
    parameter = f"ReSolveD-alpha-{csp}s"
    ref = R / "vendor/ngcc/sign-21/Implementations/Reference_Implementation" / parameter
    fast = ref.with_name(f"ReSolveD-alpha-{csp}f")
    equal = {}
    for filename in (
        "fields.c", "enc.c", "prg.c", "tccr.c", "fields.h", "enc.h", "prg.h",
        "tccr.h", "instances.h", "parameters.h", "endian_compat.h", "utils.h",
    ):
        assert (ref / filename).read_bytes() == (fast / filename).read_bytes()
        equal[filename] = sha(ref / filename)
    dest = H / f"resolved{csp}s-draft"
    dest.mkdir()
    for filename in ("fields.c", "enc.c", "prg.c", "tccr.c", "aes_batch.h"):
        (dest / filename).write_bytes((base / "glue" / filename).read_bytes())
    dependencies = {}
    for side in ("reference", "fused"):
        sources = [(ref if side == "reference" else dest) / filename
                   for filename in ("fields.c", "enc.c", "prg.c", "tccr.c")]
        sources.append(ref / "utils.c")
        args = ["clang", "-O2", "-std=gnu11", "-march=armv8.2-a+crypto",
                "-I" + str(ref), *sources]
        run(dest, side + "-link", [*args, "-dynamiclib", "-o", dest / (side + ".dylib")])
        run(dest, side + "-dependencies", [*args, "-M", "-MT", "proof"])
        text = (dest / (side + "-dependencies.log")).read_text().replace("\\\n", "")
        for rule in re.split(r"(?:^|\n)[^\n:]+:\s*", text)[1:]:
            for item in shlex.split(rule):
                path = Path(item)
                path = (path if path.is_absolute() else dest / path).resolve()
                assert path.is_file(), str(path)
                dependencies[str(path)] = sha(path)
    run(dest, "bridge-link", ["clang", "-O2", "-std=gnu11",
        "-I" + str(ref), "-dynamiclib", base / "tests/field_bridge.c",
        "-o", dest / "bridge.dylib"])
    with budget.slot():
        result = model(dest, csp)
    result.update(parameter=parameter, coordinator_sha256=sha(__file__),
        reference_fast_small_equal_sha256=equal,
        compiler_dependencies=dependencies,
        source_sha256={filename: sha(dest / filename) for filename in
                       ("fields.c", "enc.c", "prg.c", "tccr.c", "aes_batch.h")},
        libraries={side: sha(dest / (side + ".dylib"))
                   for side in ("reference", "fused", "bridge")})
    save(dest / "component-model-verification.json", result)
    print(json.dumps(dict(status="PASS", parameter=parameter,
        protocol_checks=len(result["protocol_records"]),
        guarded_prg=len(result["guarded_prg_records"]),
        field_checks=result["integer_field_checks"],
        full_api_acceptance_pending=True)), flush=True)


if __name__ == "__main__":
    main()
