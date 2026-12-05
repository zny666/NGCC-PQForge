"""Frozen ZC-DM-1280-512 coordinator and evidence recorder."""
import hashlib
import json
import os
from pathlib import Path
import runpy
import shlex
import shutil
import subprocess
import sys

L = Path(__file__).resolve().parent
R = Path("/Users/bytedance/dev/PQForge")
S = Path("/Users/bytedance/Library/Caches/pqforge-supervision")
PY = "/opt/homebrew/bin/python3.12"
HEAD = "fb1d694e4e8101b6a2ab44c3dc97a789a1b67f73"
ID = "hash-30"
PARAM = "ZC-DM-1280-512"
CMAKE = "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin/cmake"
sys.path.insert(0, str(S / "four-worker-budget"))
import budget
os.environ["PQF_THREE_SLOT_BUDGET"] = str(budget.BUDGET)
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
counter = 0


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(name, argv, cwd=L, native=False, allowed=(0,)):
    argv = list(map(str, argv))
    admission = [PY, str(S / "run_four_native.py"), *argv] if native else argv
    if (L / (name + ".exit.json")).exists():
        history = L / "attempt-history" / name
        number = 1
        while (history / str(number)).exists():
            number += 1
        history = history / str(number)
        history.mkdir(parents=True)
        for suffix in (".command.json", ".exit.json", ".stdout", ".stderr"):
            shutil.copy2(L / (name + suffix), history / (name + suffix))
    save(L / (name + ".command.json"), {"argv": argv, "admission_argv": admission, "cwd": str(cwd)})
    with (L / (name + ".stdout")).open("wb") as out, (L / (name + ".stderr")).open("wb") as err:
        rc = budget.run(admission, cwd=cwd, stdout=out, stderr=err).returncode
    save(L / (name + ".exit.json"), {"exit": rc})
    print(name, rc, flush=True)
    if rc not in allowed:
        raise RuntimeError(f"{name}: {rc}")


def checked(argv, **kw):
    global counter
    name = f"probe-{os.getpid()}-{counter}"
    counter += 1
    run(name, argv, kw.get("cwd", L))
    data = (L / (name + ".stdout")).read_bytes()
    return data.decode() if kw.get("text") else data


def lib(side):
    prefix = "installed/prefix/lib/pqforge/modules" if side == "installed" else "candidate/build/modules"
    return L / prefix / ID / "lib" / f"lib{PARAM}.so"


def ref(side):
    return L / side / "project/vendor/ngcc/hash-30/ZC-DM/Implementations"


def base():
    return L / "candidate/project/vendor/ngcc-opt-aarch64/hash-30"


def setup():
    baseline = json.loads((S / "breadth-r05/baseline.json").read_text())
    assert baseline["head"] == HEAD
    run("archive", ["git", "archive", "--format=tar", "-o", L / "head.tar", HEAD], R)
    for side in ("installed", "candidate"):
        root = L / side / "project"
        root.mkdir(parents=True)
        run("extract-" + side, ["tar", "-xf", L / "head.tar", "-C", root])
    assert not base().exists()
    plain = ref("candidate") / "lib/low/ZuD-1280/plain"
    dest = base() / "glue/ZuD-1280/plain"
    dest.mkdir(parents=True)
    source = (plain / "ZuD1280-plain.c").read_bytes()
    start = source.index(b"void ZuD1280_plain_Permute_12rounds(")
    assert source[start:].rstrip().endswith(b"}")
    (dest / "ZuD1280-plain.c").write_bytes(source[:start])
    shutil.copy2(plain / "ZuD1280-plain.h", dest / "ZuD1280-plain.h")
    shutil.copy2(plain.parent / "ZuD1280.h", dest.parent / "ZuD1280.h")
    (base() / "asm").mkdir()
    generate(base() / "asm/permute.S")
    save(base() / "implementation.json", {
        "schema": 1, "id": ID, "parameters": [PARAM], "required_features": [],
        "assembly": ["asm/permute.S"],
        "overrides": {PARAM: {"replace": {"ZuD1280-plain.c": "glue/ZuD-1280/plain/ZuD1280-plain.c"}}},
        "description": "ZC-DM-1280-512 scalar AArch64 twelve-round ZuD leaf; reference API and byte utilities preserved."})
    save(L / "installed/selection.json", {"schema": 1, "candidates": [
        {"id": ID, "parameters": [PARAM], "backends": ["reference"]}]})
    prior = L.parent / "thunder512-breadth-r04"
    shutil.copytree(prior / "timing-source", L / "timing-source")
    shutil.copy2(prior / "timing-runner", L / "timing-runner")
    for name in ("baseline.json", "contract.md"):
        shutil.copy2(S / "breadth-r05" / name, L / name)
    save(L / "preparation.json", {"schema": 1, "head": HEAD, "archive_sha256": sha(L / "head.tar"),
        "runner_sha256": sha(L / "timing-runner"), "runner_origin": str(prior),
        "runner_sources": {str(p.relative_to(L)): sha(p) for p in (L / "timing-source").rglob("*") if p.is_file()},
        "approaches": 1})


def generate(path):
    regs = [f"x{i}" for i in range(1, 18)] + ["x19", "x20", "x21"]
    lines = ["/* Fixed 5x4 lanes; iota, chi, rho, theta, rho. No calls or x18 use. */",
        "#ifdef __APPLE__", "#define FN _ZuD1280_plain_Permute_12rounds",
        "#else", "#define FN ZuD1280_plain_Permute_12rounds", "#endif",
        ".text", ".p2align 2", ".globl FN", "FN:", "sub sp, sp, #80"]
    for i in range(5):
        lines.append(f"stp x{19+2*i}, x{20+2*i}, [sp, #{16*i}]")
    for i in range(10):
        lines.append(f"ldp {regs[2*i]}, {regs[2*i+1]}, [x0, #{16*i}]")
    lines += ["adr x27, Lconstants", "mov w28, #12", "Lround:", "ldr x26, [x27], #8", "eor x1, x1, x26"]
    for col in range(4):
        b = [regs[4*row+col] for row in range(5)]
        for row in range(5):
            lines.append(f"bic x{22+row}, {b[(row+2)%5]}, {b[(row+1)%5]}")
        for row in range(5):
            lines.append(f"eor {b[row]}, {b[row]}, x{22+row}")
    def rho():
        for row, shift, rotation in ((1, -1, 5), (2, 1, 24), (3, 0, 1), (4, 2, 3)):
            b = regs[4*row:4*row+4]
            for col in range(4):
                lines.append(f"ror x{22+col}, {b[(col+shift)%4]}, #{64-rotation}")
            for col in range(4):
                lines.append(f"mov {b[col]}, x{22+col}")
    rho()
    for col in range(4):
        b = [regs[4*row+col] for row in range(5)]
        lines.append(f"eor x{22+col}, {b[0]}, {b[1]}")
        for item in b[2:]:
            lines.append(f"eor x{22+col}, x{22+col}, {item}")
    for col in range(4):
        prev = f"x{22+(col-1)%4}"
        lines += [f"ror x26, {prev}, #59", f"eor x26, x26, {prev}, ror #50"]
        for row in range(5):
            b = regs[4*row+col]
            lines.append(f"eor {b}, {b}, x26")
    rho()
    lines += ["subs w28, w28, #1", "b.ne Lround"]
    for i in range(10):
        lines.append(f"stp {regs[2*i]}, {regs[2*i+1]}, [x0, #{16*i}]")
    for i in range(5):
        lines.append(f"ldp x{19+2*i}, x{20+2*i}, [sp, #{16*i}]")
    lines += ["add sp, sp, #80", "ret", ".p2align 3", "Lconstants:",
        ".quad 0x58, 0x38, 0x3c0, 0xd0, 0x120, 0x14",
        ".quad 0x60, 0x2c, 0x380, 0xf0, 0x1a0, 0x12"]
    path.write_text("\n".join(lines) + "\n")


def build():
    root = L / "installed/project"
    run("build-installed", [PY, "-B", L / "lane.py", "tool", root / "tools/build_ngcc.py",
        "--source", root / "vendor/ngcc", "--output", L / "installed/build",
        "--selection", L / "installed/selection.json", "--work-dir", L / "installed/work",
        "--module-output", L / "installed/modules", "--workers", "1", "--jobs", "1", "--rebuild"], root)
    root = L / "candidate/project"
    run("build-candidate", [PY, "-B", L / "lane.py", "tool", root / "tools/arm_optimization.py", "build",
        "--id", ID, "--parameter", PARAM, "--work", L / "candidate/work",
        "--output", L / "candidate/build", "--jobs", "1"], root)


def install():
    root, build = L / "installed/project", L / "installed/cmake"
    run("reference-configure", [CMAKE, "-S", root, "-B", build, "-DCMAKE_BUILD_TYPE=Release",
        "-DBUILD_TESTING=OFF", "-DPQFORGE_PROVIDER=OFF", "-DPQFORGE_FROST=OFF",
        "-DPQFORGE_SELECTION=" + str(L / "installed/selection.json"), "-DPython3_EXECUTABLE=" + PY,
        "-DCMAKE_INSTALL_PREFIX=" + str(L / "installed/prefix")])
    shutil.copytree(L / "installed/modules", build / "modules", dirs_exist_ok=True)
    run("reference-core-build", [CMAKE, "--build", build, "--target", "pqforge", "pqforge_cli", "pqforge_ngcc", "--parallel", "1"])
    run("reference-install", [CMAKE, "--install", build])
    assert sha(lib("installed")) == sha(L / f"installed/modules/{ID}/lib/lib{PARAM}.so")
    save(L / "reference-install.json", {"schema": 1, "module_sha256": sha(lib("installed")),
        "path": str(lib("installed")), "ordinary_module_installed_byte_identically": True})


def validate():
    api = L / "installed/project/vendor/ngcc/api"
    run("kat-compile", ["clang", "-O2", "-std=gnu11", "-fwrapv", "-fno-strict-aliasing",
        "-I" + str(api), api / "ngcc_kat.c", api / "drng.c", "-o", L / "ngcc_kat"])
    for side in ("installed", "candidate"):
        run("kat-" + side, [L / "ngcc_kat", "--count", "100", "--timeout", "0",
            "--out-dir", L / ("kat-" + side), lib(side)], allowed=(0, 2))
    run("oracle-api", [PY, "-B", L / "oracle.py"], native=True)
    run("parent-api", [PY, "-B", S / "breadth-r05/parent_hash_api.py", ID,
        lib("installed"), lib("candidate"), L / "parent-api.json"], native=True)
    for side in ("installed", "candidate"):
        impl = ref(side)
        plain = impl / "lib/low/ZuD-1280/plain/ZuD1280-plain.c"
        extra = []
        if side == "candidate":
            plain = base() / "glue/ZuD-1280/plain/ZuD1280-plain.c"
            extra = [base() / "asm/permute.S"]
        run("sanitizer-compile-" + side, ["clang", "-O2", "-std=gnu11", "-fwrapv",
            "-fno-strict-aliasing", "-fsanitize=address,undefined", "-fno-sanitize-recover=all",
            "-I" + str(impl / "lib/common"), L / "sanitizer.c",
            impl / f"Implementations/Reference_Implementation/{PARAM}/CryptHash_AlgorithmInstance.c",
            plain, *extra, "-o", L / ("sanitizer-" + side)])
        run("sanitizer-run-" + side, [L / ("sanitizer-" + side)])


def formal():
    for batch in range(3):
        for side in (("installed", "candidate") if batch % 2 == 0 else ("candidate", "installed")):
            name = f"formal-{side}-{batch}"
            run(name, [L / "timing-runner", "speed-cpu", lib(side), "30", L / (name + ".json"), "56", "256"])
    run("timing-review", [PY, "-B", L / "review.py"], native=True)


def dependencies():
    for side in ("installed", "candidate"):
        cwd = L / side / "work/hash-30"
        index = []
        for line in (L / side / "build/hash-30.build.log").read_text().splitlines():
            if not line.startswith("clang ") or " -c -o " not in line:
                continue
            cmd = shlex.split(line)
            at = cmd.index("-c")
            source = cmd[-1]
            cmd = cmd[:at] + ["-M", "-MT", "proof"] + cmd[at+3:]
            name = f"dependency-{side}-{len(index)}"
            run(name, cmd, cwd)
            index.append({"receipt": name, "source": source, "cwd": str(cwd)})
        save(L / ("dependency-index-" + side + ".json"), index)
        for kind, cmd in (("exports", ["nm", "-g", "-U"]), ("imports", ["nm", "-u"]),
                          ("libraries", ["otool", "-L"]), ("load-commands", ["otool", "-l"])):
            run(kind + "-" + side, [*cmd, lib(side)])
    run("runner-libraries", ["otool", "-L", L / "timing-runner"])
    run("candidate-disassembly", ["otool", "-tvV", lib("candidate")])
    run("compiler-identity", ["clang", "--version"])
    run("host-identity", ["sw_vers"])


def finalprep():
    for path in sorted((L / "kat-installed").glob("*.txt")):
        run("kat-compare-" + path.stem, ["cmp", path, L / "kat-candidate" / path.name])
    lines = [".text", ".p2align 2", ".globl _abi_probe", "_abi_probe:", "sub sp, sp, #176"]
    for i in range(6):
        lines.append(f"stp x{19+2*i}, x{20+2*i}, [sp, #{16*i}]")
    for i in range(4):
        lines.append(f"stp d{8+2*i}, d{9+2*i}, [sp, #{96+16*i}]")
    lines += ["mov x16, x1", "mov x9, sp", "str x9, [sp, #160]"]
    for reg in range(19, 30):
        lines.append(f"mov x{reg}, #{reg}")
    for reg in range(8, 16):
        lines += [f"mov x9, #{reg+100}", f"fmov d{reg}, x9"]
    lines += ["blr x16", "mov w0, #1", "ldr x9, [sp, #160]", "mov x10, sp", "cmp x9, x10", "b.ne Lrestore"]
    for reg in range(19, 30):
        lines += [f"cmp x{reg}, #{reg}", "b.ne Lrestore"]
    for reg in range(8, 16):
        lines += [f"fmov x9, d{reg}", f"cmp x9, #{reg+100}", "b.ne Lrestore"]
    lines += ["mov w0, #0", "Lrestore:"]
    for i in range(4):
        lines.append(f"ldp d{8+2*i}, d{9+2*i}, [sp, #{96+16*i}]")
    for i in range(6):
        lines.append(f"ldp x{19+2*i}, x{20+2*i}, [sp, #{16*i}]")
    lines += ["add sp, sp, #176", "ret"]
    (L / "abi-probe.S").write_text("\n".join(lines) + "\n")
    run("abi-compile", ["clang", "-O2", L / "abi.c", L / "abi-probe.S", "-o", L / "abi"])
    for side in ("installed", "candidate"):
        run("abi-" + side, [L / "abi", lib(side)])
    # Retain test translation-unit dependencies with their actual compile flags.
    index = []
    for name in ("kat-compile", "sanitizer-compile-installed", "sanitizer-compile-candidate", "abi-compile"):
        command = json.loads((L / (name + ".command.json")).read_text())["argv"]
        at = command.index("-o")
        del command[at:at+2]
        command[1:1] = ["-M", "-MT", "proof"]
        tag = "dependency-" + name
        run(tag, command)
        index.append({"receipt": tag, "cwd": str(L)})
    save(L / "dependency-index-tests.json", index)


if __name__ == "__main__":
    subprocess.check_output = checked
    budget.install()
    action = sys.argv[1]
    if action == "tool":
        filename = sys.argv[2]
        sys.path.insert(0, str(Path(filename).parent))
        sys.argv = sys.argv[2:]
        runpy.run_path(filename, run_name="__main__")
    elif action == "setup":
        setup()
    elif action in ("build", "install", "validate", "formal", "dependencies", "finalprep"):
        globals()[action]()
    elif action == "seal":
        run("seal", [PY, "-B", L / "seal.py"], native=True)
        run("patch-check", ["git", "apply", "--check", L / "promotion.patch"], L / "installed/project")
        run("verify", [PY, "-B", L / "verify.py"], native=True)
    else:
        raise ValueError(action)
