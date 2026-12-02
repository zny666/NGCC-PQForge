#!/usr/bin/env python3
"""Exercise repaired Tins verifier controls without printing keys or signatures."""
import argparse
import ctypes as C
import hashlib
import json
from pathlib import Path

from test_ngcc_forum import U8, ULL, PTR, array


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    rows = []
    paths = sorted((a.source / "sign-29/lib").glob("*.so"))
    if len(paths) != 3:
        p.error("expected three Tins modules")
    for path in paths:
        lib = C.CDLL(str(path))
        lib.ngcc_seed.argtypes = [PTR, ULL]
        lib.sig_keygen.argtypes = [PTR, C.POINTER(ULL), PTR, C.POINTER(ULL)]
        lib.sig_sign.argtypes = [PTR, ULL, PTR, ULL, PTR, C.POINTER(ULL)]
        lib.sig_verify.argtypes = [PTR, ULL, PTR, ULL, PTR, ULL]
        for name in ("pk", "sk", "sn"):
            getattr(lib, f"sig_get_{name}_len_bytes").restype = ULL
        pl, sl, capacity = [int(getattr(lib, f"sig_get_{n}_len_bytes")()) for n in ("pk", "sk", "sn")]
        pk, sk, sig = (U8 * pl)(), (U8 * sl)(), (U8 * capacity)()
        pn, sn, n = ULL(), ULL(), ULL()
        message = array(bytes(range(56)))
        assert lib.ngcc_seed(array(hashlib.sha384(b"PQForge Tins verifier regression").digest()), 48) == 0
        assert lib.sig_keygen(pk, C.byref(pn), sk, C.byref(sn)) == 0
        assert (pn.value, sn.value) == (pl, sl)
        assert lib.sig_sign(sk, sl, message, 56, sig, C.byref(n)) == 0
        assert 0 < n.value <= capacity
        original = bytes(sig)
        assert lib.sig_verify(pk, pl, sig, n.value, message, 56) == 0
        assert bytes(sig) == original, "verifier modified the signature input"
        changed = array(b"\x80" + bytes(range(1, 56)))
        assert lib.sig_verify(pk, pl, sig, n.value, changed, 56) != 0
        assert bytes(sig) == original
        corrupted = array(original)
        corrupted[0] ^= 1
        assert lib.sig_verify(pk, pl, corrupted, n.value, message, 56) != 0
        assert lib.sig_verify(pk, pl, (U8 * capacity)(), n.value, message, 56) != 0
        count = 0
        for field, size in (("pk", pl), ("sk", sl), ("sn", n.value)):
            bad_lengths = (0, size - 1, pl + 1) if field == "pk" else (
                (0, size - 1, sl + 1) if field == "sk" else (0, size - 1, capacity + 1))
            for bad in bad_lengths:
                tiny = (U8 * 1)()
                if field == "pk":
                    rc = lib.sig_verify(tiny, bad, sig, n.value, message, 56)
                elif field == "sk":
                    rc = lib.sig_sign(tiny, bad, message, 56, sig, C.byref(n))
                else:
                    rc = lib.sig_verify(pk, pl, tiny, bad, message, 56)
                assert rc == -2, (path.name, field, bad, rc)
                count += 1
        node_bytes = sl // 2
        # The first fields are salt (2*node), counter (8), and digest (2*node).
        header = 4 * node_bytes + 8
        if n.value > header + node_bytes:
            shortened = original[:header] + original[header + node_bytes:n.value]
            assert lib.sig_verify(pk, pl, array(shortened), len(shortened), message, 56) != 0
        # Oversized message arithmetic must fail before reading a one-byte input.
        assert lib.sig_sign(sk, sl, (U8 * 1)(), (1 << 64) - 1, sig, C.byref(n)) == -2
        assert lib.sig_verify(pk, pl, sig, n.value, (U8 * 1)(), (1 << 64) - 1) == -2
        rows.append({"module": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                     "status": "PASS", "honest": True, "input_signature_unchanged": True,
                     "changed_message_rejected": True, "changed_signature_rejected": True,
                     "zero_signature_rejected": True, "invalid_length_rejections": count,
                     "shortened_path_rejected": True, "oversized_message_rejections": 2})
        print(f"{path.name}: all verifier controls PASS", flush=True)
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps({"schema": 1, "modules": rows}, indent=2) + "\n")


if __name__ == "__main__":
    main()
