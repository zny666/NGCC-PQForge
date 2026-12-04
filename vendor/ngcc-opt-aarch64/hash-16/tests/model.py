"""Independent integer LLH model, arbitrary rounds, guards and offsets."""
import argparse
import ctypes as C
import hashlib
import json
from pathlib import Path
import random
import re

FAMILIES = ((4,9,18,23), (8,1,22,15), (12,17,6,3),
            (20,5,10,19), (0,21,14,11), (16,13,2,7))
REPO = Path("/Users/bytedance/dev/PQForge")


def unpack(data, width):
    step = 16 if width == 96 else width // 8
    return [int.from_bytes(data[i:i+4], "little") << 64 |
            int.from_bytes(data[i+8:i+16], "little") if width == 96 else
            int.from_bytes(data[i:i+step], "little") for i in range(0, len(data), step)]


def model(state, constants, width, sigma):
    mask = (1 << width) - 1
    for rc in constants:
        t = [0] * 24
        for column in range(4):
            for row in range(6):
                index = column + row * 4
                t[index] = (state[index] ^ state[column+((row+2)%6)*4] ^
                    (state[column+((row+1)%6)*4] & state[column+((row+3)%6)*4]))
                if row in (0,1,3,4):
                    t[index] ^= mask
        state = [t[a] ^ t[b] ^ t[c] ^ t[d] ^ t[source]
                 for a,b,c,d in FAMILIES for source in (a,b,c,d)]
        state = [((value << rotation) | (value >> (width-rotation))) & mask
                 for value, rotation in zip(state, sigma)]
        state[23] ^= rc
    return state


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--build", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--parameter", action="append")
    parser.add_argument("--abi-probe", type=Path, default=Path(
        "/Users/bytedance/Library/Caches/pqforge-arm-optimization/"
        "round2-resume/hash-09/validation02/abi.so"))
    args = parser.parse_args()
    rng = random.Random(0x16A64)
    results = []
    checker = C.CDLL(str(args.abi_probe)).pqf_check_abi
    checker.argtypes = [C.c_void_p] * 5
    checker.restype = C.c_int
    for label in args.parameter or ("LLH-256", "LLH-512", "LLH-768", "LLH-1024"):
        width = int(label.split("-")[1]) // 8
        rounds = 8 + width // 32 * 8
        step = 16 if width == 96 else width // 8
        size = 24 * step
        library = args.build / "modules/hash-16/lib" / f"lib{label}.so"
        core = getattr(C.CDLL(str(library)), f"pqf_llh{width}")
        core.argtypes = [C.c_void_p, C.c_void_p, C.c_uint]
        core.restype = None
        text = (REPO / f"vendor/ngcc-opt-aarch64/hash-16/{label}/llh_core.c").read_text()
        sigma = list(map(int, re.search(r"SIGMA\[ROWS\] = \{([^}]+)", text)[1].replace(",", " ").split()))
        count = 0
        digests = []
        for offset in range(16):
            for trial in range(12):
                data = (bytes(size) if trial == 0 else bytes([255]) * size if trial == 1
                        else rng.randbytes(size))
                constant_data = rng.randbytes(rounds*step)
                constants = C.create_string_buffer(constant_data)
                for n in sorted({1,2,3,4,rounds//2,rounds-1,rounds}):
                    raw = C.create_string_buffer(b"\xa5"*(32+offset)+data+b"\xa5"*32)
                    expected = model(unpack(data,width), unpack(constant_data[:n*step],width), width,sigma)
                    core(C.addressof(raw)+32+offset, constants, n)
                    actual = raw.raw[:-1]
                    assert actual[:32+offset] == b"\xa5"*(32+offset)
                    assert actual[32+offset+size:] == b"\xa5"*32
                    got = actual[32+offset:32+offset+size]
                    assert unpack(got,width) == expected, (label,offset,trial,n)
                    digests.append(hashlib.sha256(got).hexdigest())
                    count += 1
        state = C.create_string_buffer(size)
        assert checker(core, state, constants, C.c_void_p(rounds), None) == 0
        results.append({"parameter":label,"status":"pass","model_checks":count,
                        "output_sha256": hashlib.sha256("".join(digests).encode()).hexdigest(),
                        "model_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                        "sigma_source_sha256": hashlib.sha256(text.encode()).hexdigest(),
                        "module_sha256":hashlib.sha256(library.read_bytes()).hexdigest()})
        print(label,count,"arbitrary round/constant model PASS",flush=True)
    args.output.write_text(json.dumps({"status":"pass","results":results},indent=2)+"\n")


if __name__ == "__main__":
    main()
