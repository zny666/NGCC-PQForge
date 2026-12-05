import hashlib
import json
import os
from pathlib import Path
import shutil
import shlex
import subprocess
import sys
import time

LANE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
HEAD = "4f156b94f28e084ef9743221d6cebae42c5f70f2"
PARAM = "sm4th_em_d2_128f_loose"
SUPERVISION = Path("/Users/bytedance/Library/Caches/pqforge-supervision")
sys.path.insert(0, str(SUPERVISION / "four-worker-budget"))
import budget
os.environ["PQF_THREE_SLOT_BUDGET"] = str(budget.BUDGET)
os.environ["PATH"] = "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin:/opt/homebrew/bin:" + os.environ["PATH"]
budget.install()


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def save(path, data):
    Path(path).write_text(json.dumps(data, indent=2) + "\n")


def run(name, argv, cwd=None, allowed=(0,), native=False):
    argv = list(map(str, argv))
    assert not (LANE / (name + ".stdout")).exists(), name
    save(LANE / (name + ".command.json"), {"argv": argv, "cwd": str(cwd or LANE)})
    start = time.monotonic()
    with (LANE / (name + ".stdout")).open("x") as out, (LANE / (name + ".stderr")).open("x") as err:
        execute = budget.native_run if native else budget.run
        result = execute(argv, cwd=cwd or LANE, stdout=out, stderr=err)
    save(LANE / (name + ".exit.json"), {"exit": result.returncode, "seconds": time.monotonic() - start})
    print(name, result.returncode, flush=True)
    if result.returncode not in allowed:
        raise RuntimeError(name)


def lib(side):
    if side == "installed":
        return LANE / f"installed/prefix/lib/pqforge/modules/sign-05/lib/lib{PARAM}.so"
    return LANE / f"candidate/build/modules/sign-05/lib/lib{PARAM}.so"


def ref(side):
    return LANE / side / "project/vendor/ngcc/sign-05/Implementations/Reference_Implementation" / PARAM


def main():
    action = sys.argv[1]
    if action == "prepare":
        run("head", ["git", "rev-parse", "HEAD"], REPO)
        assert (LANE / "head.stdout").read_text().strip() == HEAD
        run("initial-status", ["git", "status", "--porcelain"], REPO)
        assert not (LANE / "initial-status.stdout").read_text().strip()
        for name in ("contract.md", "baseline.json", "assignment.json", "baseline.csv"):
            shutil.copy2(SUPERVISION / "breadth-r07" / name, LANE / name)
        shutil.copy2(SUPERVISION / "breadth-r06/contract.md", LANE / "r06-contract.md")
        baseline = json.loads((LANE / "baseline.json").read_text())
        assert baseline["head"] == HEAD
        for relative, expected in baseline["source_hashes"].items():
            assert sha(REPO / relative) == expected, relative
        for relative, expected in baseline["reference_hashes"].items():
            assert sha(REPO / relative) == expected, relative
        run("archive", ["git", "archive", "--format=tar", "-o", LANE / "head.tar", HEAD], REPO)
        for side in ("installed", "candidate"):
            root = LANE / side / "project"
            root.mkdir(parents=True)
            run("extract-" + side, ["tar", "-xf", LANE / "head.tar", "-C", root])
        save(LANE / "selection.json", {"schema": 1, "candidates": [{"id": "sign-05", "parameters": [PARAM], "backends": ["reference"]}]})
        save(LANE / "checkpoint.json", {
            "stage": "frozen-source-inspection", "head": HEAD, "candidate": "sign-05", "parameter": PARAM,
            "scope": "one parameter; no main-tree changes; parent-only publication",
            "static_lead": "bf128_mul, bf128_mul_64 and bf64_mul in fields.c reached by VOLE universal_hashing and SM4 constraints",
            "hotspot_status": "not yet measured; inspect ordinary O2 installed reference first",
            "approaches_max": 2, "formal_sequences_per_approach": 1,
            "native_limit": 4, "jobs": 1, "maththreads": 1,
            "admission": str(SUPERVISION / "four-worker-budget/budget.py"),
            "retained_defines": ["DNDEBUG", "SM4_SBOX_TABLE"]
        })
    elif action == "reference":
        root = LANE / "installed/project"
        build = LANE / "installed/cmake"
        run("configure", ["cmake", "-S", root, "-B", build, "-DCMAKE_BUILD_TYPE=Release",
            "-DCMAKE_C_FLAGS_RELEASE=-O2 -DNDEBUG", "-DCMAKE_CXX_FLAGS_RELEASE=-O2 -DNDEBUG",
            "-DPython3_EXECUTABLE=/opt/homebrew/bin/python3.12",
            "-DPQFORGE_SELECTION=" + str(LANE / "selection.json"), "-DPQFORGE_PROVIDER=OFF",
            "-DPQFORGE_FROST=OFF", "-DBUILD_TESTING=OFF",
            "-DCMAKE_INSTALL_PREFIX=" + str(LANE / "installed/prefix")])
        run("reference-build", ["cmake", "--build", build, "--parallel", "1"])
        run("reference-install", ["cmake", "--install", build])
        built = build / f"modules/sign-05/lib/lib{PARAM}.so"
        assert sha(built) == sha(lib("installed"))
        shutil.copy2(build / "pqforge-ngcc", LANE / "timing-runner")
        save(LANE / "install-receipt.json", {"built": str(built), "installed": str(lib("installed")), "sha256": sha(built), "exact": True})
        save(LANE / "runner-freeze.json", {"runner": sha(LANE / "timing-runner"),
            "source": sha(root / "tools/ngcc_runner.c"), "schedule": "original-48-byte-sample-index-v1",
            "message_bytes": 56, "samples": 30, "paired_batches": 3})
    elif action in ("profile", "profile-arithmetic"):
        prefix = action
        argv = list(map(str, [LANE / "timing-runner", "speed-cpu", lib("installed"), "100" if action == "profile" else "10",
                              LANE / (prefix + "-times.json"), "56"]))
        save(LANE / (prefix + "-runner.command.json"), {"argv": argv, "cwd": str(LANE), "not_formal": True})
        env = dict(os.environ)
        env.update({key: "1" for key in budget.THREADS})
        with budget.slot() as lease:
            with (LANE / (prefix + "-runner.stdout")).open("x") as out, (LANE / (prefix + "-runner.stderr")).open("x") as err:
                process = subprocess.Popen(argv, cwd=LANE, env=env, pass_fds=(lease.fileno(),), stdout=out, stderr=err)
                if action == "profile-arithmetic":
                    time.sleep(2)
                run(prefix + "-sample", ["sample", str(process.pid), "1" if action == "profile" else "3", "1", "-file", LANE / (prefix + "-sample.txt")])
                rc = process.wait()
        save(LANE / (prefix + "-runner.exit.json"), {"exit": rc})
        assert rc == 0
    elif action == "stage":
        glue = LANE / "candidate/project/vendor/ngcc-opt-aarch64/sign-05/glue" / PARAM
        glue.mkdir(parents=True)
        for p in ref("candidate").glob("*.h"):
            shutil.copy2(p, glue / p.name)
        original = (ref("candidate") / "fields.c").read_text()
        needle = "bf8_t bf8_inv_sm4(bf8_t in)"
        assert original.count(needle) == 1
        (glue / "fields.c").write_text(original.replace(needle, "bf8_t pqf_reference_bf8_inv_sm4(bf8_t in)"))
        save(LANE / "glue-receipt.json", {"source": sha(ref("candidate") / "fields.c"),
            "change": "only rename unused reference inverse; assembly exports original inverse ABI",
            "output": sha(glue / "fields.c")})
    elif action == "candidate":
        root = LANE / "candidate/project"
        sys.path.insert(0, str(root / "tools"))
        import arm_optimization as arm
        # check_output is not intercepted by budget.install; preserve its interface.
        def admitted_output(argv, **kwargs):
            kwargs["stdout"] = subprocess.PIPE
            kwargs["check"] = True
            return budget.run(argv, **kwargs).stdout
        subprocess.check_output = admitted_output
        arm.build("sign-05", [PARAM], LANE / "candidate/work", LANE / "candidate/build", jobs=1)
    elif action == "compile":
        api = LANE / "installed/project/vendor/ngcc/api"
        run("kat-compile", ["clang", "-O2", "-std=gnu11", "-I" + str(api),
            api / "ngcc_kat.c", api / "drng.c", "-o", LANE / "ngcc_kat"])
        run("api-compile", ["clang", "-O2", "-std=gnu11", "-I" + str(api),
            LANE / "api-parity.c", "-o", LANE / "api-parity"])
        asm = LANE / "candidate/project/vendor/ngcc-opt-aarch64/sign-05/asm/inverse_sm4.S"
        for suffix, flags in (("", []), ("-sanitized", ["-fsanitize=address,undefined", "-fno-sanitize-recover=all"])):
            run("oracle" + suffix + "-compile", ["clang", "-O2", *flags, LANE / "oracle.c",
                asm, "-o", LANE / ("oracle" + suffix)])
    elif action == "correctness":
        run("oracle", [LANE / "oracle"])
        run("oracle-sanitized", [LANE / "oracle-sanitized"])
        run("api-parity", [LANE / "api-parity", lib("installed"), lib("candidate")])
        for side in ("installed", "candidate"):
            folder = LANE / ("kat-" + side)
            folder.mkdir()
            run("kat-" + side, [LANE / "ngcc_kat", "--out-dir", folder,
                "--count", "100", "--timeout", "0", lib(side)], allowed=(0, 2))
        a = LANE / ("kat-installed/KAT_SIG_" + PARAM + ".txt")
        b = LANE / ("kat-candidate/KAT_SIG_" + PARAM + ".txt")
        assert a.read_bytes() == b.read_bytes()
        assert a.read_text().count("Count = ") == 100
        save(LANE / "correctness.json", {"generated_kat_records_per_side": 100,
            "full_file_exact": True, "kat_sha256": sha(a),
            "official_vectors_checked": False, "direct_api": "api-parity.stdout",
            "arithmetic_cases": 256, "sanitizer_scope": "oracle C harness ASan/UBSan; assembly and API libraries uninstrumented"})
    elif action == "formal":
        assert sha(LANE / "timing-runner") == json.loads((LANE / "runner-freeze.json").read_text())["runner"]
        assert json.loads((LANE / "correctness.json").read_text())["full_file_exact"]
        for batch in range(3):
            checks = {}
            for side in (("installed", "candidate") if batch % 2 == 0 else ("candidate", "installed")):
                name = f"formal-{side}-{batch}"
                raw = LANE / (name + ".json")
                run(name, [LANE / "timing-runner", "speed-cpu", lib(side), "30", raw, "56"])
                d = json.loads(raw.read_text())
                assert d["samples"] == 30
                checks[side] = d["public_case_fnv1a64"]
            assert checks["installed"] == checks["candidate"]
    elif action == "dispatch":
        name = sys.argv[2]
        run(name, [sys.executable, "-B", LANE / "lane.py", name])
    elif action == "abi":
        for side in ("installed", "candidate"):
            run("exports-" + side, ["nm", "-gU", lib(side)])
            run("dependencies-" + side, ["otool", "-L", lib(side)])
        run("disassembly", ["otool", "-tvV", lib("candidate")])
        run("compiler", ["clang", "--version"])
        run("sdk", ["xcrun", "--show-sdk-path"])
        run("sdk-version", ["xcrun", "--show-sdk-version"])
        run("host", ["sysctl", "hw.model", "hw.ncpu", "machdep.cpu.brand_string"])
        run("runner-dependencies", ["otool", "-L", LANE / "timing-runner"])
        run("os", ["sw_vers"])
    elif action == "dependencies":
        receipt = json.loads((LANE / "installed/cmake/ngcc-reports/build.json").read_text())
        cwd = LANE / "installed/cmake/ngcc-work/sign-05"
        run("reference-dry-commands", ["make", "-n", "-B", "-k", "-j1", f"lib/lib{PARAM}.so",
            "NGCC_CFLAGS=" + receipt["cflags"], "NGCC_CXXFLAGS=" + receipt["cxxflags"],
            "CC=clang", "CXX=clang++", "NGCC_LDFLAGS=-dynamiclib -Wl,-undefined,error",
            "NGCC_LDLIBS=-lm -L/opt/homebrew/opt/openssl@3/lib -L/opt/homebrew/opt/gmp/lib"], cwd)
        index = []
        for side, log, cwd in (
            ("installed", LANE / "reference-dry-commands.stdout", cwd),
            ("candidate", LANE / "candidate/build/sign-05.build.log", LANE / "candidate/work/sign-05")):
            for i, line in enumerate(log.read_text().splitlines()):
                if not line.startswith("clang ") or " -c " not in line:
                    continue
                args = shlex.split(line); clean = []; j = 0
                while j < len(args):
                    if args[j] == "-o": j += 2; continue
                    if args[j] == "-c": j += 1; continue
                    clean.append(args[j]); j += 1
                name = f"dependency-{side}-{i}"
                run(name, [*clean, "-M", "-MT", "proof"], cwd)
                index.append({"name": name, "cwd": str(cwd), "original_argv": args,
                    "provenance": "ordinary build dry expansion" if side == "installed" else "actual unchanged builder log"})
        for name in ("api-compile", "kat-compile", "oracle-compile"):
            args = json.loads((LANE / (name + ".command.json")).read_text())["argv"]
            i = args.index("-o"); args = args[:i] + args[i + 2:]
            dep = "dependency-" + name
            run(dep, [*args, "-M", "-MT", "proof"])
            index.append({"name": dep, "cwd": str(LANE), "original_argv": args})
        save(LANE / "dependency-index.json", index)
        assert len(index) >= 40
    elif action in ("dependency-index-recover", "dependency-index-recover-r2"):
        index = []
        for p in sorted(LANE.glob("dependency-*.command.json")):
            name = p.name.removesuffix(".command.json")
            command = json.loads(p.read_text())
            if command["argv"][0] != "clang":
                continue
            assert json.loads((LANE / (name + ".exit.json")).read_text())["exit"] == 0
            args = command["argv"]
            index.append({"name": name, "cwd": command["cwd"], "dependency_argv": args,
                "provenance": "retained completed dependency commands; initial count assertion was too high"})
        assert len(index) >= 40
        save(LANE / "dependency-index.json", index)
    elif action in ("patch-check", "patch-check-r2", "patch-check-r3"):
        suffix = "-r3" if action == "patch-check-r3" else ""
        root = LANE / ("patch-replay" + suffix)
        root.mkdir(exist_ok=True)
        run("patch-validation-check" + suffix, ["git", "apply", "--check", LANE / "promotion.patch"], root)
        run("patch-replay" + suffix, ["git", "apply", LANE / "promotion.patch"], root)
        original = LANE / "candidate/project/vendor/ngcc-opt-aarch64/sign-05"
        for p in original.rglob("*"):
            if p.is_file():
                assert p.read_bytes() == (root / p.relative_to(LANE / "candidate/project")).read_bytes()
        save(LANE / "patch-replay.json", {"exact_bytes": True, "patch_sha256": sha(LANE / "promotion.patch")})
    elif action == "final-main":
        run("final-head", ["git", "rev-parse", "HEAD"], REPO)
        run("final-status", ["git", "status", "--porcelain"], REPO)
        save(LANE / "main-tree-receipt.json", {
            "initial_head": (LANE / "head.stdout").read_text().strip(),
            "final_head": (LANE / "final-head.stdout").read_text().strip(),
            "initial_status": (LANE / "initial-status.stdout").read_text(),
            "final_status": (LANE / "final-status.stdout").read_text(),
            "lane_writes_to_main": False, "commit_or_push": False})
    elif action == "metadata-replay":
        run("builder-host-probe-replay", ["sysctl", "-a"])
        cwd = LANE / "candidate/work/sign-05"
        run("builder-source-query-replay", ["make", "-s", "-f", cwd / ".pqf-source-query.mk",
            "pqf-source-list"], cwd)
        save(LANE / "metadata-replay.json", {
            "scope": "metadata only; no build, native computation or timing rerun",
            "limitation": "initial unchanged builder check_output host/source stdout was consumed, not separately archived; receipt contains parsed host, and raw re-expansion is retained here"})
    elif action == "patch":
        run("patch-generate", [sys.executable, "-B", LANE / "seal.py", "--patch"], native=True)
    elif action == "patch-r2":
        shutil.copy2(LANE / "promotion.patch", LANE / "promotion-initial.patch")
        run("patch-generate-r2", [sys.executable, "-B", LANE / "seal.py", "--patch"], native=True)
    elif action == "seal":
        run("seal", [sys.executable, "-B", LANE / "seal.py"], native=True)
    elif action == "verify":
        run("verify", [sys.executable, "-B", LANE / "seal.py", "--verify"], native=True)
    elif action == "runner-rpaths":
        run("runner-rpaths", ["otool", "-l", LANE / "timing-runner"])
    else:
        raise ValueError(action)


if __name__ == "__main__":
    main()
