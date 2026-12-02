#!/usr/bin/env python3
"""Remove known trial diagnostics only when the original bytes are recovered."""
import argparse
import hashlib
import json
from pathlib import Path

from repair_sqi_cleanup import replace_once


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--baseline", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh cleanup receipt directory")
    changes = []
    pending = []
    root = a.source.resolve()
    for filename in ("sign.c", "packing.c"):
        for path in sorted((root / "sign-22").glob(
                f"**/Reference_Implementation/Rhyme-SHAKE/*/src/{filename}")):
            before = path.read_bytes()
            text = before.decode()
            if "RHYME_DIAG" not in text:
                continue
            if filename == "sign.c":
                text = text.replace(
                    '{ fprintf(stderr, "RHYME_DIAG verify_line=%d\\n", __LINE__); return -1; }',
                    "return -1;")
                text = replace_once(text, """int decode_rc = unpack_sig(c_tilde, &z1, z_rest, sig, siglen);
    if (decode_rc != 0) {
        fprintf(stderr, "RHYME_DIAG unpack=%d\\n", decode_rc);
        return -1;
    }""", """if (unpack_sig(c_tilde, &z1, z_rest, sig, siglen) != 0)
        return -1;""")
            else:
                if text.startswith("#include <stdio.h>\n"):
                    text = text[len("#include <stdio.h>\n"):]
                text = replace_once(text, """int rc = decode_z(z1, z_rest, sig + 2 + CTILDEBYTES, total - 2 - CTILDEBYTES);
    if (rc) { fprintf(stderr, "RHYME_DIAG decode_z=%d\\n", rc); return -1; }""",
                    "if (decode_z(z1, z_rest, sig + 2 + CTILDEBYTES, total - 2 - CTILDEBYTES) != 0) return -1;")
            relative = path.relative_to(root)
            baseline = (a.baseline / relative).read_bytes()
            if text != baseline.decode().replace("\r\n", "\n"):
                raise ValueError(f"cleanup does not recover baseline bytes: {relative}")
            # The diagnostic writer used read_text/write_text and normalized
            # submitted CRLF files. Restore the baseline's original bytes too.
            after = baseline
            pending.append((path, relative, before, after))
    if len(pending) != 8:
        p.error(f"expected eight diagnostic files, found {len(pending)}")
    for path, relative, before, after in pending:
        backup = a.output / "before" / relative
        backup.parent.mkdir(parents=True, exist_ok=True)
        backup.write_bytes(before)
        path.write_bytes(after)
        changes.append({"path": str(relative),
                        "before_sha256": hashlib.sha256(before).hexdigest(),
                        "after_sha256": hashlib.sha256(after).hexdigest(),
                        "baseline_bytes_restored": True})
    (a.output / "ledger.json").write_text(json.dumps(
        {"changes": changes, "kat_expectations_modified": False}, indent=2) + "\n")
    print(f"Restored {len(changes)} original Rhyme files; entropy repair retained")


if __name__ == "__main__":
    main()
