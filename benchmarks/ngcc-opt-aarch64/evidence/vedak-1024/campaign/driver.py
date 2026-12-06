"""Cache-only coordinator using the existing four-slot child admission."""
import difflib
import hashlib
import json
import os
from pathlib import Path
import runpy
import shlex
import shutil
import subprocess
import sys
import tarfile
import time

L = Path(__file__).resolve().parent
S = Path("/Users/bytedance/Library/Caches/pqforge-supervision")
R = Path("/Users/bytedance/dev/PQForge")
PRIOR = L.parent / "vedak768-breadth-r07"
PY = "/opt/homebrew/bin/python3.12"
CM = "/Users/bytedance/Library/Caches/trae-xmpk-pptx-qa/lib/python3.12/site-packages/cmake/data/bin/cmake"
HEAD = "ea101dff75507ee7dc2584d5d7c6372eac425ceb"
BASE = "vendor/ngcc-opt-aarch64/hash-27"
sys.path.insert(0, str(S / "four-worker-budget"))
import budget
os.environ["PQF_THREE_SLOT_BUDGET"] = str(budget.BUDGET)
counter = 0


def save(path, data):
    Path(path).write_text(json.dumps(data, indent=2) + "\n")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def run(argv, name, cwd=L, computing=False, accepted=(0,)):
    argv = list(map(str, argv))
    execution = [PY, "-B", str(S / "run_four_native.py"), *argv] if computing or not Path(argv[0]).name.startswith("python") else argv
    save(L / (name + ".command.json"), {"argv": argv, "cwd": str(cwd),
         "execution_argv": execution, "jobs": 1, "threads": 1,
         "admission": "native" if execution != argv else "coordinator"})
    started = time.monotonic()
    with (L / (name + ".stdout")).open("xb") as out, (L / (name + ".stderr")).open("xb") as err:
        p = budget.run(execution, cwd=cwd, stdout=out, stderr=err)
    save(L / (name + ".exit.json"), {"exit": p.returncode, "elapsed_s": time.monotonic()-started})
    print(name, p.returncode, flush=True)
    assert p.returncode in accepted, name
    return p


def lib(side):
    return L / side / "build/modules/hash-27/lib/libVedak-1024.so"


def ref(side):
    return L / side / "project/vendor/ngcc/hash-27/Vedak/Implementations/Reference_Implementation/Vedak-1024"


def overlay():
    return L / "candidate/project" / BASE


action = sys.argv[1]
if action == "setup":
    shutil.copy2(S / "breadth-r09/baseline.json", L / "baseline.json")
    assignments = json.loads((S / "breadth-r09/assignments.json").read_text())
    save(L / "assignment.json", next(a for a in assignments["assignments"] if a["name"] == "vedak1024"))
    shutil.copy2(S / "breadth-r09/contract.md", L / "round-contract.md")
    shutil.copy2(S / "breadth-r06/contract.md", L / "contract.md")
    assert json.loads((L / "baseline.json").read_text())["head"] == HEAD
    run(["git", "-C", R, "archive", "--format=tar", "--output="+str(L/"frozen.tar"), HEAD], "archive")
    for side in ("installed", "candidate"):
        root = L / side / "project"
        root.mkdir(parents=True)
        with tarfile.open(L / "frozen.tar") as archive:
            members = [m for m in archive.getmembers() if not (m.issym() and m.linkname.startswith("/"))]
            archive.extractall(root, members=members, filter="data")
    (overlay() / "glue/Vedak-1024").mkdir()
    shutil.copy2(ref("candidate") / "CryptHash_AlgorithmInstance.c",
                 overlay() / "glue/Vedak-1024/CryptHash_AlgorithmInstance.c")
    source = overlay() / "asm/sbox.S"
    (overlay() / "asm/sbox1024.S").write_text(source.read_text().replace("pqf_vedak512_sbox", "pqf_vedak1024_sbox"))
    shutil.copytree(PRIOR / "timing-source", L / "timing-source")
    shutil.copytree(PRIOR / "runner-provenance", L / "runner-provenance")
    shutil.copy2(PRIOR / "timing-runner", L / "timing-runner")
    shutil.copytree(PRIOR / "parent-tools", L / "parent-tools")
    c = overlay() / "glue/Vedak-1024/CryptHash_AlgorithmInstance.c"
    original = c.read_text()
    start, end = original.index("static void apply_S("), original.index("static void apply_L(")
    replacement = "/* Bytewise nibble substitution over exactly 40 words. */\nextern void pqf_vedak1024_sbox(u64 state[VEDAK_STATE_WORDS]);\n\nstatic void apply_S(u64 state[VEDAK_STATE_WORDS])\n{\n    pqf_vedak1024_sbox(state);\n}\n\n"
    c.write_text(original[:start] + replacement + original[end:])
    cfgpath = overlay() / "implementation.json"
    cfg = json.loads(cfgpath.read_text())
    cfg["parameters"].append("Vedak-1024")
    cfg["overrides"]["Vedak-1024"] = {
        "replace": {"src/Vedak-1024/CryptHash_AlgorithmInstance.c": "glue/Vedak-1024/CryptHash_AlgorithmInstance.c"},
        "add": ["asm/sbox1024.S"], "include_dirs": [], "defines": []}
    save(cfgpath, cfg)
    save(L / "reference-selection.json", {"schema": 1, "candidates": [
        {"id": "hash-27", "parameters": ["Vedak-1024"], "backends": ["reference"]}]})
elif action == "build":
    for side, args in (
        ("installed", ["tools/build_ngcc.py", "--source", "vendor/ngcc", "--output", L/"installed/build",
         "--selection", L/"reference-selection.json", "--work-dir", L/"installed/work",
         "--module-output", L/"installed/build/modules", "--workers", "1", "--jobs", "1", "--rebuild"]),
        ("candidate", ["tools/arm_optimization.py", "build", "--id", "hash-27", "--parameter", "Vedak-1024",
         "--work", L/"candidate/work", "--output", L/"candidate/build", "--jobs", "1"])):
        root = L / side / "project"
        run([PY, "-B", L/"driver.py", "tool", root/args[0], *args[1:]], "build-"+side, root)
elif action == "tool":
    script = Path(sys.argv[2])
    def audited_run(argv, *args, **kw):
        global counter
        assert not args and not kw.get("shell")
        name = "tool-"+script.stem+"-"+str(counter)
        counter += 1
        cwd = kw.pop("cwd", Path.cwd())
        destination, errors = kw.pop("stdout", None), kw.pop("stderr", None)
        check, text = kw.pop("check", False), kw.pop("text", False)
        save(L/(name+".command.json"), {"argv": list(map(str, argv)), "cwd": str(cwd), "jobs": 1, "threads": 1})
        started = time.monotonic()
        with (L/(name+".stdout")).open("xb") as out, (L/(name+".stderr")).open("xb") as err:
            p = budget.run(argv, cwd=cwd, stdout=out, stderr=err, **kw)
        save(L/(name+".exit.json"), {"exit": p.returncode, "elapsed_s": time.monotonic()-started})
        output, error = (L/(name+".stdout")).read_bytes(), (L/(name+".stderr")).read_bytes()
        if destination not in (None, subprocess.PIPE):
            destination.write((output+(error if errors == subprocess.STDOUT else b"")).decode())
            destination.flush()
        elif destination is None:
            sys.stdout.buffer.write(output)
        if errors is None:
            sys.stderr.buffer.write(error)
        result = subprocess.CompletedProcess(argv, p.returncode, output.decode() if text else output, error.decode() if text else error)
        if check:
            result.check_returncode()
        return result
    def audited_output(argv, **kw):
        return audited_run(argv, stdout=subprocess.PIPE, check=True, **kw).stdout
    subprocess.run, subprocess.check_output = audited_run, audited_output
    sys.path.insert(0, str(script.parent))
    sys.argv = [str(script), *sys.argv[3:]]
    runpy.run_path(str(script), run_name="__main__")
elif action == "compile":
    api = L/"installed/project/vendor/ngcc/api"
    run(["clang", "-O2", "-std=gnu11", "-I"+str(api), api/"ngcc_kat.c", api/"drng.c", "-o", L/"kat"], "compile-kat")
    for suffix, flags in (("", []), ("-san", ["-fsanitize=address,undefined", "-fno-sanitize-recover=all"])):
        run(["clang", "-O2", "-std=gnu11", "-fwrapv", "-fno-strict-aliasing", "-I"+str(ref("candidate")),
             *flags, L/"oracle.c", overlay()/"asm/sbox1024.S", "-o", L/("oracle"+suffix)], "compile-oracle"+suffix)
    for name, argv in (("compiler-identity", ["clang", "--version"]), ("host-identity", ["sysctl", "-a"]),
                       ("runner-dependencies", ["otool", "-L", L/"timing-runner"])):
        run(argv, name)
elif action == "validate":
    for name in ("oracle", "oracle-san"):
        run([L/name], name)
    run([PY, "-B", L/"parent-tools/parent_hash_api.py", "hash-27", lib("installed"), lib("candidate"),
         L/"direct-api.json"], "direct-api", computing=True)
    run([PY, "-B", L/"edges.py"], "edges", computing=True)
    records = []
    for side in ("installed", "candidate"):
        folder = L/("kat-"+side)
        folder.mkdir()
        run([L/"kat", "--out-dir", folder, "--count", "100", "--timeout", "0", lib(side)],
            "kat-"+side, accepted=(0, 2))
    for path in (L/"kat-installed").glob("*.txt"):
        assert path.read_bytes() == (L/"kat-candidate"/path.name).read_bytes()
        records.append({"file": path.name, "sha256": sha(path), "records": path.read_text().count("Msg_Len =")})
    assert sum(r["records"] for r in records) == 4100
    save(L/"kat-parity.json", {"exact_equal": True, "files": records})
elif action == "audit":
    for side in ("installed", "candidate"):
        for name, args in (("exports", ["nm", "-gU"]), ("imports", ["nm", "-u"]),
                           ("libraries", ["otool", "-L"]), ("load-commands", ["otool", "-l"])):
            run([*args, lib(side)], name+"-"+side)
        for i, line in enumerate(line for line in (L/side/"build/hash-27.build.log").read_text().splitlines()
                                 if line.startswith("clang ") and " -c " in line):
            args = shlex.split(line)
            index = args.index("-o")
            del args[index:index+2]
            args[args.index("-c")] = "-M"
            run(args, f"deps-{side}-{i}", cwd=L/side/"work/hash-27")
        shutil.copy2(L/side/"work/hash-27/Makefile", L/side/"selected-Makefile")
    shutil.copy2(L/"candidate/work/hash-27/assembly.mk", L/"candidate/expanded-mapping.mk")
    run(["otool", "-tvV", lib("candidate")], "disassembly-candidate")
    for name in ("kat", "oracle", "oracle-san"):
        args = json.loads((L/("compile-"+name+".command.json")).read_text())["argv"]
        index = args.index("-o")
        del args[index:index+2]
        args.insert(1, "-M")
        run(args, "deps-"+name)
    run([PY, "--version"], "python-identity", computing=True)
    run(["git", "-C", R, "rev-parse", HEAD+"^{tree}"], "frozen-tree")
elif action == "formal":
    for batch in range(3):
        for side in (("installed", "candidate") if batch % 2 == 0 else ("candidate", "installed")):
            tag = f"formal-{side}-{batch}"
            run([L/"timing-runner", "speed-cpu", lib(side), "30", L/(tag+".json"), "56", "256"], tag)
    run([PY, "-B", L/"review.py"], "timing-review", computing=True)
elif action == "install":
    root, build, prefix = L/"installed/project", L/"installed/cmake", L/"installed/prefix"
    run([CM, "-S", root, "-B", build, "-DCMAKE_BUILD_TYPE=Release",
         "-DCMAKE_INSTALL_PREFIX="+str(prefix), "-DPQFORGE_SELECTION="+str(L/"reference-selection.json"),
         "-DPQFORGE_PROVIDER=OFF", "-DPQFORGE_FROST=OFF", "-DPQFORGE_SIMD=OFF",
         "-DBUILD_TESTING=OFF", "-DPython3_EXECUTABLE="+PY], "cmake-configure-r1")
    # Build core install targets only. The ordinary O2 reference builder already
    # produced the selected module; staging it avoids a second native rebuild.
    run([CM, "--build", build, "--target", "pqforge", "pqforge_cli", "pqforge_ngcc", "--parallel", "1"],
        "cmake-core-build")
    shutil.copytree(L/"installed/build/modules", build/"modules")
    run([CM, "--install", build], "cmake-install")
    installed = prefix/"lib/pqforge/modules/hash-27/lib/libVedak-1024.so"
    assert sha(installed) == sha(lib("installed"))
    save(L/"install-binding.json", {"status": "PASS", "method": "Ordinary O2 builder module staged for real unmodified project CMake installation; core targets actually built.",
         "measured_reference": {"path": str(lib("installed").relative_to(L)), "sha256": sha(lib("installed"))},
         "cmake_staged": {"path": str((build/"modules/hash-27/lib/libVedak-1024.so").relative_to(L)), "sha256": sha(installed)},
         "cmake_installed": {"path": str(installed.relative_to(L)), "sha256": sha(installed)},
         "install_manifest": {"path": str((build/"install_manifest.txt").relative_to(L)), "sha256": sha(build/"install_manifest.txt")},
         "no_reference_rebuild_or_retime": True})
    for name, args in (("cmake-identity", [CM, "--version"]), ("sdk-identity", ["xcrun", "--show-sdk-path"]),
                       ("os-identity", ["sw_vers"]), ("runner-runtime-library", ["otool", "-L", "/opt/homebrew/opt/openssl@3/lib/libcrypto.3.dylib"])):
        run(args, name)
elif action == "patch":
    run([PY, "-B", L/"seal.py", "patch"], "prepare-patch", computing=True)
    run(["git", "-C", L/"installed/project", "apply", "--check", L/"promotion.patch"], "patch-check")
elif action == "full-binding":
    run([PY, "-B", L/"full_binding.py"], "full-binding", computing=True)
elif action == "recover-binding":
    run([PY, "-B", L/"recover_binding.py"], "recover-binding", computing=True)
elif action == "seal":
    run([PY, "-B", L/"seal.py", "seal", "seal"], "seal", computing=True)
elif action == "seal-final":
    run([PY, "-B", L/"seal.py", "seal", "seal-final"], "seal-final", computing=True)
elif action == "verify":
    run([PY, "-B", L/"verify.py"], "verify", computing=True)
elif action == "verify-final":
    run([PY, "-B", L/"verify.py"], "verify-final", computing=True)
else:
    raise ValueError(action)
