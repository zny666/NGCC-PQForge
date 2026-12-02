#!/usr/bin/env python3
"""Replay fixed local KATs from an independent expansion against exact wide modules."""
import argparse
import ctypes as C
import hashlib
import json
from pathlib import Path

from test_ngcc_forum import PTR, U8, ULL, array


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--trial", type=Path, required=True)
    p.add_argument("--package", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh local KAT directory")
    a.output.mkdir(parents=True)
    manifest = json.loads((a.package / "modules.json").read_text())
    seed = bytes(range(17, 65))
    message = bytes((i * 7 + 5) & 255 for i in range(73))
    vectors = []
    for level in ("384f", "384s", "512f", "512s"):
        instance = f"Phoenix-SM3-{level}-PQForge-Wide-v1"
        row = next(row for row in manifest["modules"]
                   if Path(row["path"]).name == f"lib{instance}.so")
        path = a.package / row["path"]
        memory_path = a.trial / f"memory-{level}/memory.json"
        memory = json.loads(memory_path.read_text())
        golden = memory["records"][0]["golden"].split()[1]
        if (memory["status"] != "PASS" or memory["deterministic_cross_check"] != "PASS" or
                memory["module_sha256"] != row["sha256"] or sha(path) != row["sha256"] or
                {r["mode"] for r in memory["records"]} != {"asan", "openssl"} or
                any(r["exit"] or r["golden"].split()[1] != golden for r in memory["records"])):
            raise ValueError("independent fixed KAT evidence differs from packaged module")
        for record in memory["records"]:
            if any(sha(Path(name)) != digest for name, digest in record["source_sha256"].items()):
                raise ValueError("independent KAT source input changed")
        vectors.append({"id": "sign-19", "instance": instance, "module": str(path.resolve()),
                        "module_sha256": row["sha256"], "seed_hex": seed.hex(),
                        "message_hex": message.hex(), "records": 1,
                        "expected_pk_signature_sha256": golden,
                        "oracle_receipt": str(memory_path.resolve()),
                        "oracle_receipt_sha256": sha(memory_path),
                        "kind": "pqforge-local-kat-independent-openssl-expansion"})
    # Freeze all expected outputs before opening any module for replay.
    (a.output / "vectors.json").write_text(json.dumps(vectors, indent=2) + "\n")
    results = []
    for vector in vectors:
        library = C.CDLL(vector["module"])
        library.ngcc_seed.argtypes = [PTR, ULL]
        library.ngcc_seed.restype = C.c_int
        library.sig_keygen.argtypes = [PTR, C.POINTER(ULL), PTR, C.POINTER(ULL)]
        library.sig_sign.argtypes = [PTR, ULL, PTR, ULL, PTR, C.POINTER(ULL)]
        library.sig_verify.argtypes = [PTR, ULL, PTR, ULL, PTR, ULL]
        for field in ("pk", "sk", "sn"):
            getattr(library, f"sig_get_{field}_len_bytes").restype = ULL
        pl, sl, capacity = [int(getattr(library, f"sig_get_{field}_len_bytes")())
                            for field in ("pk", "sk", "sn")]
        pk, sk, signature = (U8 * pl)(), (U8 * sl)(), (U8 * capacity)()
        pn, sn, length = ULL(), ULL(), ULL()
        if (library.ngcc_seed(array(seed), len(seed)) or
                library.sig_keygen(pk, C.byref(pn), sk, C.byref(sn)) or
                pn.value != pl or sn.value != sl or
                library.ngcc_seed(array(seed), len(seed)) or
                library.sig_sign(sk, sl, array(message), len(message),
                                 signature, C.byref(length)) or length.value > capacity or
                library.sig_verify(pk, pl, signature, length.value,
                                   array(message), len(message))):
            raise ValueError("local KAT full flow failed")
        digest = hashlib.sha256(bytes(pk) + bytes(signature[:length.value])).hexdigest()
        if digest != vector["expected_pk_signature_sha256"]:
            raise ValueError("packaged module differs from independently frozen local KAT")
        results.append({**vector, "status": "PASS", "actual_pk_signature_sha256": digest})
        print(f"RESULT sign-19 {vector['instance']} PASS scope=pqforge-local-kat records=1", flush=True)
    (a.output / "kat.json").write_text(json.dumps({
        "status": "PASS", "published_vector": False, "parameters": 4,
        "record_count_per_parameter": 1, "results": results,
        "manifest_sha256": sha(a.package / "modules.json"),
    }, indent=2) + "\n")


if __name__ == "__main__":
    main()
