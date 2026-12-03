#!/usr/bin/env python3
"""Resolve candidate/parameter/backend selection for CMake and NGCC builds."""
import argparse
import json
from pathlib import Path
import platform
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
GENERATED = {"build", "lib", "src", "results", "kat", "__pycache__"}
LEVELS = ("128", "192", "256", "384", "512")


def candidate_workspace(source, work, identity):
    """Keep Makefile parse-time symlinks and all build outputs outside the source."""
    source, work = Path(source).resolve(), Path(work).resolve()
    if work.is_relative_to(source):
        raise ValueError("reference work directory must be outside the source snapshot")
    work.mkdir(parents=True, exist_ok=True)
    api = work / "api"
    if not api.exists():
        api.symlink_to(source / "api", target_is_directory=True)
    elif api.resolve() != source / "api":
        raise ValueError("work directory belongs to a different source snapshot")
    target = work / identity
    target.mkdir(exist_ok=True)
    for entry in (source / identity).iterdir():
        if entry.name in GENERATED:
            continue
        dest = target / entry.name
        # Yuanyang's Makefile rewrites KAT aliases even for `make list`.
        # Keep that directory writable locally, never through a source symlink.
        if entry.name == "kat_ref" and entry.is_dir():
            if dest.is_symlink():
                dest.unlink()
            if not dest.exists():
                shutil.copytree(entry, dest, symlinks=True)
            continue
        if not dest.exists() and not dest.is_symlink():
            dest.symlink_to(entry, target_is_directory=entry.is_dir())
        elif dest.resolve() != entry.resolve():
            raise ValueError(f"work input differs from source: {dest}")
    return target


def reference_parameters(source, work, identity):
    directory = candidate_workspace(source, work, identity)
    text = subprocess.check_output(
        ["make", "--no-print-directory", "-s", "-C", str(directory), "list"], text=True)
    labels = [line.split("  ->  ", 1)[0] for line in text.splitlines() if "  ->  " in line]
    if not labels or len(labels) != len(set(labels)):
        raise ValueError(f"invalid parameter inventory for {identity}")
    if any(not re.fullmatch(r"[A-Za-z0-9_+.,()=-]+", label) for label in labels):
        raise ValueError(f"unsafe parameter target in {identity}")
    return labels


def integrated_parameter(identity, level):
    return (f"Scloudplus-{level}-AES-packed10" if identity == "kem-35"
            else f"MAMBA-Frost-{level}")


def parameter_level(identity, parameter):
    return next((level for level in LEVELS
                 if parameter == integrated_parameter(identity, level)), None)


def string_list(value, field):
    if not isinstance(value, list) or not value or any(
            not isinstance(item, str) or not item for item in value):
        raise ValueError(f"{field} must be a nonempty list of strings")
    if len(value) != len(set(value)):
        raise ValueError(f"duplicate {field}")
    return value


def resolve_selection(document, source, work, architecture=None, simd=True, levels=LEVELS):
    if not isinstance(document, dict) or set(document) - {"schema", "candidates"}:
        raise ValueError("selection must contain only schema and candidates")
    if document.get("schema") != 1:
        raise ValueError("unsupported selection schema")
    rows = document.get("candidates")
    if not isinstance(rows, list):
        raise ValueError("candidates must be a list (use [] for core-only)")
    inventory = json.loads((ROOT / "metadata/ngcc/candidates.json").read_text())
    known = {row["id"] for row in inventory["candidates"] if row["included"]}
    arch = architecture or {"arm64": "aarch64", "AMD64": "x86_64"}.get(
        platform.machine(), platform.machine())
    result, seen = [], set()
    for row in rows:
        if not isinstance(row, dict) or set(row) - {"id", "parameters", "backends"}:
            raise ValueError("candidate entries accept only id, parameters and backends")
        identity = row.get("id")
        if not isinstance(identity, str) or identity not in known:
            raise ValueError(f"unknown or excluded candidate: {identity}")
        if identity in seen:
            raise ValueError(f"duplicate candidate: {identity}")
        seen.add(identity)
        backends = string_list(row.get("backends", ["auto"]), "backends")
        if "auto" in backends:
            if backends != ["auto"]:
                raise ValueError("auto cannot be combined with explicit backends")
            backends = ["scalar"] if identity in ("kem-20", "kem-35") else ["reference"]
            if identity == "kem-35" and simd and arch in ("aarch64", "x86_64"):
                backends.append("neon" if arch == "aarch64" else "avx2")
        supported = {"reference"}
        assembly_manifest = ROOT / "vendor/ngcc-opt-aarch64" / identity / "implementation.json"
        if arch == "aarch64" and assembly_manifest.is_file():
            supported.add("asm")
        if identity in ("kem-20", "kem-35"):
            supported.add("scalar")
        if identity == "kem-35" and arch in ("aarch64", "x86_64"):
            supported.add("neon" if arch == "aarch64" else "avx2")
        if set(backends) - supported:
            raise ValueError(f"{identity}: unavailable backends {sorted(set(backends) - supported)}; "
                             f"supported on {arch}: {sorted(supported)}")
        native = set(backends) - {"reference", "asm"}
        default = [integrated_parameter(identity, level) for level in levels] if native else ["all"]
        parameters = string_list(row.get("parameters", default), "parameters")
        if parameters == ["all"]:
            parameters = ([integrated_parameter(identity, level) for level in LEVELS] if native
                          else reference_parameters(source, work, identity))
        elif "all" in parameters:
            raise ValueError("all cannot be combined with explicit parameters")
        else:
            parameters = [integrated_parameter(identity, parameter)
                          if identity in ("kem-20", "kem-35") and parameter in LEVELS
                          else parameter for parameter in parameters]
        if len(parameters) != len(set(parameters)):
            raise ValueError(f"{identity}: duplicate resolved parameters")
        if native and any(parameter_level(identity, parameter) is None for parameter in parameters):
            raise ValueError(f"{identity}: selected parameter has no integrated backend; "
                             "use backend reference for the other submission parameters")
        if set(backends) & {"reference", "asm"}:
            available = reference_parameters(source, work, identity)
            if set(parameters) - set(available):
                raise ValueError(f"{identity}: unknown parameters {sorted(set(parameters) - set(available))}; "
                                 f"available: {available}")
        if "asm" in backends:
            assembly = json.loads(assembly_manifest.read_text())
            if set(parameters) - set(assembly["parameters"]):
                raise ValueError(f"{identity}: assembly backend does not cover all selected parameters")
        result.append({"id": identity, "parameters": parameters, "backends": backends})
    return {"schema": 1, "candidates": result}


def write_cmake(plan, destination):
    lines = []
    for identity, prefix in (("kem-35", "sc"), ("kem-20", "fr")):
        row = next((r for r in plan["candidates"] if r["id"] == identity), None)
        native = [b for b in row["backends"] if b not in ("reference", "asm")] if row else []
        levels = [parameter_level(identity, p) for p in row["parameters"]] if native else []
        lines += [f'set({prefix}_levels "{";".join(levels)}")',
                  f'set({prefix}_backends "{";".join(native)}")']
    refs = [r["id"] for r in plan["candidates"] if "reference" in r["backends"]]
    lines.append(f'set(pqf_reference_candidates "{";".join(refs)}")')
    assembly = [r["id"] for r in plan["candidates"] if "asm" in r["backends"]]
    lines.append(f'set(pqf_assembly_candidates "{";".join(assembly)}")')
    Path(destination).write_text("\n".join(lines) + "\n")


def selected_artifacts(plan):
    """Relative paths owned by a build plan, never arbitrary user paths."""
    artifacts = set()
    for row in plan["candidates"]:
        for parameter in row["parameters"]:
            for backend in row["backends"]:
                if backend == "reference":
                    artifacts.add(f"modules/{row['id']}/lib/lib{parameter}.so")
                elif backend == "asm":
                    artifacts.add(f"asm-modules/{row['id']}/lib/lib{parameter}.so")
                else:
                    prefix = "scloud" if row["id"] == "kem-35" else "frost"
                    level = parameter_level(row["id"], parameter)
                    for suffix in ("dylib", "so"):
                        artifacts.add(f"lib/libpqf_{prefix}_{level}_{backend}.{suffix}")
    return artifacts


def prune_previous_selection(previous, current, build):
    for relative in selected_artifacts(previous) - selected_artifacts(current):
        path = build / relative
        if not path.resolve().is_relative_to(build.resolve()):
            raise ValueError("managed artifact escaped the build directory")
        path.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--selection", type=Path)
    parser.add_argument("--candidate", action="append", default=[])
    parser.add_argument("--parameters", action="append", default=[])
    parser.add_argument("--backends", action="append", default=[])
    parser.add_argument("--architecture", default=None)
    parser.add_argument("--simd", choices=("ON", "OFF"), default="ON")
    parser.add_argument("--levels", default=";".join(LEVELS))
    parser.add_argument("--output", type=Path)
    parser.add_argument("--cmake", type=Path)
    parser.add_argument("--list-candidate", help="List exact submission parameters without building")
    parser.add_argument("--prune-build-root", type=Path)
    args = parser.parse_args()
    try:
        if args.list_candidate:
            plan = resolve_selection(
                {"schema": 1, "candidates": [{"id": args.list_candidate, "backends": ["reference"]}]},
                args.source, args.work, args.architecture)
            print("\n".join(plan["candidates"][0]["parameters"]))
            return
        if not args.output or not args.cmake:
            parser.error("--output and --cmake are required when resolving a build")
        if args.selection:
            if args.candidate or args.parameters or args.backends:
                raise ValueError("selection file cannot be combined with candidate overrides")
            document = json.loads(args.selection.read_text())
        else:
            rows = [{"id": identity} for identity in args.candidate]
            for field, overrides in (("parameters", args.parameters), ("backends", args.backends)):
                for override in overrides:
                    identity, values = override.split("=", 1)
                    row = next((r for r in rows if r["id"] == identity), None)
                    if row is None:
                        raise ValueError(f"override for unselected candidate {identity}")
                    row[field] = values.split(";")
            document = {"schema": 1, "candidates": rows}
        plan = resolve_selection(document, args.source, args.work, args.architecture,
                                 args.simd == "ON", args.levels.split(";"))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        if args.prune_build_root and args.output.exists():
            previous = json.loads(args.output.read_text())
            # Validate old plans before deriving managed file paths.
            previous = resolve_selection(previous, args.source, args.work, args.architecture)
            prune_previous_selection(previous, plan, args.prune_build_root)
        content = json.dumps(plan, indent=2) + "\n"
        if not args.output.exists() or args.output.read_text() != content:
            args.output.write_text(content)
        write_cmake(plan, args.cmake)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
