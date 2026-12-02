#!/usr/bin/env python3
"""Reject incomplete or changed experimental receipts before package integration."""
import argparse
import json
from pathlib import Path
import tempfile

from package_phoenix_wide import validate


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--trial", type=Path, required=True)
    p.add_argument("--runner", type=Path, required=True)
    a = p.parse_args()
    validate(a.trial, a.runner)
    with tempfile.TemporaryDirectory(prefix="pqforge-wide-receipts-") as folder:
        trial = Path(folder)
        for name in ("build.json", "primitives.json", "native", "controls",
                     "memory-384f", "memory-384s", "memory-512f", "memory-512s"):
            (trial / name).symlink_to((a.trial / name).resolve(),
                                     target_is_directory=(a.trial / name).is_dir())
        def reject(filename, change, label):
            target = trial / filename
            target.unlink()
            document = json.loads((a.trial / filename).read_text())
            change(document)
            target.write_text(json.dumps(document))
            try:
                validate(trial, a.runner)
            except ValueError:
                print(f"{label}: rejected PASS")
            else:
                raise AssertionError(f"{label}: accepted")
            target.unlink()
            target.symlink_to((a.trial / filename).resolve())
        reject("primitives.json", lambda d: d["modules"][0]["oracle_matches"].update(hmac=0),
               "missing HMAC oracle cases")
        reject("build.json", lambda d: d.update(experimental=False), "official identity reuse")
        reject("build.json", lambda d: d["candidates"][0]["libraries"].pop(),
               "missing experimental parameter")
    print("Experimental receipt gate PASS")


if __name__ == "__main__":
    main()
