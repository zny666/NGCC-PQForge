"""Byte-exact arithmetic, bit-string hash/XOF and stateful DRNG comparison."""
import argparse
import ctypes as C
import hashlib
import json
from pathlib import Path
import random

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("--baseline", type=Path, required=True)
p.add_argument("--optimized", type=Path, required=True)
p.add_argument("--output", type=Path, required=True)
p.add_argument("--trials", type=int, default=1000)
a = p.parse_args()
rng = random.Random(0xADCE0103)
counts = {}
digest = hashlib.sha256()

def equal(x, y, tag):
    assert bytes(x) == bytes(y), tag
    digest.update(bytes(x))
    counts[tag] = counts.get(tag, 0) + 1

for mode, n, q in ((128, 256, 3329), (256, 256, 3329), (512, 512, 7681)):
    paths = [root / f"kex-01/lib/libADKEX-{mode}.so" for root in (a.baseline, a.optimized)]
    libs = [C.CDLL(str(path)) for path in paths]
    poly = C.c_int16 * n
    for trial in range(a.trials):
        values = [rng.randrange(-q+1, q) for _ in range(n)]
        if trial < 8:
            values = [[0, 1, -1, q-1, 1-q, 32767, -32768, q][trial]] * n
        for name in ("DKE_ntt", "DKE_invntt", "DKE_poly_reduce",
                     "DKE_poly_reduce_center", "DKE_poly_tomont", "DKE_poly_ntt"):
            buffers = [poly(*values), poly(*values)]
            for lib, buf in zip(libs, buffers):
                getattr(lib, name)(buf)
            equal(*buffers, f"{mode}/{name}")
        av = poly(*[rng.randrange(-q//2, q//2) for _ in range(n)])
        bv = poly(*[rng.randrange(-q//2, q//2) for _ in range(n)])
        for name in ("DKE_poly_basemul_montgomery", "DKE_poly_add", "DKE_poly_sub"):
            buffers = [poly(), poly()]
            for lib, buf in zip(libs, buffers):
                getattr(lib, name)(buf, av, bv)
            equal(*buffers, f"{mode}/{name}")
        # In-place add/sub is used by the protocol.
        for name in ("DKE_poly_add", "DKE_poly_sub"):
            buffers = [poly(*values), poly(*values)]
            for lib, buf in zip(libs, buffers):
                getattr(lib, name)(buf, buf, bv)
            equal(*buffers, f"{mode}/{name}/alias")

    message = C.create_string_buffer(rng.randbytes(4096))
    k = 2 if mode == 128 else 4
    matrix = C.c_int16 * (n*k*k)
    for trial in range(a.trials):
        seed = C.create_string_buffer(rng.randbytes(32 if mode != 512 else 64))
        for transposed in (0, 1):
            matrices = [matrix(), matrix()]
            for lib, buf in zip(libs, matrices):
                lib.DKE_gen_matrix(buf, seed, transposed)
            equal(*matrices, f"{mode}/matrix/{transposed}")
        outputs = [poly(), poly()]
        for lib, buf in zip(libs, outputs):
            lib.DKE_getsecretA(buf, seed, C.c_uint8(trial % 256))
        equal(*outputs, f"{mode}/noise")
    for bits in [*range(1100), 2047, 2048, 4095, 8192, 32768]:
        for name in ("sm3hash", "dke_sm3_hash"):
            outputs = [C.create_string_buffer(32), C.create_string_buffer(32)]
            for lib, out in zip(libs, outputs):
                if name == "sm3hash":
                    getattr(lib, name)(256, message, C.c_ulonglong(bits), out)
                else:
                    getattr(lib, name)(message, C.c_ulonglong(bits), out)
            equal(*outputs, f"{mode}/{name}")
        for outbits in (1, 255, 256, 257, 768, 1024, 1031):
            outputs = [C.create_string_buffer((outbits+7)//8) for _ in libs]
            for lib, out in zip(libs, outputs):
                assert lib.pseudoXOF(C.c_ulonglong(outbits), message, C.c_ulonglong(bits), out) == 0
            equal(*outputs, f"{mode}/pseudoXOF")
    states = [C.create_string_buffer(165) for _ in libs]
    for lib, state in zip(libs, states):
        assert lib.init_random_number(state, message, C.c_ulonglong(48)) == 0
    equal(*states, f"{mode}/DRNG/init")
    for bits in (0, 1, 7, 8, 255, 256, 257, 767, 768, 1024, 4097, 65536):
        outputs = [C.create_string_buffer(max(1, (bits+7)//8)) for _ in libs]
        for lib, state, out in zip(libs, states, outputs):
            assert lib.get_random_number(state, out, C.c_ulonglong(bits)) == 0
        equal(*outputs, f"{mode}/DRNG/output")
        equal(*states, f"{mode}/DRNG/state")

result = {"status": "pass", "seed": "0xADCE0103", "trials": a.trials,
          "comparisons": sum(counts.values()), "counts": counts,
          "output_digest_sha256": digest.hexdigest(),
          "modules": {str(path): hashlib.sha256(path.read_bytes()).hexdigest()
                      for root in (a.baseline, a.optimized)
                      for path in (root / "kex-01/lib").glob("*.so")}}
a.output.parent.mkdir(parents=True, exist_ok=True)
a.output.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"status": result["status"], "comparisons": result["comparisons"]}))
