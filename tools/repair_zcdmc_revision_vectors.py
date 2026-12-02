#!/usr/bin/env python3
"""Bind ZC-DMC revised initialization to independently checked revision vectors."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

from generate_zcdmc_revision_oracle import PIN, NOTICE
from refresh_ngcc_author_kats import canonical


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--archive", type=Path, required=True)
    p.add_argument("--oracle", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists() or hashlib.sha256(a.archive.read_bytes()).hexdigest() != PIN:
        p.error("provide the pinned archive and a fresh evidence directory")
    oracle = json.loads(a.oracle.read_text())
    if (oracle.get("kind") != "independent-specification-adapted-author-driver" or
            oracle.get("source_archive_sha256") != PIN or not oracle.get("author_inputs_unchanged") or
            oracle.get("revision_notice") != NOTICE or oracle.get("revised_vectors_published") is not False):
        raise ValueError("oracle lacks independent revision provenance")
    directory = Path(oracle["source_directory"])
    if not oracle.get("source_files") or any(
            hashlib.sha256((directory / name).read_bytes()).hexdigest() != digest
            for name, digest in oracle["source_files"].items()):
        raise ValueError("independent author inputs changed")
    rows = oracle["results"]
    expected = {f"ZC-DMC-{w}-{n}" for w in (1280, 1536) for n in (512, 768, 1024)}
    identities = [(row["instance"], row["mode"]) for row in rows]
    if (len(identities) != 12 or set(identities) != {
            (i, m) for i in expected for m in ("published-zero", "revised-tag")} or
            any(row["exit"] or row["build_exit"] or len(row["vectors"]) != 2 for row in rows)):
        raise ValueError("independent oracle does not cover both profiles and all instances")
    root = a.source / "hash-31"
    manifest = root / "kat.sha256"
    before = manifest.read_bytes()
    entries = [line.split(maxsplit=2) for line in before.decode().splitlines()]
    writes, changes = [], []
    with zipfile.ZipFile(a.archive) as archive:
        for row in rows:
            instance = row["instance"]
            driver = a.oracle.parent / (instance + ".driver.c")
            if hashlib.sha256(driver.read_bytes()).hexdigest() != row["driver_wrapper_sha256"]:
                raise ValueError("independent driver wrapper changed")
            if row["mode"] == "revised-tag":
                initialization = a.oracle.parent / (instance + ".initialize.c")
                if hashlib.sha256(initialization.read_bytes()).hexdigest() != row["initialization_wrapper_sha256"]:
                    raise ValueError("independent initialization wrapper changed")
            for vector in row["vectors"]:
                path = Path(vector["path"])
                data = path.read_bytes()
                if (hashlib.sha256(data).hexdigest() != vector["sha256"] or
                        canonical(data.decode(), "strict") != vector["canonical_sha256"]):
                    raise ValueError("independent vector changed")
                published = archive.read("ZC-DMC/Test_Vectors/" + path.name)
                if hashlib.sha256(published).hexdigest() != vector["published_sha256"]:
                    raise ValueError("oracle published-vector pin differs")
                if row["mode"] == "published-zero":
                    if canonical(data.decode(), "strict") != canonical(published.decode(), "strict"):
                        raise ValueError("independent baseline does not match published vector")
                    continue
                matches = [e for e in entries if Path(e[2]).name == path.name]
                if len(matches) != 1 or matches[0][0] != canonical(published.decode(), matches[0][1]):
                    raise ValueError("subject expectation differs from published baseline")
                entry = matches[0]
                new = canonical(data.decode(), entry[1])
                changes.append({"instance": instance, "key": entry[2], "old": entry[0], "new": new,
                                "kind": "independent-specification-adapted-author-driver",
                                "vector_sha256": vector["sha256"]})
                entry[0] = new
                writes.append((root / "Test_Vectors" / path.name, data, published))
        # Check the subject revision against the exact source + announced tag.
        for instance in expected:
            width = instance.split("-")[2]
            name = f"ZC-DMC/Implementations/Implementations/Reference_Implementation/{instance}/CryptHash_AlgorithmInstance.c"
            original = archive.read(name).decode().replace("\r\n", "\n")
            statement = f"ZuD{width}_plain_Initialize(&st);"
            revised = original.replace(statement, statement + "\n"
                "    /* Revised team rule: final state bits 001 / 010 / 100. */\n"
                "    uint8_t domain_tag = digest_len_bits == 512 ? 0b001 :\n"
                "                         digest_len_bits == 768 ? 0b010 : 0b100;\n"
                f"    ZuD{width}_plain_AddBytes(&st, &domain_tag, WIDTH_BYTES - 1, 1);")
            if original.count(statement) != 1 or (root / name).read_text().rstrip("\n") != revised.rstrip("\n"):
                raise ValueError("subject source differs from pinned input plus announced tag")
    if len(changes) != 12:
        raise ValueError("two complete test files required for every revised instance")
    a.output.mkdir(parents=True)
    (a.output / "before.kat.sha256").write_bytes(before)
    for path, data, published in writes:
        (a.output / ("before-" + path.name)).write_bytes(published)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    manifest.write_text("\n".join(" ".join(e) for e in entries) + "\n")
    (a.output / "ledger.json").write_text(json.dumps({
        "kind": "independent-specification-adapted-author-driver",
        "revision_notice": NOTICE, "source_archive_sha256": PIN,
        "oracle_path": str(a.oracle.resolve()),
        "oracle_sha256": hashlib.sha256(a.oracle.read_bytes()).hexdigest(),
        "revised_vectors_published": False,
        "old_profile_published_checks": 12, "revised_profile_vector_checks": 12,
        "changes": changes,
    }, indent=2) + "\n")
    print("Bound six revised instances to 12 independent revision vectors; published baseline checks passed")


if __name__ == "__main__":
    main()
