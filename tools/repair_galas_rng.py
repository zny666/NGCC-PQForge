#!/usr/bin/env python3
"""Connect Galas API key generation to the module's seeded randomness stream."""
import argparse
import hashlib
import json
from pathlib import Path

from repair_sqi_cleanup import replace_once, transform_function


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    root = a.source.resolve()
    directories = sorted((root / "sign-12/Implementations/Reference_Implementation").glob("Galas-*"))
    if len(directories) != 8:
        p.error("expected eight Galas parameter directories")
    pending, changes = [], []
    for directory in directories:
        path = directory / "ngcc/SIG_AlgorithmInstance.c"
        before = path.read_bytes()
        text = replace_once(before.decode(), '#include "drng.h"',
                            '#include "drng.h"\nextern DRNG_ctx drng_algorithm;')
        text = text.replace(
            "instead of the default zero seed, making PK/SK reproducible from the KAT",
            "for the author helper; ordinary API calls use drng_algorithm, seeded by the caller. PK/SK are reproducible from the KAT")

        def keygen(body):
            start = body.index("    DRNG_ctx drng;")
            end = body.index("\n    uint8_t* k", start)
            body = body[:start] + (
                "    DRNG_ctx kat_drng;\n"
                "    DRNG_ctx* rng = &drng_algorithm;\n"
                "    if (g_kat_seed && g_kat_seed_len) {\n"
                "        if (init_random_number(&kat_drng, g_kat_seed, g_kat_seed_len) != 0) return -3;\n"
                "        rng = &kat_drng;\n"
                "    }\n") + body[end:]
            old = ("        get_random_number(&drng, k, (unsigned long long)lb * 8);\n"
                   "        get_random_number(&drng, x, (unsigned long long)lb * 8);")
            new = ("        if (get_random_number(rng, k, (unsigned long long)lb * 8) != 0 ||\n"
                   "            get_random_number(rng, x, (unsigned long long)lb * 8) != 0) {\n"
                   "            free(k); free(x); free(y); return -3;\n"
                   "        }")
            return replace_once(body, old, new)

        text = transform_function(text, "sig_keygen", keygen)
        after = text.encode()
        relative = path.relative_to(root)
        backup = a.output / "before" / relative
        if backup.exists():
            p.error("use a new output directory")
        pending.append((path, backup, before, after))
        changes.append({"path": str(relative), "reason": "Use caller-seeded DRNG for API key generation",
                        "before_sha256": hashlib.sha256(before).hexdigest(),
                        "after_sha256": hashlib.sha256(after).hexdigest()})
    for path, backup, before, after in pending:
        backup.parent.mkdir(parents=True, exist_ok=True)
        backup.write_bytes(before)
        path.write_bytes(after)
    (a.output / "ledger.json").write_text(json.dumps({"changes": changes}, indent=2) + "\n")
    print(f"Updated {len(changes)} Galas API randomness paths")


if __name__ == "__main__":
    main()
