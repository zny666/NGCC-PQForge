#!/usr/bin/env python3
"""Promote exact selected source profiles into a fresh pinned source worktree."""
import argparse
import ctypes as C
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

from refresh_ngcc_author_kats import canonical


class Common(C.Structure):
    _fields_ = [
        ("magic", C.c_uint32), ("abi", C.c_uint32), ("type", C.c_uint32),
        ("struct_size", C.c_uint32), ("id", C.c_char * 16),
        ("algorithm", C.c_char * 64), ("instance", C.c_char * 64),
        ("variant", C.c_char * 32), ("source_dir", C.c_char * 256),
        ("compiler", C.c_char * 64), ("build_flags", C.c_char * 128),
    ]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compiled_file(path):
    """Recognize author build outputs even when they have no file suffix."""
    if not path.is_file():
        return False
    with path.open("rb") as stream:
        header = stream.read(8)
    return (header[:4] in {b"\x7fELF", b"\xcf\xfa\xed\xfe", b"\xce\xfa\xed\xfe",
                          b"\xfe\xed\xfa\xcf", b"\xfe\xed\xfa\xce",
                          b"\xca\xfe\xba\xbe", b"\xbe\xba\xfe\xca"}
            or header == b"!<arch>\n" or header[:2] == b"MZ")


def snapshot_source_ignore(directory, names):
    """Keep author kat API source directories; candidate-root kat is excluded separately."""
    binary_suffixes = {".o", ".so", ".a", ".dylib", ".dll", ".exe", ".zip", ".7z",
                       ".gz", ".xz", ".tar", ".pdf", ".png", ".jpg", ".jpeg", ".pyc",
                       ".log", ".tmp"}
    return {name for name in names if
            name in {".git", ".DS_Store", "__pycache__", "build", "results", "output"} or
            name.lower().startswith("test_vector") or
            Path(name).suffix.lower() in binary_suffixes or
            compiled_file(Path(directory) / name)}


def tree(path):
    result = {}
    for file in sorted(path.rglob("*")):
        if file.is_file():
            if not file.resolve().is_relative_to(path.resolve()):
                raise ValueError(f"source link escapes its profile: {file}")
            result[str(file.relative_to(path))] = sha(file)
    return result


@lru_cache(maxsize=None)
def vector_files(candidate):
    """Index each read-only origin once rather than walking it per parameter."""
    result = {}
    for path in sorted(candidate.rglob("*")):
        if path.is_file() and "Test_Vectors" in path.parts:
            result.setdefault(path.name, []).append(path)
    return result


def selected_kats(identity, modules, api_instances, collect_vectors=True):
    entries, vectors = {}, {}
    for row in modules:
        if row["id"] != identity:
            continue
        candidate = Path(row["source_origin"]) / identity
        manifest = candidate / "kat.sha256"
        if not manifest.is_file():
            continue
        labels = {api_instances[row["file"]],
                  Path(row["file"]).stem.removeprefix("lib")}
        for line in manifest.read_text().splitlines():
            digest, mode, name = line.split(maxsplit=2)
            if name.split("/", 1)[0] not in labels:
                continue
            if name in entries and entries[name] != line:
                raise ValueError("conflicting selected KAT expectations")
            entries[name] = line
            if not collect_vectors:
                continue
            # Repaired vectors may be outside the implementation profile.
            for vector in vector_files(candidate).get(Path(name).name, []):
                if canonical(vector.read_text(), mode) == digest:
                    relative = vector.relative_to(candidate)
                    data = vector.read_bytes()
                    if relative in vectors and vectors[relative] != data:
                        raise ValueError("conflicting selected KAT vector bytes")
                    vectors[relative] = data
                    break
    return entries, vectors


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True, help="Existing pinned baseline worktree")
    p.add_argument("--composition", type=Path, required=True)
    p.add_argument("--package", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--audit-only", action="store_true")
    p.add_argument("--snapshot", action="store_true",
                   help="Export buildable source files without nested Git or compiled modules")
    a = p.parse_args()
    build = json.loads(a.composition.read_text())
    manifest = json.loads((a.package / "modules.json").read_text())
    if (build["source_commit"] != manifest["source_commit"] or
            build["package_manifest_sha256"] != sha(a.package / "modules.json")):
        raise ValueError("composition does not bind the selected package")
    pin = subprocess.check_output(
        ["git", "-C", str(a.source), "rev-parse", "HEAD"], text=True).strip()
    if pin != build["source_commit"]:
        raise ValueError("baseline source pin differs")
    expected = {(row["id"], Path(row["path"]).name): row for row in manifest["modules"]}
    profiles, candidates, modules = {}, {}, []
    api = tree(a.source / "api")
    for candidate in build["candidates"]:
        identity = candidate["id"]
        for text in candidate["libraries"]:
            module = Path(text)
            entry = expected[(identity, module.name)]
            if sha(module) != entry["sha256"] or sha(a.package / entry["path"]) != entry["sha256"]:
                raise ValueError("selected module bytes changed")
            origin = module.resolve().parents[2]
            if tree(origin / "api") != api:
                raise ValueError("source origins have different common API inputs")
            library = C.CDLL(str(module))
            library.ngcc_meta.restype = C.POINTER(Common)
            metadata = library.ngcc_meta().contents
            relative = Path(metadata.source_dir.decode())
            if (metadata.magic != 0x4347474E or metadata.abi != 1 or
                    metadata.id.decode() != identity or relative.is_absolute() or
                    ".." in relative.parts or relative == Path(".")):
                raise ValueError("invalid source-profile metadata")
            source = origin / identity / relative
            files = tree(source)
            if not files:
                raise ValueError("module source profile is empty")
            key = identity, str(relative)
            if key in profiles and profiles[key]["files"] != files:
                raise ValueError("selected modules require conflicting shared source profiles")
            profiles[key] = {"source": source, "files": files}
            # Prefer a completed replacement's full candidate tree over baseline.
            if identity not in candidates or origin != a.source.resolve():
                candidates[identity] = origin / identity
            modules.append({"id": identity, "file": module.name, "sha256": entry["sha256"],
                            "source_dir": str(relative), "source_origin": str(origin)})
    if len(modules) != len(expected):
        raise ValueError("composition omits package modules")
    print(f"Audited {len(modules)} modules and {len(profiles)} exact source profiles", flush=True)
    if a.audit_only:
        return
    if a.output.exists():
        p.error("use a fresh promotion worktree")
    if a.snapshot:
        a.output.mkdir(parents=True)
    else:
        subprocess.run(["git", "-C", str(a.source), "worktree", "add", "--detach",
                        str(a.output.resolve()), pin], check=True)
    output = a.output.resolve()
    def source_ignore(directory, names):
        if not a.snapshot:
            return set()
        return snapshot_source_ignore(directory, names)

    for name in (("api",) if a.snapshot else ("api", "bin")):
        target = output / name
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(a.source / name, target, symlinks=True, ignore=source_ignore)
    if a.snapshot:
        for name in ("README.md", "LICENSE", "LICENSE.md", "COPYING"):
            if (a.source / name).is_file():
                shutil.copy2(a.source / name, output / ("UPSTREAM-" + name))
    # Generated candidate-root folders are excluded; nested author src/lib
    # folders contain implementation inputs and remain part of the source.
    for identity, source in candidates.items():
        def ignore(directory, names):
            excluded = source_ignore(directory, names)
            if Path(directory) == source:
                excluded |= set(names) & {"build", "lib", "src", "kat", "results"}
            if a.snapshot:
                # The selected profile is copied explicitly below if a
                # parameter actually uses one of these implementation tiers.
                excluded |= set(names) & {"Optimized_Implementation", "Additional_Implementation",
                                         "Others", "Self_Evaluation", "Self_Assessment"}
            return excluded
        target = output / identity
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(source, target, ignore=ignore, symlinks=True)
    for (identity, relative), profile in profiles.items():
        target = output / identity / relative
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(profile["source"], target, symlinks=True, ignore=source_ignore)
        copied = tree(target)
        if ((not a.snapshot and copied != profile["files"]) or
                any(profile["files"].get(name) != digest for name, digest in copied.items())):
            raise ValueError("source bytes changed during promotion")
    # A single candidate manifest can combine parameter-specific provenance.
    # Keep the exact applicable entry from each selected origin.
    for identity in candidates:
        target_manifest = output / identity / "kat.sha256"
        entries = {}
        if target_manifest.is_file():
            entries = {line.split(maxsplit=2)[2]: line
                       for line in target_manifest.read_text().splitlines()}
        instances = next(c["api_instances"] for c in build["candidates"] if c["id"] == identity)
        selected_entries, selected_vectors = selected_kats(
            identity, modules, instances, collect_vectors=not a.snapshot)
        entries.update(selected_entries)
        if entries:
            (output / identity / "kat.sha256").write_text(
                "\n".join(entries[name] for name in sorted(entries)) + "\n")
        if not a.snapshot:
            for relative, data in selected_vectors.items():
                target = output / identity / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
    for row in ([] if a.snapshot else manifest["modules"]):
        target = output / row["path"]
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(a.package / row["path"], target)
        if sha(target) != row["sha256"]:
            raise ValueError("module bytes changed during promotion")
    shutil.copy2(a.package / "modules.json", output / ("validated-modules.json" if a.snapshot else "modules.json"))
    (output / "pqforge-source-promotion.json").write_text(json.dumps({
        "schema": 1, "scope": "Selected source profiles and previously validated module bytes; no rebuild",
        "source_commit": pin, "package_manifest_sha256": sha(a.package / "modules.json"),
        "composition_sha256": sha(a.composition), "modules": modules,
        "profiles": [{"id": identity, "source_dir": relative,
                      "origin": str(profile["source"]), "files": profile["files"]}
                     for (identity, relative), profile in sorted(profiles.items())],
    }, indent=2) + "\n")
    if a.snapshot:
        (output / "upstream.json").write_text(json.dumps({
            "schema": 1, "repository": "https://github.com/ngcc-dev/ngcc-harness",
            "source_commit": pin, "kind": "pqforge-repaired-source-snapshot",
            "candidate_count": len(candidates), "module_count": len(modules),
            "files": tree(output),
            "validation_scope": "120 complete repair receipts; corrected UVW trial remains pending",
            "kat_scope": "Frozen digest manifests included; original bulky vector text remains in upstream archives",
        }, indent=2) + "\n")
    print(f"Promoted exact source profiles and {len(modules)} modules into {output}")


if __name__ == "__main__":
    main()
