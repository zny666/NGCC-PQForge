#!/usr/bin/env python3
"""Compare hash outputs directly to all published short-message records."""
import argparse
import ctypes
import hashlib
import json
from pathlib import Path
import zipfile


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--module", type=Path, required=True)
    p.add_argument("--archive", type=Path, required=True)
    p.add_argument("--vector", required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    archive = zipfile.ZipFile(a.archive)
    data = archive.read(a.vector)
    records = []
    for block in data.decode().strip().split("\n\n"):
        row = dict(line.split(" = ", 1) for line in block.splitlines() if " = " in line)
        if "Msg_Len" in row:
            records.append(row)
    f = ctypes.CDLL(str(a.module.resolve())).CryptHash
    f.argtypes = [ctypes.c_int, ctypes.c_void_p, ctypes.c_ulonglong, ctypes.c_void_p]
    f.restype = ctypes.c_int
    failures, passed = [], 0
    for row in records:
        bits, output_bits = int(row["Msg_Len"]), int(row["Dst_Len"])
        message = bytes.fromhex(row["Msg"])
        source = ctypes.create_string_buffer(message + bytes(256))
        out = ctypes.create_string_buffer(output_bits // 8)
        code = f(output_bits, source, bits, out)
        expected = bytes.fromhex(row["Dst"])
        if code or out.raw != expected:
            failures.append({"bits": bits, "exit": code,
                             "first_byte": next((i for i, (x, y) in enumerate(
                                 zip(out.raw, expected)) if x != y), None)})
        else:
            passed += 1
    result = {"module": str(a.module), "module_sha256":
              hashlib.sha256(a.module.read_bytes()).hexdigest(),
              "archive_sha256": hashlib.sha256(a.archive.read_bytes()).hexdigest(),
              "vector": a.vector, "vector_sha256": hashlib.sha256(data).hexdigest(),
              "records": len(records), "passed": passed, "failed": len(failures),
              "first_failures": failures[:20]}
    a.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
