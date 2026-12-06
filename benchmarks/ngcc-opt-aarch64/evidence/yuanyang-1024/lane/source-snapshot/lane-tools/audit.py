import json
import shlex
import shutil
from pathlib import Path
from driver import L, run, lib, save, sha, ref

def main():
    def once(argv, name, **kwargs):
        if not (L/(name+".exit.json")).exists():
            return run(argv, name, **kwargs)
        assert json.loads((L/(name+".exit.json")).read_text())["exit"] == 0
    for side in ("installed", "candidate"):
        once(["otool", "-L", lib(side)], "dylibs-"+side)
        once(["otool", "-tvV", lib(side)], "disassembly-"+side)
        once(["nm", "-g", lib(side)], "symbols-"+side)
    for name, argv in (
        ("compiler-version", ["clang", "--version"]),
        ("compiler-location", ["xcrun", "--find", "clang"]),
        ("sdk-location", ["xcrun", "--show-sdk-path"]),
        ("sdk-version", ["xcrun", "--show-sdk-version"]),
        ("sdk-build", ["xcrun", "--show-sdk-build-version"]),
        ("system-version", ["sw_vers"]),
        ("host", ["uname", "-a"])):
        once(argv, name)
    dependencies = []
    for side, logname, cwd in (
        ("candidate", "tool-arm_optimization-4.stdout", L/"candidate/work/kem-40"),
        ("installed", "installed/build/kem-40.build.log", L/"installed/work/kem-40")):
        # Locate the actual make working tree from the recorded command, never guess selection.
        if side == "candidate":
            command = json.loads((L/(logname.replace(".stdout", ".command.json"))).read_text())
            cwd = Path(command["cwd"])
        for i, line in enumerate((L/logname).read_text().splitlines()):
            if not line.startswith("clang ") or " -c " not in line:
                continue
            argv = shlex.split(line)
            pos = argv.index("-o"); del argv[pos:pos+2]
            argv.remove("-c")
            argv += ["-M", "-MT", "proof"]
            tag = f"dependency-{side}-{i}"
            once(argv, tag, cwd=cwd)
            text = (L/(tag+".stdout")).read_text().replace("\\\n", "")
            tokens = shlex.split(text.split(":", 1)[1])
            paths = []
            for token in tokens:
                p = Path(token)
                if not p.is_absolute(): p = cwd/p
                p = p.resolve(strict=True)
                paths.append(str(p))
            dependencies.append({"side": side, "source_command": line, "command_record": tag+".command.json",
                                 "dependencies": paths})
    closure = L/"dependency-closure"
    closure.mkdir(exist_ok=True)
    originals = {}
    for record in dependencies:
        for value in record["dependencies"]:
            p = Path(value)
            if value in originals: continue
            digest = sha(p)
            dest = closure/digest/p.name
            dest.parent.mkdir(exist_ok=True)
            if not dest.exists(): shutil.copy2(p, dest)
            originals[value] = {"sha256": digest, "snapshot": str(dest.relative_to(L))}
    compiler = Path((L/"compiler-location.stdout").read_text().strip()).resolve(strict=True)
    sdk = Path((L/"sdk-location.stdout").read_text().strip())
    identities = {"clang": {"path": str(compiler), "sha256": sha(compiler)}, "sdk_path": str(sdk),
                  "sdk_version": (L/"sdk-version.stdout").read_text().strip(),
                  "sdk_build": (L/"sdk-build.stdout").read_text().strip(),
                  "runtime": "macOS libSystem in dyld shared cache; no standalone runtime file on this OS"}
    for name, path in (("sdk_settings", sdk/"SDKSettings.json"), ("libSystem_tbd", sdk/"usr/lib/libSystem.tbd")):
        if path.exists():
            dest = closure/name/path.name; dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, dest)
            identities[name] = {"path": str(path), "sha256": sha(path), "snapshot": str(dest.relative_to(L))}
    save(L/"dependency-audit.json", {"compile_units": dependencies, "closure": originals,
         "tool_sdk_external_identities": identities,
         "abi": "yy1024_forward4 leaf uses only x0-x4,v0-v6,v16-v17; no x18, x19-x29, v8-v15, SP writes or calls. Return uses unchanged x30. Static source + actual object disassembly, no dynamic ABI sentinel claim.",
         "range_proof": "a*b<q^2<2^62; lowword*m multiplier<2^32; sum<q^2+(2^32-1)*q<2^64; Montgomery highword<2q<2^32. Subtract q then sign correction equals unsigned reference because canonical result<q<2^31. Add/sub use same canonical range signed mask; count is power-of-two ht>=4, disjoint halves.",
         "libraries": {s: {"path": str(lib(s)), "sha256": sha(lib(s))} for s in ("installed","candidate")}})
    print("dependency closure", len(originals), "compile units", len(dependencies))

if __name__ == "__main__":
    main()
