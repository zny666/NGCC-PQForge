#!/usr/bin/env python3
"""Retrieve KAT files from pinned author releases into an external cache."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tarfile
import zipfile


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--catalog", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--only", nargs="+", required=True)
    a = p.parse_args()
    a.output.mkdir(parents=True, exist_ok=True)
    rows = json.loads(a.catalog.read_text())
    receipts = []

    def save(identity, name, data, url):
        path = Path(name)
        if not path.name.startswith("KAT_") or path.suffix.lower() != ".txt":
            return
        dest = a.output / identity / "vectors" / path
        if ".." in path.parts or path.is_absolute():
            raise ValueError("invalid archive vector path")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        receipts.append({"id": identity, "source_url": url, "path": str(dest),
                         "sha256": hashlib.sha256(data).hexdigest()})

    for row in rows:
        identity = row["id"]
        if identity not in a.only:
            continue
        url = row["source_url"]
        directory = a.output / identity
        directory.mkdir(parents=True, exist_ok=True)
        match = re.match(r"(https://github.com/[^/]+/[^/]+)/(?:commit|tree)/([0-9a-f]{40})", url)
        if match:
            repo = directory / "repository"
            with (directory / "fetch.log").open("w") as log:
                if not (repo / ".git").exists():
                    subprocess.run(["git", "init", "-q", str(repo)], check=True, stdout=log, stderr=log)
                    subprocess.run(["git", "-C", str(repo), "fetch", "--depth", "1", match[1] + ".git", match[2]],
                                   check=True, stdout=log, stderr=log)
                    subprocess.run(["git", "-C", str(repo), "checkout", "--detach", "FETCH_HEAD"],
                                   check=True, stdout=log, stderr=log)
                actual = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
                if actual != match[2]:
                    raise ValueError(f"{identity}: author commit mismatch")
            for path in repo.rglob("KAT_*.txt"):
                save(identity, str(path.relative_to(repo)), path.read_bytes(), url)
        else:
            archive = directory / ("release.tar.gz" if url.endswith(".tar.gz") else "release.zip")
            with (directory / "fetch.log").open("w") as log:
                if not archive.exists():
                    subprocess.run(["curl", "-L", "--fail", "-A", "Mozilla/5.0", url, "-o", str(archive)],
                                   check=True, stdout=log, stderr=log)
            expected = [entry["sha256"] for entry in row.get("archives", [])]
            sha = hashlib.sha256(archive.read_bytes()).hexdigest()
            if expected and sha not in expected:
                raise ValueError(f"{identity}: author archive hash differs from pinned catalog")
            if archive.name.endswith(".tar.gz"):
                with tarfile.open(archive) as t:
                    for entry in t.getmembers():
                        if entry.isfile() and Path(entry.name).name.startswith("KAT_") and entry.name.endswith(".txt"):
                            save(identity, entry.name, t.extractfile(entry).read(), url)
            else:
                with zipfile.ZipFile(archive) as z:
                    for entry in z.infolist():
                        if not entry.is_dir():
                            save(identity, entry.filename, z.read(entry), url)
        print(f"{identity}: {sum(r['id'] == identity for r in receipts)} author KAT files", flush=True)
    (a.output / "vectors.json").write_text(json.dumps(receipts, indent=2) + "\n")


if __name__ == "__main__":
    main()
