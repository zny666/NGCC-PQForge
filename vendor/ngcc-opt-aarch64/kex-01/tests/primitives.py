"""Exercise independent SM3 lanes and the full int16 Montgomery input domain."""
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
a = p.parse_args()
rng = random.Random(0xADCE0812)
counts = {}
digest = hashlib.sha256()

def equal(left, right, tag):
    assert bytes(left) == bytes(right), tag
    digest.update(bytes(left))
    counts[tag] = counts.get(tag, 0) + 1

for mode, n in ((128, 256), (256, 256), (512, 512)):
    baseline = C.CDLL(str(a.baseline / f"kex-01/lib/libADKEX-{mode}.so"))
    optimized = C.CDLL(str(a.optimized / f"kex-01/lib/libADKEX-{mode}.so"))
    poly = C.c_int16 * n
    for base in range(-32768, 32768, n):
        buffers = [poly(*range(base, base+n)), poly(*range(base, base+n))]
        for lib, buf in zip((baseline, optimized), buffers):
            lib.DKE_poly_tomont(buf)
        equal(*buffers, f"{mode}/tomont/full-int16")
    for trial in range(1000):
        values = [rng.randrange(-32768, 32768) for _ in range(n)]
        for name in ("DKE_ntt", "DKE_invntt"):
            buffers = [poly(*values), poly(*values)]
            for lib, buf in zip((baseline, optimized), buffers):
                getattr(lib, name)(buf)
            equal(*buffers, f"{mode}/{name}/full-int16")
        # Every lane has unrelated state and input, including multi-block calls.
        lane_states = [[rng.getrandbits(32) for _ in range(8)] for _ in range(8)]
        scalar = [(C.c_uint32 * 8)(*state) for state in lane_states]
        vector = (C.c_uint32 * 64)(*[lane_states[lane][k]
                                   for k in range(8) for lane in range(8)])
        for block in range(trial % 5 + 1):
            messages = [rng.randbytes(64) for _ in range(8)]
            words = (C.c_uint32 * 128)(*[
                int.from_bytes(messages[lane][k*4:k*4+4], "big")
                for k in range(16) for lane in range(8)])
            optimized.pqf_sm3_compress8(vector, words)
            for lane in range(8):
                message = C.create_string_buffer(messages[lane])
                optimized.pqf_sm3_compress(scalar[lane], message, C.c_ulonglong(1))
            expected = (C.c_uint32 * 64)(*[scalar[lane][k]
                                         for k in range(8) for lane in range(8)])
            equal(vector, expected, f"{mode}/SM3/eight-independent-lanes")

result = {"status": "pass", "seed": "0xADCE0812", "counts": counts,
          "comparisons": sum(counts.values()),
          "output_digest_sha256": digest.hexdigest()}
a.output.parent.mkdir(parents=True, exist_ok=True)
a.output.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result))
