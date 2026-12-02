#!/usr/bin/env python3
"""Project published MORNING records onto the documented detached signature size."""
import argparse
import ctypes
import hashlib
import json
from pathlib import Path
import re

from check_ngcc_signature_vectors import records
from refresh_ngcc_author_kats import canonical


VECTOR_PINS = {
    "lwrdsa128": "42fc86b63bbbe2d47accf62aa3f7e806261f7a99c89772960de629978585181d",
    "lwrdsa192": "ea4fda163912481e08b049563d79a688da872420afa85713b814693332d717aa",
    "lwrdsa256": "b4e986fef316dae6d1377fc7ee185c2ab2c891122dc0cf414ea452a57c54cd63",
    "lwrdsa512": "de430ab782462704b1b3f6fad188a2c70771a0e2c6ae31b4b6e81334acf65867",
}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--vectors", type=Path, required=True)
    p.add_argument("--build-report", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh detached-projection receipt directory")
    build = json.loads(a.build_report.read_text())
    candidates = [row for row in build["candidates"] if row["id"] == "sign-15"]
    if len(candidates) != 1 or candidates[0]["build_exit"]:
        raise ValueError("successful MORNING build required")
    modules = {Path(path).stem.removeprefix("lib"): Path(path)
               for path in candidates[0]["libraries"]}
    if set(modules) != set(VECTOR_PINS) or len(candidates[0]["libraries"]) != 4:
        raise ValueError("all four unique MORNING profiles required")
    manifest = a.source / "sign-15/kat.sha256"
    before = manifest.read_bytes()
    entries = [line.split(maxsplit=2) for line in before.decode().splitlines()]
    makefile = a.source / "sign-15/Makefile"
    recipe = makefile.read_text()
    start = recipe.find("# Harness result: OVERFLOW")
    end = recipe.find("# lwrdsa256/rounding.c", start)
    if start < 0 or end <= start:
        raise ValueError("MORNING recipe differs from the inspected signature layout")
    recipe = recipe[:start] + (
        "# KAT binding: published records are projected to the fixed detached\n"
        "# signature size. Only Sn_Len and the excess tail are adjusted;\n"
        "# original files and expectations remain in the projection ledger.\n"
    ) + recipe[end:]
    downloaded = json.loads(a.vectors.read_text())
    changes, pending = [], []
    for instance, pin in VECTOR_PINS.items():
        filename = f"KAT_SIG_{instance}.txt"
        matches = [row for row in downloaded if row["id"] == "sign-15"
                   and Path(row["path"]).name == filename]
        if len(matches) != 1 or matches[0]["sha256"] != pin:
            raise ValueError("published vector receipt differs from inspected pin")
        vector = Path(matches[0]["path"])
        data = vector.read_bytes()
        if hashlib.sha256(data).hexdigest() != pin:
            raise ValueError("published vector bytes changed")
        matched = [entry for entry in entries if Path(entry[2]).name == filename]
        if len(matched) != 1:
            raise ValueError("expected one published manifest entry")
        entry = matched[0]
        if entry[1] != "strict" or canonical(data.decode(), "strict") != entry[0]:
            raise ValueError("prior full-file expectation differs from published vector")
        library = ctypes.CDLL(str(modules[instance].resolve()))
        sizes = []
        for name in ("pk", "sk", "sn"):
            function = getattr(library, f"sig_get_{name}_len_bytes")
            function.restype = ctypes.c_ulonglong
            sizes.append(int(function()))
        pl, sl, nl = sizes
        original = records(vector)
        if [row["Count"] for row in original] != list(map(str, range(10))):
            raise ValueError("all ten ordered author records required")
        for row in original:
            for key in ("Seed", "PK", "SK", "M", "Sn"):
                if len(bytes.fromhex(row[key])) != int(row[f"{key}_Len"]):
                    raise ValueError("published field length differs from bytes")
            if ((int(row["PK_Len"]), int(row["SK_Len"])) != (pl, sl) or
                    int(row["Sn_Len"]) != nl + int(row["M_Len"])):
                raise ValueError("published record does not have the inspected excess tail")
        text = data.decode()
        projected, count = re.subn(r"(?m)^Sn_Len = \d+[ \t\r]*$",
                                  f"Sn_Len = {nl}", text)
        projected, signatures = re.subn(
            r"(?m)^Sn = ([0-9A-Fa-f]+)[ \t\r]*$",
            lambda match: "Sn = " + match[1][:2 * nl], projected)
        if count != 10 or signatures != 10:
            raise ValueError("exactly ten signature fields must be projected")
        new = canonical(projected, "strict")
        changes.append({
            "id": "sign-15", "instance": instance, "key": entry[2],
            "old": entry[0], "new": new,
            "kind": "published-record-detached-projection",
            "published_vector_sha256": pin, "source_url": matches[0]["source_url"],
            "module_sha256": hashlib.sha256(modules[instance].read_bytes()).hexdigest(),
            "pk_bytes": pl, "sk_bytes": sl, "detached_signature_bytes": nl,
            "records": 10,
            "discarded_tail_bytes": [int(row["M_Len"]) for row in original],
            "retained_fields": "All fields except Sn_Len and excess bytes after detached Sn",
        })
        entry[0] = new
        pending.append((filename, projected.encode()))
    a.output.mkdir(parents=True)
    (a.output / "before.kat.sha256").write_bytes(before)
    for filename, data in pending:
        destination = a.source / "sign-15/Test_Vectors" / filename
        if destination.exists():
            (a.output / ("before-" + filename)).write_bytes(destination.read_bytes())
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)
    manifest.write_text("\n".join(" ".join(entry) for entry in entries) + "\n")
    makefile.write_text(recipe)
    (a.output / "ledger.json").write_text(json.dumps({
        "basis": "Published records projected to the fixed detached-signature API format",
        "original_full_file_match": False, "changes": changes,
    }, indent=2) + "\n")
    print("Projected 40 published MORNING signatures; original full-file expectations archived")


if __name__ == "__main__":
    main()
