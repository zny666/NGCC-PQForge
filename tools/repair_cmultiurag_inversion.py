#!/usr/bin/env python3
"""Preserve CMultiURAG inversion input when output aliases the operand."""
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
    changes = []
    for path in (root / "kem-10/Implementations/Reference_Implementation").glob(
            "*/src/rbc-*/rbc_elt.c"):
        before = path.read_bytes()
        def inverse(body):
            body = replace_once(body, "  rbc_elt tmp;",
                                "  rbc_elt tmp, input;")
            body = replace_once(body, "  rbc_elt_set(tmp, e);",
                                "  /* The API permits o and e to be the same element. */\n"
                                "  rbc_elt_set(input, e);\n  rbc_elt_set(tmp, input);")
            return replace_once(body, "    rbc_elt_mul(tmp, o, e);",
                                "    rbc_elt_mul(tmp, o, input);")
        after = transform_function(before.decode(), "rbc_elt_inv", inverse).encode()
        relative = path.relative_to(root)
        backup = a.output / "before" / relative
        if backup.exists() or before == after:
            raise ValueError(f"fresh repair required: {path}")
        backup.parent.mkdir(parents=True, exist_ok=True)
        backup.write_bytes(before)
        path.write_bytes(after)
        changes.append({"path": str(relative),
                        "before_sha256": hashlib.sha256(before).hexdigest(),
                        "after_sha256": hashlib.sha256(after).hexdigest(),
                        "reason": "Retain input throughout exponentiation for aliased inversion"})
    if len(changes) != 3:
        raise ValueError("expected all three CMultiURAG field implementations")
    (a.output / "ledger.json").write_text(json.dumps({"changes": changes}, indent=2) + "\n")
    print("Repaired inversion aliasing for all three CMultiURAG parameters")


if __name__ == "__main__":
    main()
