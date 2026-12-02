#!/usr/bin/env python3
"""Block reference SM3 instances whose node size exceeds their digest capacity."""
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
    directories = sorted((root / "sign-19/Implementations and Test_Vectors/Implementations/Reference_Implementation").glob("Phoenix-SM3-*"))
    if len(directories) != 10:
        p.error("expected ten reference SM3 parameter directories")
    changes = []
    for directory in directories:
        path = directory / "SIG_AlgorithmInstance.c"
        before = path.read_bytes()
        text = replace_once(before.decode(), '#include "api.h"',
                            '#include "api.h"\n#include "context.h"\n#include "hash_sm3.h"')
        for name in ("sig_keygen", "sig_sign", "sig_verify"):
            text = transform_function(text, name, lambda body:
                "\n#if SPX_N > SPX_SM3_OUTPUT_BYTES\n"
                "    /* This reference hash cannot produce a full node; await a specified expansion. */\n"
                "    return SIG_CRYPTO_FAILED;\n"
                "#endif\n" + body)
        relative = path.relative_to(root)
        backup = a.output / "before" / relative
        backup.parent.mkdir(parents=True, exist_ok=True)
        if backup.exists():
            p.error("use a new output directory")
        backup.write_bytes(before)
        path.write_text(text)
        changes.append({"path": str(relative),
                        "reason": "Reject SM3 node sizes exceeding 32-byte reference digest capacity",
                        "before_sha256": hashlib.sha256(before).hexdigest(),
                        "after_sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
    (a.output / "ledger.json").write_text(json.dumps({"changes": changes}, indent=2) + "\n")
    print("Guarded ten SM3 APIs; four instances reject operations with code -4")


if __name__ == "__main__":
    main()
