"""Isolated WChain coordinator, using the shared admission and receipt helpers."""
import importlib.util
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys

L = Path(__file__).resolve().parent
S = Path("/Users/bytedance/Library/Caches/pqforge-supervision")
PRIOR = L.parent / "thunder512-breadth-r04"
spec = importlib.util.spec_from_file_location("receipts", PRIOR / "lane.py")
helpers = importlib.util.module_from_spec(spec)
spec.loader.exec_module(helpers)
helpers.LANE = L
run, save, sha = helpers.run, helpers.write, helpers.sha
PY, CMAKE, budget = helpers.PY, helpers.CMAKE, helpers.budget
HEAD = "fb1d694e4e8101b6a2ab44c3dc97a789a1b67f73"
REL = "vendor/ngcc/hash-34/WChain/Implementations and Test_Vectors/Implementations/Reference_Implementation/WChain-V1-512"
MIX = [
    [(0,5),(4,22),(8,3),(3,28),(1,27)],
    [(4,39),(8,59),(3,45),(7,3),(5,9)],
    [(8,54),(3,6),(7,20),(2,8),(0,48)],
    [(3,0),(7,57),(2,55),(6,46),(4,28)],
    [(7,61),(2,38),(6,0),(1,44),(8,52)],
    [(2,29),(6,10),(1,37),(5,19),(3,7)],
    [(6,56),(1,5),(5,50),(0,27),(7,13)],
    [(1,40),(5,10),(0,11),(4,54),(2,14)],
    [(5,3),(0,38),(4,36),(8,17),(6,13)]]


def ref(side):
    return L / side / "project" / REL


def base():
    return L / "candidate/project/vendor/ngcc-opt-aarch64/hash-34"


def lib(side):
    prefix = "installed/prefix/lib/pqforge/modules" if side == "installed" else "candidate/build/modules"
    return L / prefix / "hash-34/lib/libWChain-V1-512.so"


def prepare():
    baseline = json.loads((S / "breadth-r05/baseline.json").read_text())
    assert baseline["head"] == HEAD
    for filename in ("baseline.json", "contract.md"):
        shutil.copy2(S / "breadth-r05" / filename, L / filename)
    run("archive", ["git", "archive", "--format=tar", "-o", L / "head.tar", HEAD], helpers.REPO)
    for side in ("installed", "candidate"):
        root = L / side / "project"
        root.mkdir(parents=True)
        run("extract-" + side, ["tar", "-xf", L / "head.tar", "-C", root])
    assert not base().exists()
    (base() / "glue").mkdir(parents=True)
    (base() / "asm").mkdir()
    source = (ref("candidate") / "wchain_c.c").read_text()
    start = source.index("static inline void round_v1_inject_u64(")
    end = source.index("\n}", start) + 2
    replacement = """extern void wchain_v1_round_aarch64(uint64_t x[9], const uint64_t inject[9], const uint64_t rc[9]);
static inline void round_v1_inject_u64(uint64_t x[9], const uint64_t inject[9], int round_index) {
    wchain_v1_round_aarch64(x, inject, PI16_ROT[round_index]);
}"""
    (base() / "glue/wchain_c.c").write_text(source[:start] + replacement + source[end:])
    # Mechanical emission from fixed operand tables; x18 is never used.
    lines = ["#if defined(__APPLE__)", "#define FN _wchain_v1_round_aarch64",
             "#else", "#define FN wchain_v1_round_aarch64", "#endif",
             ".text", ".p2align 2", ".globl FN", "FN:",
             "    stp x19, x20, [sp, #-32]!", "    str x21, [sp, #16]"]
    for i in range(9):
        lines += [f"    ldr x{i+3}, [x0, #{8*i}]",
                  f"    ldr x12, [x1, #{8*i}]", f"    ldr x13, [x2, #{8*i}]",
                  f"    eor x{i+3}, x{i+3}, x12", f"    eor x{i+3}, x{i+3}, x13"]
    regs = [12,13,14,15,16,17,19,20,21]
    for i, reg in enumerate(regs):
        lines += [f"    orn x{reg}, x{3+(i+1)%9}, x{3+(i+2)%9}",
                  f"    eor x{reg}, x{reg}, x{i+3}"]
    for i, row in enumerate(MIX):
        r, n = row[0]
        lines += [f"    ror x3, x{regs[r]}, #{(64-n)%64}"]
        for r, n in row[1:]:
            lines += [f"    eor x3, x3, x{regs[r]}, ror #{(64-n)%64}"]
        lines += [f"    str x3, [x0, #{8*i}]"]
    lines += ["    ldr x21, [sp, #16]", "    ldp x19, x20, [sp], #32", "    ret"]
    (base() / "asm/round.S").write_text("\n".join(lines) + "\n")
    shutil.copy2(base() / "asm/round.S", L / "round.S")
    save(base() / "implementation.json", {
        "schema": 1, "id": "hash-34", "parameters": ["WChain-V1-512"],
        "assembly": ["asm/round.S"], "required_features": [],
        "overrides": {"WChain-V1-512": {"replace": {"wchain_c.c": "glue/wchain_c.c"}}},
        "description": "Scalar AArch64 injected V1 round with fixed S-box and rotated XOR mixing; C schedule and API preserved."})
    save(L / "reference-selection.json", {"schema": 1, "candidates": [
        {"id": "hash-34", "parameters": ["WChain-V1-512"], "backends": ["reference"]}]})
    shutil.copytree(PRIOR / "timing-source", L / "timing-source")
    shutil.copy2(PRIOR / "timing-runner", L / "timing-runner")
    save(L / "preparation.json", {"head": HEAD, "archive_sha256": sha(L / "head.tar"),
         "approaches": 1, "replacement": "round_v1_inject_u64 only",
         "runner_sha256": sha(L / "timing-runner"), "runner_reused_from": str(PRIOR)})


def build():
    root = L / "installed/project"
    run("build-installed", [PY, "-B", L / "lane.py", "tool", root / "tools/build_ngcc.py",
        "--source", root / "vendor/ngcc", "--output", L / "installed/build",
        "--selection", L / "reference-selection.json", "--work-dir", L / "installed/work",
        "--module-output", L / "installed/modules", "--workers", "1", "--jobs", "1", "--rebuild"], root)
    root = L / "candidate/project"
    run("build-candidate", [PY, "-B", L / "lane.py", "tool", root / "tools/arm_optimization.py", "build",
        "--id", "hash-34", "--parameter", "WChain-V1-512", "--work", L / "candidate/work",
        "--output", L / "candidate/build", "--jobs", "1"], root)


def install():
    root, build = L / "installed/project", L / "installed/cmake"
    run("reference-configure", [CMAKE, "-S", root, "-B", build, "-DCMAKE_BUILD_TYPE=Release",
        "-DBUILD_TESTING=OFF", "-DPQFORGE_PROVIDER=OFF", "-DPQFORGE_FROST=OFF",
        "-DPQFORGE_SELECTION=" + str(L / "reference-selection.json"),
        "-DPython3_EXECUTABLE=" + PY, "-DCMAKE_INSTALL_PREFIX=" + str(L / "installed/prefix")])
    shutil.copytree(L / "installed/modules", build / "modules", dirs_exist_ok=True)
    run("reference-core-build", [CMAKE, "--build", build, "--target", "pqforge", "pqforge_cli", "pqforge_ngcc", "--parallel", "1"])
    run("reference-install", [CMAKE, "--install", build])
    assert sha(lib("installed")) == sha(L / "installed/modules/hash-34/lib/libWChain-V1-512.so")
    save(L / "reference-install.json", {"module_sha256": sha(lib("installed")),
         "installed_path": str(lib("installed")), "ordinary_module_byte_identical": True})


def validate():
    api = L / "installed/project/vendor/ngcc/api"
    run("kat-compile", ["clang", "-O2", "-std=gnu11", "-fwrapv", "-fno-strict-aliasing",
        "-I" + str(api), api / "ngcc_kat.c", api / "drng.c", "-o", L / "ngcc_kat"])
    for side in ("installed", "candidate"):
        run("kat-" + side, [L / "ngcc_kat", "--count", "100", "--out-dir", L / ("kat-" + side), lib(side)], allowed=(0,2))
    files = sorted((L / "kat-installed").glob("*.txt"))
    assert files
    for index, path in enumerate(files):
        run("kat-compare-" + str(index), ["cmp", path, L / "kat-candidate" / path.name])
    run("parent-api", [PY, "-B", S / "breadth-r05/parent_hash_api.py", "hash-34",
        lib("installed"), lib("candidate"), L / "parent-api.json"], native=True)
    run("api-oracle", [PY, "-B", L / "probes.py"], native=True)
    for side in ("installed", "candidate"):
        source = ref(side) / "wchain_c.c" if side == "installed" else base() / "glue/wchain_c.c"
        extra = [] if side == "installed" else [base() / "asm/round.S"]
        run("sanitizer-drng-compile-" + side, ["clang", "-O2", "-std=gnu11", "-fwrapv",
            "-fno-strict-aliasing", "-fsanitize=address", "-I" + str(ref(side)),
            "-c", ref(side) / "drng.c", "-o", L / ("drng-asan-" + side + ".o")])
        run("sanitizer-compile-" + side, ["clang", "-O2", "-std=gnu11", "-fwrapv",
            "-fno-strict-aliasing", "-DWCHAIN_NO_MAIN", "-DWCHAIN_DISABLE_SIMD",
            "-fsanitize=address,undefined", "-fno-sanitize-recover=all",
            "-I" + str(ref(side)), L / "sanitizer.c", ref(side) / "CryptHash_AlgorithmInstance.c",
            L / ("drng-asan-" + side + ".o"), source, *extra, "-o", L / ("sanitizer-" + side)])
        run("sanitizer-run-" + side, [L / ("sanitizer-" + side)])
    run("sanitizer-parity", ["cmp", L / "sanitizer-run-installed.stdout", L / "sanitizer-run-candidate.stdout"])


def formal():
    for batch in range(3):
        for side in (("installed","candidate") if batch % 2 == 0 else ("candidate","installed")):
            name = f"formal-{side}-{batch}"
            run(name, [L / "timing-runner", "speed-cpu", lib(side), "30", L / (name + ".json"), "56", "256"])
    run("timing-review", [PY, "-B", L / "review.py"], native=True)


def dependencies():
    import shlex
    for side in ("installed", "candidate"):
        cwd = L / side / "work/hash-34"
        index = []
        for line in (L / side / "build/hash-34.build.log").read_text().splitlines():
            if not line.startswith("clang ") or " -c -o " not in line:
                continue
            cmd = shlex.split(line)
            at = cmd.index("-c")
            name = f"dependency-{side}-{len(index)}"
            run(name, cmd[:at] + ["-M", "-MT", "proof"] + cmd[at+3:], cwd)
            index.append({"receipt": name, "source": cmd[-1], "cwd": str(cwd)})
        assert len(index) >= 4
        save(L / ("dependency-index-" + side + ".json"), index)
        for kind, cmd in (("exports",["nm","-g","-U"]),("imports",["nm","-u"]),
                          ("libraries",["otool","-L"]),("load-commands",["otool","-l"])):
            run(kind + "-" + side, [*cmd, lib(side)])
    run("candidate-disassembly", ["otool","-tvV",lib("candidate")])
    run("compiler-identity", ["clang","--version"])
    run("runner-libraries", ["otool","-L",L / "timing-runner"])
    harness_index = []
    for name in ("kat-compile", "sanitizer-compile-installed", "sanitizer-compile-candidate",
                 "sanitizer-drng-compile-installed", "sanitizer-drng-compile-candidate"):
        receipt = json.loads((L / (name + ".command.json")).read_text())
        cmd = receipt["argv"]
        flags = []
        sources = []
        pos = 1
        while pos < len(cmd):
            token = cmd[pos]
            if token == "-o":
                pos += 2
                continue
            if token == "-c" or token.endswith(".o"):
                pos += 1
                continue
            if token.endswith((".c",".S")):
                sources.append(token)
            else:
                flags.append(token)
            pos += 1
        for source in sources:
            depname = f"harness-dependency-{len(harness_index)}"
            run(depname, ["clang",*flags,"-M","-MT","proof",source])
            harness_index.append({"receipt":depname,"source":source,"cwd":str(L)})
    save(L / "dependency-index-harness.json",harness_index)
    for side in ("installed","candidate"):
        run("sanitizer-libraries-" + side, ["otool","-L",L / ("sanitizer-" + side)])


if __name__ == "__main__":
    subprocess.check_output = helpers.checked
    budget.install()
    action = sys.argv[1]
    if action == "tool":
        filename = sys.argv[2]
        sys.path.insert(0, str(Path(filename).parent))
        sys.argv = sys.argv[2:]
        runpy.run_path(filename, run_name="__main__")
    elif action in ("prepare","build","install","validate","formal","dependencies"):
        globals()[action]()
    elif action == "seal":
        run("seal", [PY, "-B", L / "seal.py"], native=True)
    elif action == "patch-check":
        run("patch-check", ["git","apply","--check",L / "promotion.patch"], L / "installed/project")
    elif action == "verify":
        run("verify", [PY,"-B",L / "verify.py"], native=True)
    elif action == "parent-oracle":
        for side in ("installed","candidate"):
            run("parent-complete-oracle-" + side, [PY,"-B",S / "breadth-r05/parent_wchain_oracle.py",
                lib(side),L / ("parent-complete-oracle-" + side + ".json")], native=True)
