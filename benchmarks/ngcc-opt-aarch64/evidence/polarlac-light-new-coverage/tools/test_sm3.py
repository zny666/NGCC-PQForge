#!/usr/bin/env python3
"""Native differential proof for all SM3 overlays; artifacts stay in cache."""
import argparse
import ctypes as C
import hashlib
import json
from pathlib import Path
import random
import subprocess
from test_drng import differential as drng_differential

ROOT = Path(__file__).resolve().parents[4]
CACHE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/sm3")
BASELINE = Path("/Users/bytedance/Library/Caches/pqforge/bundled-delivery-verification-20261202/modules")
RUNNER = Path("/Users/bytedance/Library/Caches/pqforge-flexible-build/default/pqforge-ngcc")
KAT = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/ngcc_kat")


def library(path):
    lib = C.CDLL(str(path))
    for name in ("sm3hash", "pseudohash"):
        f = getattr(lib, name)
        f.argtypes = [C.c_int, C.c_void_p, C.c_ulonglong, C.c_void_p]
        f.restype = C.c_int
    lib.pseudoXOF.argtypes = [C.c_ulonglong, C.c_void_p, C.c_ulonglong, C.c_void_p]
    lib.pseudoXOF.restype = C.c_int
    return lib


def compare(ref, opt, name, n, message, bits, overlap=False):
    size = (n + 7) // 8
    buffers = [C.create_string_buffer(max(size, len(message)) + 32) for _ in range(2)]
    source = C.create_string_buffer(message)
    for lib, buf in zip((ref, opt), buffers):
        C.memset(buf, 0xA5, C.sizeof(buf))
        if overlap:
            C.memmove(buf, message, len(message))
        rc = getattr(lib, name)(n, buf if overlap else source, bits, buf)
        assert rc == 0, (name, n, bits, rc)
        assert buf.raw[size:] == (message[size:] + b"\xa5" * (C.sizeof(buf)-len(message))
                                 if overlap and len(message) > size else
                                 b"\xa5" * (C.sizeof(buf)-size)), (name, "overrun")
    assert buffers[0].raw[:size] == buffers[1].raw[:size], (name, n, bits, overlap)


def differential(ref, opt):
    rng = random.Random(0x534D33)
    message = rng.randbytes(8193)
    tests = 0
    for bits in list(range(1057)) + [4095, 4096, 4097, 65535, 65536]:
        for output_bits in (1, 255, 256, 257, 767, 1024, 1025):
            compare(ref, opt, "pseudoXOF", output_bits, message, bits)
            tests += 1
        compare(ref, opt, "sm3hash", 256, message, bits)
        tests += 1
    for bits in list(range(32)) + list(range(431, 521)) + [4095, 4096, 4097, 65535]:
        for n in (512, 768, 1024):
            compare(ref, opt, "pseudohash", n, message, bits)
            tests += 1
        compare(ref, opt, "pseudoXOF", 65537, message, bits)
        compare(ref, opt, "pseudoXOF", 1025, message, bits, overlap=True)
        tests += 2
    for bits in (0, 1, 256):
        compare(ref, opt, "pseudoXOF", 0, message, bits)
        tests += 1
    for bits in (0,1,7,8,479,480,511,512,4099):
        compare(ref,opt,"pseudoXOF",65537*256,message,bits)
        tests += 1
    for name in ("sm3hash", "pseudohash"):
        for n in (-1, 0, 255, 257, 513):
            buf = C.create_string_buffer(b"\xa5" * 128)
            assert getattr(opt, name)(n, message, 1, buf) == -4
            assert buf.raw[:128] == b"\xa5" * 128
            tests += 1
    digest = C.create_string_buffer(32)
    assert opt.sm3hash(256, b"abc", 24, digest) == 0
    assert digest.raw.hex() == "66c7f0f462eeedd9d1f2d46bdc10e4e24167c4875cf2f7a2297da02b8f4ba8e0"
    # Arbitrary starting states and distinct messages exercise every lane.
    opt.pqf_sm3_compress.argtypes = [C.c_void_p, C.c_void_p, C.c_ulonglong]
    opt.pqf_sm3_compress4.argtypes = [C.c_void_p, C.c_void_p]
    for _ in range(128):
        states = [[rng.getrandbits(32) for _ in range(8)] for _ in range(4)]
        blocks = [rng.randbytes(64) for _ in range(4)]
        state4 = (C.c_uint32 * 32)(*(states[lane][word] for word in range(8) for lane in range(4)))
        words4 = (C.c_uint32 * 64)(*(int.from_bytes(blocks[lane][word*4:word*4+4], "big")
                                   for word in range(16) for lane in range(4)))
        opt.pqf_sm3_compress4(state4, words4)
        for lane in range(4):
            scalar = (C.c_uint32 * 8)(*states[lane])
            opt.pqf_sm3_compress(scalar, blocks[lane], 1)
            assert list(scalar) == list(state4)[lane::4], ("lane", lane)
        tests += 1
    return tests


def differential_drng(ref, opt):
    rng = random.Random(0x44524E47)
    for lib in (ref, opt):
        lib.init_random_number.argtypes = [C.c_void_p, C.c_void_p, C.c_ulonglong]
        lib.get_random_number.argtypes = [C.c_void_p, C.c_void_p, C.c_ulonglong]
    tests = 0
    contexts = [C.create_string_buffer(165) for _ in range(2)]
    for seed_bytes in (0, 1, 16, 32, 48, 55, 56, 64, 128):
        seed = rng.randbytes(seed_bytes) or b"\0"
        for lib, ctx in zip((ref, opt), contexts):
            assert lib.init_random_number(ctx, seed, seed_bytes) == 0
        assert contexts[0].raw == contexts[1].raw
        for bits in (0, 1, 7, 8, 9, 255, 256, 257, 511, 512, 513,
                     767, 768, 769, 1023, 1024, 1025, 8191, 8192, 8193, 65537):
            outputs = [C.create_string_buffer((bits + 7)//8 + 32) for _ in range(2)]
            for lib, ctx, out in zip((ref, opt), contexts, outputs):
                C.memset(out, 0xA5, C.sizeof(out))
                assert lib.get_random_number(ctx, out, bits) == 0
                assert out.raw[(bits + 7)//8:] == b"\xa5" * 32
            assert outputs[0].raw == outputs[1].raw, ("DRNG", seed_bytes, bits)
            assert contexts[0].raw == contexts[1].raw, ("DRNG state", seed_bytes, bits)
            tests += 1
    for v in (b"\xff" * 55, b"\xff" * 54 + b"\xfe", rng.randbytes(55)):
        state = v + rng.randbytes(110)
        for ctx in contexts:
            C.memmove(ctx, state, 165)
        for bits in (1025, 8193, 1):
            outputs = [C.create_string_buffer((bits + 7)//8) for _ in range(2)]
            for lib, ctx, out in zip((ref, opt), contexts, outputs):
                assert lib.get_random_number(ctx, out, bits) == 0
            assert outputs[0].raw == outputs[1].raw
            assert contexts[0].raw == contexts[1].raw
            tests += 1
    return tests


def validate(module, baseline, identity, label, kat, speed):
    record = {"id": identity, "parameter": label, "module_sha256": hashlib.sha256(module.read_bytes()).hexdigest()}
    record["differential_cases"] = differential(library(baseline), library(module))
    record["drng_cases"] = differential_drng(library(baseline), library(module))
    record["drng_cases"] += drng_differential(library(baseline), library(module))
    if kat:
        outputs = []
        for name, lib in (("reference", baseline), ("assembly", module)):
            folder = CACHE / "kat" / identity / label / name
            folder.mkdir(parents=True, exist_ok=True)
            log = folder / "run.log"
            with log.open("w") as stream:
                command = [str(KAT), "--out-dir", str(folder), "--count", "100", "--timeout", "0"]
                if name == "assembly":
                    command += ["--kat-dir",str(CACHE/"kat"/identity/label/"reference")]
                run = subprocess.run(command+[str(lib)], stdout=stream, stderr=subprocess.STDOUT)
            assert (run.returncode == 2 and name == "reference" and " NOKAT " in log.read_text()) or run.returncode == 0, (identity,label,name,run.returncode)
            outputs.append({p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                            for p in folder.glob("KAT_*.txt")})
        assert outputs[0] and outputs[0] == outputs[1], ("KAT", identity, label, outputs)
        record["kat_sha256"] = outputs[1]
        record["kat_count"] = 100
    if speed:
        timings = {"reference": [], "assembly": []}
        for round_index in range(3):
            order = ("reference", "assembly") if round_index % 2 == 0 else ("assembly", "reference")
            for name in order:
                path = CACHE / f"{identity}-{label}-{name}-{round_index}.speed.json"
                subprocess.run([str(RUNNER), "speed-cpu", str(baseline if name == "reference" else module),
                                "15", str(path), "32"], check=True)
                data = json.loads(path.read_text())
                timings[name].extend(data.get("cpu_measurements", data["measurements"]))
        import statistics
        record["speedup"] = {op: statistics.median(r[op] for r in timings["reference"]) /
                            statistics.median(r[op] for r in timings["assembly"])
                            for op in timings["reference"][0]}
    return record


def main():
    global CACHE
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--id", action="append")
    parser.add_argument("--kat", action="store_true")
    parser.add_argument("--speed", action="store_true")
    parser.add_argument("--cache", type=Path, default=CACHE / "out")
    args = parser.parse_args()
    if not args.cache.resolve().is_relative_to(CACHE.resolve()):
        parser.error("test artifacts must stay under the SM3 cache")
    CACHE = args.cache
    CACHE.mkdir(parents=True, exist_ok=True)
    results = []
    for identity in args.id or ("kem-11", "kem-34", "kem-29"):
        config = json.loads((ROOT / "vendor/ngcc-opt-aarch64" / identity / "implementation.json").read_text())
        for label in config["parameters"]:
            relative = Path(identity) / "lib" / f"lib{label}.so"
            row = validate(CACHE / "modules" / relative, BASELINE / relative,
                           identity, label, args.kat, args.speed)
            results.append(row)
            print(json.dumps(row), flush=True)
            (CACHE / "proof.json").write_text(json.dumps(results, indent=2) + "\n")


if __name__ == "__main__":
    main()
