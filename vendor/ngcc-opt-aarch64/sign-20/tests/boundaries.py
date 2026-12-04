"""Check QingLuan XOF wrap, ABI, deterministic signatures and rejection paths."""
import argparse
import ctypes as C
import hashlib
import json
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--baseline", type=Path, required=True)
parser.add_argument("--optimized", type=Path, required=True)
parser.add_argument("--abi-probe", type=Path, required=True)
parser.add_argument("--output", type=Path, required=True)
args = parser.parse_args()
args.output.mkdir(parents=True, exist_ok=False)
probe = C.CDLL(str(args.abi_probe)).pqf_check_abi
probe.argtypes = [C.c_void_p] * 5
probe.restype = C.c_int
records = []


def buffer(length):
    result = C.create_string_buffer(length + 16)
    C.memset(result, 0xa5, C.sizeof(result))
    return result


def checked(buf, length):
    assert buf.raw[length:] == b"\xa5" * 16, "output guard"
    return buf.raw[:length]


for level in (128, 256, 384, 512):
    width, pipes = level // 4, level // 128
    label = f"QingLuan-{level}"
    module_paths = [root / "sign-20/lib" / f"lib{label}.so"
                    for root in (args.baseline, args.optimized)]
    libs = [C.CDLL(str(path)) for path in module_paths]

    class Hash(C.Structure):
        _fields_ = [("state", (C.c_uint32 * 8) * pipes),
                    ("buf", (C.c_ubyte * 64) * pipes),
                    ("buf_pos", C.c_size_t), ("msg_len", C.c_uint64)]

    class OriginalXof(C.Structure):
        _fields_ = [("buf", C.c_void_p), ("len", C.c_size_t), ("cap", C.c_size_t),
                    ("key", C.c_ubyte * width), ("counter", C.c_uint32),
                    ("cache", C.c_ubyte * 32), ("cache_pos", C.c_ubyte),
                    ("finalized", C.c_ubyte)]

    class OptimizedXof(C.Structure):
        _fields_ = [("absorb", Hash), ("key", C.c_ubyte * width),
                    ("prefix", C.c_uint32 * 8), ("tail", C.c_ubyte * 64),
                    ("counter", C.c_uint32), ("cache", C.c_ubyte * 128),
                    ("cache_pos", C.c_size_t), ("finalized", C.c_ubyte)]

    for lib in libs:
        for name, count in (("xof_init", 1), ("xof_finalize", 1)):
            getattr(lib, name).argtypes = [C.c_void_p] * count
            getattr(lib, name).restype = None
        for name in ("xof_absorb", "xof_squeeze", "hash_digest", "sm3"):
            getattr(lib, name).argtypes = [C.c_void_p, C.c_void_p, C.c_size_t]
            getattr(lib, name).restype = None
        lib.sm3.argtypes = [C.c_void_p, C.c_size_t, C.c_void_p]
        lib.ngcc_seed.argtypes = [C.c_void_p, C.c_ulonglong]
        lib.ngcc_seed.restype = C.c_int
        lib.sig_keygen.argtypes = [C.c_void_p] * 4
        lib.sig_sign.argtypes = [C.c_void_p, C.c_ulonglong, C.c_void_p,
                                C.c_ulonglong, C.c_void_p, C.c_void_p]
        lib.sig_verify.argtypes = [C.c_void_p, C.c_ulonglong, C.c_void_p,
                                  C.c_ulonglong, C.c_void_p, C.c_ulonglong]
        for name in ("sig_keygen", "sig_sign", "sig_verify"):
            getattr(lib, name).restype = C.c_int
        for name in ("pk", "sk", "sn"):
            fn = getattr(lib, f"sig_get_{name}_len_bytes")
            fn.argtypes, fn.restype = [], C.c_ulonglong
    xof_cases = 0
    for start in (254, 65534, 0xfffffffe, 0xffffffff):
        observed = []
        for lib, cls, cache_size in zip(libs, (OriginalXof, OptimizedXof), (32, 128)):
            ctx = cls()
            seed = bytes(range(119))
            lib.xof_init(C.byref(ctx))
            lib.xof_absorb(C.byref(ctx), seed, len(seed))
            lib.xof_finalize(C.byref(ctx))
            ctx.counter, ctx.cache_pos = start, cache_size
            output = bytearray()
            for amount in (1, 31, 0, 33, 64, 128):
                out = buffer(amount)
                lib.xof_squeeze(C.byref(ctx), out, amount)
                output.extend(checked(out, amount))
            key = bytes(ctx.key)
            expected = bytearray()
            for offset in range(9):
                data = key + ((start + offset) & 0xffffffff).to_bytes(4, "big")
                digest = buffer(32)
                libs[0].sm3(data, len(data), digest)
                expected.extend(checked(digest, 32))
            assert bytes(output) == bytes(expected[:257]), (label, "counter", start)
            observed.append(bytes(output))
        assert observed[0] == observed[1]
        xof_cases += 1

    lengths = [[getattr(lib, f"sig_get_{x}_len_bytes")() for x in ("pk", "sk", "sn")]
               for lib in libs]
    assert lengths[0] == lengths[1]
    pkl, skl, sigl = lengths[0]
    transcript = []
    protocol_cases = 0
    prior = None
    for seed_index in (0, 1, 0):
        seed = bytes((i * 17 + seed_index) & 255 for i in range(64))
        message = bytes((i * 13 + seed_index) & 255 for i in range(65))
        observed = []
        for lib in libs:
            assert lib.ngcc_seed(seed, len(seed)) == 0
            pk, sk, signature = buffer(pkl), buffer(skl), buffer(sigl)
            pl, sl, snl = C.c_ulonglong(pkl), C.c_ulonglong(skl), C.c_ulonglong(sigl)
            assert lib.sig_keygen(pk, C.byref(pl), sk, C.byref(sl)) == 0
            assert lib.sig_sign(sk, skl, message, len(message), signature, C.byref(snl)) == 0
            assert [pl.value, sl.value, snl.value] == lengths[0]
            assert lib.sig_verify(pk, pkl, signature, sigl, message, len(message)) == 0
            row = [checked(pk, pkl), checked(sk, skl), checked(signature, sigl)]
            for position in (0, sigl // 2, sigl - 1):
                damaged = bytearray(row[2])
                damaged[position] ^= 1
                assert lib.sig_verify(pk, pkl, bytes(damaged), sigl, message, len(message)) != 0
            for length in (0, 1, sigl - 1, sigl + 1):
                assert lib.sig_verify(pk, pkl, signature, length, message, len(message)) != 0
            changed_message = bytes([message[0] ^ 1]) + message[1:]
            assert lib.sig_verify(pk, pkl, signature, sigl, changed_message, len(message)) != 0
            if prior is not None and seed_index == 1:
                assert lib.sig_verify(pk, pkl, prior, sigl, message, len(message)) != 0
            observed.append(row)
        assert observed[0] == observed[1], (label, "signature bytes")
        transcript.append(observed[0])
        prior = observed[0][2]
        protocol_cases += 9
    assert transcript[0] == transcript[2], (label, "seed reset")

    message = C.create_string_buffer(bytes(range(64)))
    digest = buffer(width)
    assert probe(C.cast(libs[1].hash_digest, C.c_void_p),
                 C.addressof(digest), C.addressof(message), 64, 0) == 0
    for length in (0, 1, 15, 16, 17, 293, 512):
        a = C.create_string_buffer(bytes([255]) * length)
        b = C.create_string_buffer(bytes([126]) * length)
        assert probe(C.cast(libs[1].pqf_qing_dot, C.c_void_p),
                     C.addressof(a), C.addressof(b), length, 0) == 0
        matrix = C.create_string_buffer(bytes([127]) * (4 * length))
        sums = (C.c_uint32 * 4)()
        assert probe(C.cast(libs[1].pqf_qing_dot4, C.c_void_p),
                     C.addressof(sums), C.addressof(matrix), C.addressof(b), length) == 0
    records.append({"parameter": label, "status": "pass", "xof_wrap_cases": xof_cases,
                    "protocol_cases": protocol_cases, "abi_cases": 15,
                    "module_sha256": [hashlib.sha256(path.read_bytes()).hexdigest()
                                      for path in module_paths],
                    "transcript_sha256": hashlib.sha256(
                        b"".join(part for row in transcript for part in row)).hexdigest()})
    print(label, "PASS XOF wrap, protocol bytes, signature rejection and ABI", flush=True)
    (args.output / "results.json").write_text(json.dumps(records, indent=2) + "\n")
