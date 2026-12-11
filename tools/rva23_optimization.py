#!/usr/bin/env python3
"""Build and validate RISC-V (RVA23 target) assembly overlays without changing reference inputs.

Port of arm_optimization.py for native riscv64 hosts (measured target: SpacemiT K3,
RVA23U64 subset). Overlays must not depend on extensions absent from the host ISA
string; required_features are verified against /proc/cpuinfo before building.
"""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import re
import shutil
import subprocess
import tempfile

from build_selection import candidate_workspace, reference_parameters
from source_snapshot import source_commit

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "vendor/ngcc"
OPT = ROOT / "vendor/ngcc-opt-rva23"
BACKEND = "RVA23_Assembly"
# Extensions the overlay kernels may rely on beyond the vendor compiler default.
MARCH_ADDITIONS = ("zbc", "zvbc", "zvkb", "zvkg", "zvkned", "zvknha", "zvknhb")


# Profile/hint extensions the vendor compiler default may carry that Linux does
# not enumerate in /proc/cpuinfo; trusted from the configured toolchain.
NON_ENUMERATED = {"zic64b", "ziccamoa", "ziccif", "zicclsm", "ziccrse",
                  "zmmul", "za64rs", "supm"}


def march_missing(march, features):
    requested = set(re.findall(r"[a-z][a-z0-9]*", march.split("_", 1)[1])) if "_" in march else set()
    return sorted(name for name in requested
                  if name not in features and not name.startswith("zvl")
                  and name not in NON_ENUMERATED)


def compiler_defaults():
    """Native gcc configured -march/-mtune (vendor tuning, e.g. zvl256b and
    spacemit-x100, materially changes codegen; dropping them halved AES throughput
    in measurement). Overlays keep the default base and add crypto extensions."""
    probe = subprocess.run(["gcc", "-O2", "-c", "-x", "c", "/dev/null",
                            "-o", "/dev/null", "-###"],
                           capture_output=True, text=True, check=True)
    march = re.search(r"-march=([^\s\"]+)", probe.stderr)
    tune = re.search(r"-mtune=([^\s\"]+)", probe.stderr)
    if not march:
        raise ValueError("cannot determine native gcc default -march")
    return march.group(1).strip("'\""), tune.group(1).strip("'\"") if tune else None


def overlay_march(config):
    if config.get("march"):
        return config["march"], config.get("mtune")
    base, tune = compiler_defaults()
    present = set(base.split("_"))
    additions = [name for name in MARCH_ADDITIONS if name not in present]
    return "_".join([base] + additions), config.get("mtune") or tune


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(data, indent=2) + "\n")
    temporary.replace(path)


def isa_features():
    text = Path("/proc/cpuinfo").read_text()
    match = re.search(r"^isa\s*:\s*(\S+)", text, re.MULTILINE)
    if not match:
        raise ValueError("cannot read RISC-V ISA string from /proc/cpuinfo")
    isa = match.group(1)
    tokens = isa.split("_")
    base = re.match(r"rv(?:32|64)([a-z]+)", tokens[0])
    features = set(base.group(1)) if base else set()
    features.update(tokens[1:])
    return isa, features


def measure_vlen():
    with tempfile.TemporaryDirectory(prefix="pqf-vlen-") as tmp:
        source = Path(tmp) / "vlenb.c"
        binary = Path(tmp) / "vlenb"
        source.write_text('#include <stdio.h>\nint main(){unsigned long v;'
                          'asm volatile("csrr %0, vlenb":"=r"(v));'
                          'printf("%lu\\n", v*8);return 0;}\n')
        subprocess.run(["gcc", "-march=rv64gcv", str(source), "-o", str(binary)],
                       check=True, capture_output=True)
        return int(subprocess.check_output([str(binary)], text=True).strip())


def host():
    if platform.machine() != "riscv64":
        raise ValueError("RVA23 assembly overlays require a native riscv64 host")
    isa, features = isa_features()
    return {"architecture": platform.machine(), "os": platform.platform(),
            "logical_cpus": __import__("os").cpu_count(),
            "isa": isa, "vlen_bits": measure_vlen(),
            "features": {name: "1" for name in sorted(features)}}


def catalog(output, work):
    inventory = json.loads((ROOT / "metadata/ngcc/candidates.json").read_text())
    statuses = json.loads((ROOT / "benchmarks/data/rva23/performance.json").read_text())["statuses"]
    by_module = {row["module"]: row for row in statuses}
    rows = []
    for row in inventory["candidates"]:
        if not row["included"]:
            continue
        parameters = []
        for label in reference_parameters(SOURCE, work, row["id"]):
            prior = by_module.get(f"{row['id']}/lib/lib{label}.so", {})
            parameters.append({"parameter": label, "baseline_status": prior.get("status", "missing"),
                               "status": "queued", "pass_speedup": 2.5, "target_speedup": 3.5})
        rows.append({"id": row["id"], "name": row["name"], "type": row["type"],
                     "asm_directory": f"vendor/ngcc-opt-rva23/{row['id']}/asm",
                     "parameters": parameters})
    document = {"schema": 1, "target": host(), "baseline": "vendor/ngcc",
                "acceptance": "correctness and KAT pass; paired end-to-end speedup >= 2.5; "
                              "KEM/signature sum API operations, KEX complete_protocol, hash API",
                "candidates": rows}
    write(output, document)
    return document


def prepare_api(work):
    work.mkdir(parents=True, exist_ok=True)
    api = work / "api"
    if api.is_symlink():
        raise ValueError("assembly workspace must use its own writable API copy")
    shutil.copytree(SOURCE / "api", api, dirs_exist_ok=True)
    path = api / "link_rules.mk"
    text = path.read_text()
    # These hooks run after candidate source discovery and before object enumeration.
    marker = "OBJS_$(1) :="
    hook = (
        "SRCFILES_$(1) := $$(filter-out $$(PQF_REMOVE_$(1)),$$(SRCFILES_$(1)))\n"
        "SRCFILES_$(1) += $$(PQF_ADD_$(1))\n"
        "INC_$(1) += $$(PQF_INC_$(1))\n"
        "DEFS_$(1) += $$(PQF_DEFS_$(1))\n"
    )
    if text.count(marker) != 1:
        raise ValueError("reference build rules changed; overlay hook needs review")
    text = text.replace(marker, hook + marker)
    original = """-DNGCC_VARIANT='"$$(if $$(findstring Optimi,$(2)),Optimized_Implementation,Reference_Implementation)"'"""
    if text.count(original) != 1:
        raise ValueError("reference backend identity contract changed")
    text = text.replace(original, f"""-DNGCC_VARIANT='"{BACKEND}"'""")
    asm_rule = ("else ifeq ($$(suffix $(2)),.S)\n"
                "\t$(CC) $(NGCC_CFLAGS)")
    if text.count(asm_rule) != 1:
        raise ValueError("reference assembly compilation contract changed")
    text = text.replace(asm_rule, asm_rule.replace("NGCC_CFLAGS", "NGCC_ASFLAGS"))
    path.write_text(text)


def safe_input(path, base):
    result = (base / path).resolve(strict=True)
    if not result.is_relative_to(OPT.resolve()):
        raise ValueError("overlay source escapes optimization tree")
    return result


def overlay_inputs(base):
    """Hash candidate inputs and only the shared files they actually include."""
    pending = [path for path in base.rglob("*") if path.is_file()
               and path.suffix in (".c", ".h", ".S", ".inc", ".json")]
    result = {}
    while pending:
        path = pending.pop().resolve()
        key = str(path.relative_to(ROOT.resolve()))
        if key in result:
            continue
        result[key] = sha(path)
        if path.suffix == ".json":
            continue
        for include in re.findall(r'^\s*#\s*include\s*[<"]([^">]+)[">]',
                                  path.read_text(), re.MULTILINE):
            dependency = (path.parent / include).resolve()
            if (dependency.is_file() and dependency.is_relative_to(OPT.resolve())):
                pending.append(dependency)
    return result


def source_listing(directory, parameter):
    query = directory / ".pqf-source-query.mk"
    query.write_text("include Makefile\n.PHONY: pqf-source-list\n"
                     f"pqf-source-list:\n\t@$(foreach s,$(SRCFILES_{parameter}),echo '$(s)';)\n")
    return subprocess.check_output(["make", "-s", "-f", str(query), "pqf-source-list"],
                                   cwd=directory, text=True).splitlines()


def build(identity, parameters, work, output, jobs=1, module_root=None):
    target_host = host()
    inventory = json.loads((ROOT / "metadata/ngcc/candidates.json").read_text())
    pin = source_commit(SOURCE, inventory["harness_commit"])
    description = OPT / identity / "implementation.json"
    config = json.loads(description.read_text())
    if config.get("schema") != 1 or config.get("id") != identity:
        raise ValueError("invalid assembly implementation identity")
    available = config["parameters"]
    selected = available if not parameters else parameters
    if set(selected) - set(available):
        raise ValueError("assembly implementation does not cover requested parameters")
    march, mtune = overlay_march(config)
    missing = march_missing(march, target_host["features"])
    if missing:
        raise ValueError("march requests extensions absent from host ISA: " + ", ".join(missing))
    required = config.get("required_features", [])
    missing = [name for name in required if name not in target_host["features"]]
    if missing:
        raise ValueError("missing host ISA features: " + ", ".join(missing))
    prepare_api(work)
    api = work / "api"
    renamed_api = work / ".pqf-api"
    api.rename(renamed_api)
    previous_makefile = work / identity / "Makefile"
    if previous_makefile.exists() and not previous_makefile.is_symlink():
        previous_makefile.unlink()
    try:
        directory = candidate_workspace(SOURCE, work, identity)
        (work / "api").unlink()
    finally:
        renamed_api.rename(api)
    original_makefile = directory / "Makefile"
    if original_makefile.is_symlink():
        original_makefile.unlink()
    original_makefile.write_text((SOURCE / identity / "Makefile").read_text())
    base = description.parent
    assembly = [safe_input(path, base) for path in config["assembly"]]
    if not assembly or any(path.suffix != ".S" or not path.is_relative_to(base / "asm") for path in assembly):
        raise ValueError("each implementation must compile real .S inputs from its candidate asm directory")
    inputs = overlay_inputs(base)
    overrides = []
    compile_flags = "-O2 -fPIC -std=gnu11 -D_GNU_SOURCE -fwrapv -fno-strict-aliasing"
    compile_flags += " -Wno-error=implicit-function-declaration -Wno-error=incompatible-pointer-types"
    compile_flags += f" -Wno-error=int-conversion -Wno-error=implicit-int -march={march}"
    if mtune:
        compile_flags += f" -mtune={mtune}"
    cpp_flags = "-O2 -fPIC -std=gnu++17 -D_GNU_SOURCE -fwrapv -fno-strict-aliasing"
    compile_flags += f" -I{ROOT / 'tools/compat/riscv'}"
    cpp_flags += f" -I{ROOT / 'tools/compat/riscv'}"
    assembly_flags = f"-O2 -fPIC -march={march}"
    for parameter in selected:
        files = source_listing(directory, parameter)
        removed, added = [], list(assembly)
        entry = config.get("overrides", {}).get(parameter, config.get("default", {}))
        for suffix, replacement in entry.get("replace", {}).items():
            matches = [file for file in files if file.endswith(suffix)]
            if len(matches) != 1:
                raise ValueError(f"{identity}/{parameter}: expected one source ending {suffix}: {matches}")
            removed.extend(matches)
            added.append(safe_input(replacement, base))
        added += [safe_input(path, base) for path in entry.get("add", [])]
        include_dirs = [safe_input(path, base) for path in entry.get("include_dirs", [])]
        for path in added:
            inputs[str(path.relative_to(ROOT))] = sha(path)
        overrides += [f"PQF_REMOVE_{parameter} := {' '.join(removed)}",
                      f"PQF_ADD_{parameter} := {' '.join(map(str, added))}",
                      f"PQF_INC_{parameter} := {' '.join('-I'+str(p) for p in include_dirs)}",
                      f"PQF_DEFS_{parameter} := {' '.join(entry.get('defines', []))}"]
    makefile = directory / "assembly.mk"
    makefile.write_text("\n".join(overrides) + "\ninclude Makefile\n")
    targets = [f"lib/lib{parameter}.so" for parameter in selected]
    command = ["make", "-f", "assembly.mk", "-B", f"-j{jobs}", *targets,
               "CC=gcc", "CXX=g++", f"NGCC_CFLAGS={compile_flags}",
               f"NGCC_CXXFLAGS={cpp_flags}", f"NGCC_ASFLAGS={assembly_flags}"]
    output.mkdir(parents=True, exist_ok=True)
    snapshot_key = hashlib.sha256(json.dumps(inputs, sort_keys=True).encode()).hexdigest()
    snapshot = output / "sources" / snapshot_key
    for relative, digest in inputs.items():
        original = ROOT / relative
        if sha(original) != digest:
            raise RuntimeError("optimization input changed before source snapshot")
        destination = snapshot / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(original, destination)
        if sha(destination) != digest:
            raise RuntimeError("optimization input changed during source snapshot")
    log = output / f"{identity}.build.log"
    with log.open("w") as file:
        code = subprocess.run(command, cwd=directory, stdout=file, stderr=subprocess.STDOUT).returncode
    libraries = []
    if code == 0:
        for relative in targets:
            source = directory / relative
            dest = (module_root or output / "modules") / identity / relative
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, dest)
            libraries.append({"id": identity, "path": f"{identity}/{relative}", "sha256": sha(dest),
                              "backend": BACKEND, "parameter": source.stem.removeprefix("lib")})
    receipt = {"schema": 1, "source_commit": pin, "architecture": platform.machine(),
               "backend": BACKEND, "host": target_host, "inputs_sha256": inputs,
               "source_snapshot": str(snapshot.resolve()),
               "compile_flags": compile_flags, "cxxflags": cpp_flags,
               "assembly_flags": assembly_flags, "march": march, "mtune": mtune,
               "command": command,
               "id": identity, "parameters": selected, "build_exit": code,
               "log": str(log), "modules": libraries}
    write(output / f"{identity}.build.json", receipt)
    if code:
        raise RuntimeError(f"assembly build failed; inspect {log}")
    if any(sha(ROOT / path) != digest for path, digest in inputs.items()):
        raise RuntimeError("optimization inputs changed during compilation; rebuild from stable inputs")
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("catalog", "build"))
    parser.add_argument("--id")
    parser.add_argument("--parameter", action="append")
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--module-root", type=Path)
    args = parser.parse_args()
    if args.work.resolve().is_relative_to(ROOT) or args.work.resolve().is_relative_to(SOURCE):
        parser.error("use an isolated workspace outside the repository")
    try:
        if args.action == "catalog":
            catalog(args.output, args.work)
        else:
            if not args.id:
                parser.error("build requires --id")
            build(args.id, args.parameter, args.work, args.output, args.jobs, args.module_root)
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()