#!/usr/bin/env python3
"""Include a built pending repair without assigning it completed validation."""
import argparse
import ctypes as C
import hashlib
import json
from pathlib import Path
import shutil

from promote_ngcc_sources import Common, compiled_file, tree
from source_snapshot import source_commit


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--trial", type=Path, required=True)
    p.add_argument("--snapshot", type=Path, required=True)
    a = p.parse_args()
    build = json.loads((a.trial / "build.json").read_text())
    source_commit(a.snapshot, build["source_commit"])
    changes, modules = [], []
    for candidate in build["candidates"]:
        if candidate["build_exit"]:
            raise ValueError("pending source must at least have a successful build")
        identity = candidate["id"]
        for text in candidate["libraries"]:
            module = Path(text)
            library = C.CDLL(str(module))
            library.ngcc_meta.restype = C.POINTER(Common)
            metadata = library.ngcc_meta().contents
            relative = Path(metadata.source_dir.decode())
            if (metadata.id.decode() != identity or relative.is_absolute() or
                    ".." in relative.parts):
                raise ValueError("pending module has an invalid source identity")
            origin = module.parents[2] / identity / relative
            for filename, digest in tree(origin).items():
                path = origin / filename
                if (compiled_file(path) or path.name == ".DS_Store" or path.suffix.lower() in
                        {".o", ".so", ".a", ".dylib", ".exe", ".zip", ".pyc", ".log", ".tmp"}):
                    continue
                target = a.snapshot / identity / relative / filename
                before = sha(target)
                if before == digest:
                    continue
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(path, target)
                changes.append({"path": str(target.relative_to(a.snapshot)),
                                "before_sha256": before, "after_sha256": digest})
            modules.append({"id": identity, "instance": metadata.instance.decode(),
                            "module_sha256": sha(module), "status": "validation-pending"})
        makefile = a.trial / "source" / identity / "Makefile"
        target = a.snapshot / identity / "Makefile"
        if sha(makefile) != sha(target):
            before = sha(target)
            shutil.copy2(makefile, target)
            changes.append({"path": str(target.relative_to(a.snapshot)),
                            "before_sha256": before, "after_sha256": sha(target)})
    receipt = a.snapshot / "pending-source-revisions.json"
    receipt.write_text(json.dumps({
        "source_commit": build["source_commit"], "trial_build_sha256": sha(a.trial / "build.json"),
        "scope": "Built corrected source included; complete three-mode validation remains pending",
        "modules": modules, "changes": changes,
    }, indent=2) + "\n")
    promotion = a.snapshot / "pqforge-source-promotion.json"
    base = json.loads(promotion.read_text())
    base["scope"] = (
        "Source-only baseline of the measured package; additional pending source changes "
        "are listed in pending-source-revisions.json; compiled modules are not distributed")
    promotion.write_text(json.dumps(base, indent=2) + "\n")
    upstream = a.snapshot / "upstream.json"
    document = json.loads(upstream.read_text())
    document["pending_revision_receipt"] = receipt.name
    document["validation_scope"] = (
        "120 complete repair receipts; corrected UVW source included with validation pending")
    for path in a.snapshot.rglob("*"):
        if path.is_file() and (compiled_file(path) or path.name == ".DS_Store" or path.suffix.lower() in
                               {".o", ".so", ".a", ".dylib", ".exe", ".pyc", ".log", ".tmp"}):
            path.unlink()
    document["files"] = {str(path.relative_to(a.snapshot)): sha(path)
                         for path in sorted(a.snapshot.rglob("*"))
                         if path.is_file() and path != upstream}
    upstream.write_text(json.dumps(document, indent=2) + "\n")
    print(f"Included {len(modules)} pending source profiles and {len(changes)} changed files")


if __name__ == "__main__":
    main()
