#!/usr/bin/env python3
"""Compare Phoenix scalar SM3 primitives with an independent OpenSSL oracle."""
import argparse
import ctypes as C
import hashlib
import json
from pathlib import Path
import subprocess

from test_ngcc_forum import U8, ULL, PTR, array


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--openssl", type=Path, default=Path("/opt/homebrew/opt/openssl@3/bin/openssl"))
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    rows = []
    lengths = (0, 1, 55, 56, 63, 64, 65, 119, 120, 127, 128, 129, 255)
    for path in sorted((a.source / "sign-19/lib").glob("libPhoenix-SM3-*.so")):
        level = path.stem.removeprefix("libPhoenix-SM3-")
        n = int(level[:-1]) // 8
        lib = C.CDLL(str(path))
        lib.sm3.argtypes = [PTR, PTR, C.c_size_t]
        random = lib.SPX_gen_message_random
        random.argtypes = [PTR, PTR, PTR, PTR, ULL, C.c_void_p]
        primitive_pass = 0
        for length in lengths:
            message = bytes((j * 19 + 11) & 255 for j in range(length))
            output = (U8 * 32)()
            lib.sm3(output, array(message or b"\0"), length)
            oracle = subprocess.run([str(a.openssl), "dgst", "-sm3", "-binary"],
                                    input=message, capture_output=True, check=True).stdout
            if bytes(output) == oracle:
                primitive_pass += 1
        prefix_pass, padding_tail = 0, 0
        for trial in range(2):
            key = bytes((j + 37 * trial + 7) & 255 for j in range(n))
            optrand = bytes((j + 53 * trial + 29) & 255 for j in range(n))
            message = bytes((j + trial) & 255 for j in range(73 + trial))
            output = (U8 * n)()
            random(output, array(key), array(optrand), array(message), len(message), None)
            oracle = subprocess.run([str(a.openssl), "dgst", "-sm3", "-mac", "HMAC",
                                     "-macopt", "hexkey:" + key.hex(), "-binary"],
                                    input=optrand + message, capture_output=True, check=True).stdout
            prefix_pass += bytes(output)[:min(n, 32)] == oracle[:min(n, 32)]
            if n > 32:
                padding_tail += bytes(output)[32:] == bytes(v ^ 0x5c for v in key[32:])
        row = {"module": path.name, "module_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
               "node_bytes": n, "sm3_edge_cases": len(lengths), "sm3_oracle_matches": primitive_pass,
               "hmac_prefix_trials": 2, "hmac_prefix_matches": prefix_pass,
               "extra_output_bytes": max(n - 32, 0), "extra_output_matches_outer_pad_trials": padding_tail,
               "full_node_output_defined": n <= 32,
               "scope": "Primitive diagnosis only; no keygen/sign/verify completion claim"}
        rows.append(row)
        print(f"{path.name}: SM3 {primitive_pass}/{len(lengths)}, HMAC prefix {prefix_pass}/2, "
              f"full-node output {'available' if n <= 32 else 'incomplete'}", flush=True)
    if len(rows) != 10:
        raise ValueError("expected ten Phoenix SM3 modules")
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps({"schema": 1, "modules": rows,
        "oracle_version": subprocess.check_output([str(a.openssl), "version"], text=True).strip(),
        "diagnosis_completed": True, "restricted_parameters_resolved": False}, indent=2) + "\n")


if __name__ == "__main__":
    main()
