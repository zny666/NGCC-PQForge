#!/usr/bin/env python3
"""Replay independent signature records, explicitly recording invalid vector layouts."""
import argparse
import ctypes as C
import hashlib
import json
from pathlib import Path
import re

from test_ngcc_forum import U8, ULL, PTR, array


def records(path):
    result = []
    for block in re.split(r"(?m)^Count\s*=\s*", path.read_text())[1:]:
        number, _, body = block.partition("\n")
        fields = {"Count": number.strip()}
        for line in body.splitlines():
            if "=" in line:
                key, value = line.split("=", 1)
                fields[key.strip()] = value.strip()
        result.append(fields)
    if not result:
        raise ValueError("vector contains no records")
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--vectors", type=Path, required=True,
                   help="Receipt from independently retrieved author vectors")
    p.add_argument("--id", choices=("sign-15", "sign-26"), required=True)
    p.add_argument("--instances", nargs="+", required=True)
    p.add_argument("--allow-signature-tail", action="store_true")
    p.add_argument("--record-parameter-splice", action="store_true")
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    receipt = json.loads(a.vectors.read_text())
    results = []
    for instance in a.instances:
        path = a.source / a.id / "lib" / f"lib{instance}.so"
        matches = [r for r in receipt if r["id"] == a.id
                   and Path(r["path"]).name == f"KAT_SIG_{instance}.txt"
                   and "Optimized_Implementation" not in Path(r["path"]).parts]
        if len(matches) != 1:
            p.error(f"expected exactly one independent vector for {instance}, found {len(matches)}")
        vector = Path(matches[0]["path"])
        if hashlib.sha256(vector.read_bytes()).hexdigest() != matches[0]["sha256"]:
            p.error(f"author vector receipt hash mismatch for {instance}")
        lib = C.CDLL(str(path))
        lib.ngcc_seed.argtypes = [PTR, ULL]
        lib.sig_keygen.argtypes = [PTR, C.POINTER(ULL), PTR, C.POINTER(ULL)]
        lib.sig_sign.argtypes = [PTR, ULL, PTR, ULL, PTR, C.POINTER(ULL)]
        lib.sig_verify.argtypes = [PTR, ULL, PTR, ULL, PTR, ULL]
        for name in ("pk", "sk", "sn"):
            getattr(lib, f"sig_get_{name}_len_bytes").restype = ULL
        pl, sl, nl = [int(getattr(lib, f"sig_get_{name}_len_bytes")()) for name in ("pk", "sk", "sn")]
        rows = []
        for record in records(vector):
            data = {name: bytes.fromhex(record[name]) for name in ("Seed", "PK", "SK", "M", "Sn")}
            for name, value in data.items():
                if int(record[f"{name}_Len"]) != len(value):
                    raise ValueError(f"malformed vector length: {instance} {record['Count']} {name}")
            if (len(data["PK"]), len(data["SK"])) != (pl, sl):
                if not a.record_parameter_splice:
                    raise ValueError(f"wrong parameter sizes in vector: {instance}")
                rows.append({"count": record["Count"], "status": "WRONG_PARAMETER_RECORD",
                             "pk_bytes": len(data["PK"]), "sk_bytes": len(data["SK"]),
                             "expected_pk_bytes": pl, "expected_sk_bytes": sl})
                continue
            trailing = len(data["Sn"]) - nl
            if trailing < 0 or (trailing and not a.allow_signature_tail):
                raise ValueError(f"wrong signature size in vector: {instance}")
            expected = data["Sn"][:nl]
            pk, sk, sig = (U8 * pl)(), (U8 * sl)(), (U8 * nl)()
            pn, sn, n = ULL(), ULL(), ULL()
            assert lib.ngcc_seed(array(data["Seed"]), len(data["Seed"])) == 0
            assert lib.sig_keygen(pk, C.byref(pn), sk, C.byref(sn)) == 0
            assert (pn.value, sn.value) == (pl, sl)
            message = array(data["M"])
            assert lib.sig_sign(sk, sl, message, len(data["M"]), sig, C.byref(n)) == 0
            assert n.value == nl
            honest = lib.sig_verify(array(data["PK"]), pl, array(expected), nl,
                                    message, len(data["M"])) == 0
            changed = bytes([data["M"][0] ^ 1]) + data["M"][1:] if data["M"] else b"\x01"
            negative = lib.sig_verify(array(data["PK"]), pl, array(expected), nl,
                                      array(changed), len(changed)) != 0
            checks = {"pk_matches": bytes(pk) == data["PK"], "sk_matches": bytes(sk) == data["SK"],
                      "signature_matches": bytes(sig) == expected,
                      "source_signature_valid": honest, "modified_message_rejected": negative}
            rows.append({"count": record["Count"],
                         "status": "PASS" if all(checks.values()) else "FAIL",
                         "source_trailing_bytes": trailing, **checks})
        passed = sum(row["status"] == "PASS" for row in rows)
        result = {"id": a.id, "instance": instance, "records": rows,
                  "raw_record_count": len(rows), "passed": passed,
                  "excluded_wrong_parameter_records": sum(row["status"] == "WRONG_PARAMETER_RECORD" for row in rows),
                  "comparison_scope": "detached author signature prefix" if a.allow_signature_tail
                                      else "complete correctly sized author records",
                  "vector_sha256": hashlib.sha256(vector.read_bytes()).hexdigest(),
                  "vector_source_url": matches[0]["source_url"],
                  "module_sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
        results.append(result)
        print(f"{instance}: replay PASS={passed}, excluded wrong parameter records="
              f"{result['excluded_wrong_parameter_records']}", flush=True)
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps({"results": results}, indent=2) + "\n")
    if any(not row["passed"] or any(r["status"] == "FAIL" for r in row["records"]) for row in results):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
