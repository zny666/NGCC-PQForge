"""Compare deterministic CTL transcripts in isolated reference/overlay processes."""
import argparse
import ctypes as C
import hashlib
import json
import subprocess
import sys
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--baseline", type=Path)
parser.add_argument("--optimized", type=Path)
parser.add_argument("--output", type=Path, required=True)
parser.add_argument("--library", type=Path)
args = parser.parse_args()


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def transcript(path):
    lib = C.CDLL(str(path))
    lib.ngcc_seed.argtypes = [C.c_void_p, C.c_ulonglong]
    lib.ngcc_seed.restype = C.c_int
    lib.kem_keygen.argtypes = [C.c_void_p] * 4
    lib.kem_keygen.restype = C.c_int
    lib.kem_enc.argtypes = [C.c_void_p, C.c_ulonglong, C.c_void_p,
                           C.c_void_p, C.c_void_p, C.c_void_p]
    lib.kem_enc.restype = C.c_int
    lib.kem_dec.argtypes = [C.c_void_p, C.c_ulonglong, C.c_void_p,
                           C.c_ulonglong, C.c_void_p, C.c_void_p]
    lib.kem_dec.restype = C.c_int
    lengths = []
    for name in ("pk", "sk", "ct", "ss"):
        getter = getattr(lib, f"kem_get_{name}_len_bytes")
        getter.argtypes = []
        getter.restype = C.c_ulonglong
        lengths.append(getter())
    assert all(0 < n < 16_000_000 for n in lengths), lengths
    pkl, skl, ctl, ssl = lengths
    rows = []

    def buffer(length):
        buf = C.create_string_buffer(length + 16)
        C.memset(buf, 0xa5, C.sizeof(buf))
        return buf

    def checked(buf, length):
        assert buf.raw[length:] == b"\xa5" * 16, "output canary"
        return buf.raw[:length].hex()

    def dec(sk, ct, ctlen):
        secret = buffer(ssl)
        size = C.c_ulonglong(ssl)
        rc = lib.kem_dec(sk, skl, ct, ctlen, secret, C.byref(size))
        return [rc, size.value, checked(secret, ssl)]

    # Repeat the first seed after a different seed to check state reset.
    for seed_index in (0, 1, 0):
        seed = bytes((i * 17 + seed_index) & 255 for i in range(64))
        assert lib.ngcc_seed(seed, len(seed)) == 0
        pk, sk = buffer(pkl), buffer(skl)
        pl, sl = C.c_ulonglong(pkl), C.c_ulonglong(skl)
        assert lib.kem_keygen(pk, C.byref(pl), sk, C.byref(sl)) == 0
        ct, ss = buffer(ctl), buffer(ssl)
        cl, size = C.c_ulonglong(ctl), C.c_ulonglong(ssl)
        assert lib.kem_enc(pk, pl.value, ss, C.byref(size), ct, C.byref(cl)) == 0
        row = {"lengths": [pl.value, sl.value, cl.value, size.value],
               "pk": checked(pk, pkl), "sk": checked(sk, skl),
               "ct": checked(ct, ctl), "ss": checked(ss, ssl),
               "valid_dec": dec(sk, ct, ctl), "damaged": [], "short": []}
        for position in (0, ctl // 2, ctl - 1):
            damaged = bytearray(ct.raw[:ctl])
            damaged[position] ^= 1
            row["damaged"].append(dec(sk, C.create_string_buffer(bytes(damaged)), ctl))
        for short in (0, 1, ctl - 1):
            row["short"].append(dec(sk, ct, short))
        rows.append(row)
    assert rows[0] == rows[2], "seed reset"
    return {"lengths": lengths, "rows": rows}


if args.library:
    args.output.write_text(json.dumps(transcript(args.library)) + "\n")
else:
    assert args.baseline and args.optimized
    args.output.mkdir(parents=True, exist_ok=False)
    report = []
    for label in ("CTL-257-512", "CTL-769-1024", "CTL-3329-2048"):
        observed = []
        paths = []
        for kind, root in (("reference", args.baseline), ("optimized", args.optimized)):
            path = root / "kem-12/lib" / f"lib{label}.so"
            out = args.output / f"{label}.{kind}.json"
            log = args.output / f"{label}.{kind}.log"
            with log.open("w") as stream:
                result = subprocess.run(
                    [sys.executable, str(Path(__file__).resolve()),
                     "--library", str(path), "--output", str(out)],
                    stdout=stream, stderr=subprocess.STDOUT, timeout=120)
            assert result.returncode == 0, (label, kind, result.returncode, str(log))
            observed.append(json.loads(out.read_text()))
            paths.append({"kind": kind, "module_sha256": sha(path),
                          "transcript_sha256": sha(out)})
        assert observed[0] == observed[1], (label, "protocol byte mismatch")
        valid_match = [row["valid_dec"][0] == 0 and
                       row["valid_dec"][2] == row["ss"] for row in observed[0]["rows"]]
        report.append({"parameter": label, "status": "pass",
                       "protocol_cases": 21, "seed_reset": "pass",
                       "reference_valid_secret_matches": valid_match,
                       "evidence": paths})
        print(label, "PASS protocol bytes, reset, damaged and short ciphertext", flush=True)
        (args.output / "results.json").write_text(json.dumps(report, indent=2) + "\n")
