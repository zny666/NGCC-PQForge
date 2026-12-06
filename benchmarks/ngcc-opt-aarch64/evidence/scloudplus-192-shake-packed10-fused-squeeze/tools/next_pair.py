"""Small frozen projects and ordinary builders for the next two parameters."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
import fcntl
from contextlib import contextmanager, nullcontext

H = Path(__file__).resolve().parent
C = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume")
R = Path("/Users/bytedance/dev/PQForge")
PY = "/opt/homebrew/bin/python3.12"
CM = "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin/cmake"
sys.path.insert(0, str(H.parent / "four-worker-budget"))
import budget
os.environ["PQF_THREE_SLOT_BUDGET"] = str(budget.BUDGET)
budget.install()
os.environ["CMAKE_BUILD_PARALLEL_LEVEL"] = "1"
os.environ["PATH"] = str(Path(CM).parent) + ":/opt/homebrew/bin:" + os.environ["PATH"]

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def save(p, value):
    Path(p).write_text(json.dumps(value, indent=2) + "\n")

@contextmanager
def cmake_parent_slot():
    """Keep one native slot available for CMake's nested Python probes."""
    directory=H.parent/"cmake-parent-budget"
    directory.mkdir(exist_ok=True)
    lease=None
    while lease is None:
        for number in range(3):
            stream=(directory/str(number)).open("a+b")
            try:
                fcntl.flock(stream,fcntl.LOCK_EX|fcntl.LOCK_NB)
                lease=stream
                break
            except BlockingIOError:
                stream.close()
        if lease is None: time.sleep(.05)
    try:
        yield
    finally:
        lease.close()

def run(lane, tag, argv, cwd=None, allowed=(0,)):
    argv = list(map(str, argv))
    save(lane / (tag + ".command.json"), {"argv": argv, "cwd": str(cwd or lane), "native_limit":4,"jobs":1})
    start = time.monotonic()
    with (lane / (tag + ".log")).open("x") as log:
        with cmake_parent_slot() if Path(argv[0]).name=="cmake" else nullcontext():
            result = budget.run(argv, cwd=cwd or lane, stdout=log, stderr=subprocess.STDOUT)
    save(lane / (tag + ".exit.json"), {"exit": result.returncode,"seconds": time.monotonic()-start})
    print(tag, result.returncode, flush=True)
    if result.returncode not in allowed:
        raise RuntimeError(str(lane / (tag + ".log")))

def paths(name):
    if name in ("resolved160s", "resolved256s"):
        csp = int(name[8:-1])
        return "sign-21", f"ReSolveD-alpha-{csp}s", C / f"{name}-breadth-r{76 if csp == 160 else 77}"
    if name in ("pike2","pike3"):
        level=int(name[-1])
        return "kem-31",f"NGCC-{level}",C/f"{name}-breadth-r{74 if level==2 else 75}"
    if name in ("cedrus512f","cedrus512s"):
        original_round="r56" if name=="cedrus512f" else "r57"
        cached_round="r72" if name=="cedrus512f" else "r73"
        round_id=os.environ.get("PQF_CEDRUS512_ROUND",original_round)
        assert round_id in (original_round,cached_round)
        return "sign-03","CEDRUSC-"+name[6:],C/f"{name}-breadth-{round_id}"
    if name in ("alpha512f","alpha512s"):
        original_round="r54" if name=="alpha512f" else "r55"
        cached_round="r64" if name=="alpha512f" else "r65"
        round_id=os.environ.get("PQF_ALPHA512_ROUND",original_round)
        assert round_id in (original_round,cached_round)
        return "sign-04","CEDRUSALPHA-"+name[5:],C/f"{name}-breadth-{round_id}"
    if name in ("cedrus384s","alpha384s"):
        identity,parameter,round_id=("sign-03","CEDRUSC-384s","r45") if name=="cedrus384s" else ("sign-04","CEDRUSALPHA-384s","r46")
        original_round=round_id
        prefix_round="r48" if name=="cedrus384s" else "r49"
        partial_prefix_round="r52" if name=="cedrus384s" else "r53"
        round_id=os.environ.get("PQF_N48_S_ROUND",original_round)
        assert round_id in ((original_round,prefix_round,partial_prefix_round,"r69") if name=="alpha384s" else (original_round,prefix_round,partial_prefix_round,"r71"))
        return identity,parameter,C/f"{name}-breadth-{round_id}"
    if name in ("phoenix128s","phoenix192s","phoenix256s","phoenix384s","phoenix512f","phoenix512s"):
        return "sign-19","Phoenix-SHAKE-"+name[7:],C/f"{name}-breadth-r43"
    if name in ("cedrus384f","alpha384f"):
        identity,parameter,round_id=("sign-03","CEDRUSC-384f","r41") if name=="cedrus384f" else ("sign-04","CEDRUSALPHA-384f","r42")
        if name=="cedrus384f":
            round_id=os.environ.get("PQF_CEDRUS384_ROUND","r41")
            assert round_id in ("r41","r44","r70")
        else:
            round_id=os.environ.get("PQF_ALPHA384_ROUND","r42")
            assert round_id in ("r42","r47","r68")
        return identity,parameter,C/f"{name}-breadth-{round_id}"
    if name=="alpha160f":
        round_id=os.environ.get("PQF_ALPHA160_ROUND","r33")
        assert round_id in ("r33","r59")
        return "sign-04","CEDRUSALPHA-160f",C/f"{name}-breadth-{round_id}"
    if name=="alpha256f":
        round_id=os.environ.get("PQF_ALPHA256_ROUND","r40")
        assert round_id in ("r40","r62")
        return "sign-04","CEDRUSALPHA-256f",C/f"{name}-breadth-{round_id}"
    if name in ("alpha160s","alpha256s"):
        original_round="r36" if name=="alpha160s" else "r37"
        partial_round="r50" if name=="alpha160s" else "r51"
        round_id=os.environ.get("PQF_ALPHA_S_ROUND",original_round)
        assert round_id in ((original_round,partial_round,"r60") if name=="alpha160s" else (original_round,partial_round,"r63"))
        return "sign-04","CEDRUSALPHA-"+name[5:],C/f"{name}-breadth-{round_id}"
    if name=="cedrus160f":
        round_id=os.environ.get("PQF_CEDRUS160_ROUND","r29")
        assert round_id in ("r29","r32","r58")
        return "sign-03", "CEDRUSC-160f", C / f"{name}-breadth-{round_id}"
    if name in ("cedrus160s","cedrus256s"):
        original_round="r30" if name=="cedrus160s" else "r31"
        partial_round="r38" if name=="cedrus160s" else "r39"
        round_id=os.environ.get("PQF_CEDRUS_S_ROUND",original_round)
        assert round_id in ((original_round,partial_round,"r61") if name=="cedrus160s" else (original_round,partial_round,"r67"))
        return "sign-03", "CEDRUSC-"+name[6:], C / f"{name}-breadth-{round_id}"
    if name=="cedrus256f":
        round_id=os.environ.get("PQF_CEDRUS256_ROUND","r27")
        assert round_id in ("r27","r66")
        return "sign-03", "CEDRUSC-"+name[6:], C / f"{name}-breadth-{round_id}"
    if name in ("phoenix128f","phoenix192f","phoenix256f","phoenix384f"):
        round_id=os.environ.get("PQF_PHOENIX_ROUND","r26")
        assert round_id in ("r26","r28","r34")
        return "sign-19", "Phoenix-SHAKE-"+name[7:], C / f"{name}-breadth-{round_id}"
    if name in ("feilian512","feilian768","feilian1024"):
        return "hash-10", "FEILIAN"+name[7:], C / f"{name}-breadth-r23"
    if name in ("llh256","llh512"):
        return "hash-16", "LLH-"+name[3:], C / f"{name}-breadth-r20"
    if name in ("mofang256", "mofang512", "mofang256xof"):
        parameter = {"mofang256":"MoFang-256","mofang512":"MoFang-512","mofang256xof":"MoFang-256-XOF"}[name]
        return "hash-19", parameter, C / f"{name}-breadth-r19"
    if name == "yuanyang2048":
        return "kem-40", "yuanyang-2048", C / "yuanyang2048-breadth-r12"
    if name.startswith("thunderxof"):
        strength = int(name.removeprefix("thunderxof"))
        assert strength in (256,384,512)
        return "hash-33", f"Thunder-XOF-{strength}", C / f"{name}-breadth-r14"
    assert name == "tsuov512"
    return "sign-31", "TSUOV_512", C / "tsuov512-breadth-r12"

def libraries(name):
    identity, parameter, lane = paths(name)
    return [lane / "installed/prefix/lib/pqforge/modules" / identity / "lib" / f"lib{parameter}.so",
            lane / "candidate/build/modules" / identity / "lib" / f"lib{parameter}.so"]

def evidence_folder(name):
    _, parameter, lane = paths(name)
    if name in ("resolved160s", "resolved256s"):
        return parameter.lower() + "-field-aes"
    if name in ("pike2","pike3"):
        return parameter.lower()+"-fused-field"
    if name in ("cedrus512f","cedrus512s") and lane.name.endswith(("r72","r73")):
        return parameter.lower()+"-cached-words-wots"
    if name in ("cedrus384f","cedrus384s") and lane.name.endswith(("r70","r71")):
        return parameter.lower()+"-cached-words-wots"
    if name in ("alpha384f","alpha384s") and lane.name.endswith(("r68","r69")):
        return parameter.lower()+"-cached-words-wots"
    if name in ("alpha160f","alpha160s") and lane.name.endswith(("r59","r60")):
        return parameter.lower()+"-cached-words-wots"
    if name in ("alpha256f","alpha256s") and lane.name.endswith(("r62","r63")):
        return parameter.lower()+"-cached-words-wots"
    if name in ("alpha512f","alpha512s") and lane.name.endswith(("r64","r65")):
        return parameter.lower()+"-cached-words-wots"
    if name=="cedrus160f" and lane.name.endswith("r58"):
        return parameter.lower()+"-cached-words-wots"
    if name=="cedrus160s" and lane.name.endswith("r61"):
        return parameter.lower()+"-cached-words-wots"
    if name in ("cedrus256f","cedrus256s") and lane.name.endswith(("r66","r67")):
        return parameter.lower()+"-cached-words-wots"
    if name=="cedrus512s":
        return parameter.lower()+"-singleton-seed-prefix-wots"
    if name=="cedrus512f":
        return parameter.lower()+"-partial-batch-wots"
    if name in ("alpha512f","alpha512s"):
        return parameter.lower()+"-seed-prefix-wots"
    if name in ("cedrus384s","alpha384s") and lane.name.endswith(("r52","r53")):
        return parameter.lower()+"-partial-leaf-prefix-wots"
    if name in ("alpha160s","alpha256s") and lane.name.endswith(("r50","r51")):
        return parameter.lower()+"-partial-batch-wots"
    if name in ("cedrus384s","alpha384s") and lane.name.endswith(("r48","r49")):
        return parameter.lower()+"-leaf-prefix-wots"
    if name=="cedrus384f" and lane.name.endswith("r44"):
        return parameter.lower()+"-leaf-prefix-wots"
    if name=="alpha384f" and lane.name.endswith("r47"):
        return parameter.lower()+"-leaf-prefix-wots"
    if name=="cedrus160f" and lane.name.endswith("r32"): return parameter.lower()+"-packed-wots"
    if name in ("cedrus160s","cedrus256s") and lane.name.endswith(("r38","r39")):
        return parameter.lower()+"-partial-batch-wots"
    if name.startswith(("cedrus","alpha")): return parameter.lower()+"-batch-wots"
    if name.startswith("feilian") and lane.name.endswith("r23"):
        return parameter.lower()+"-interleaved"
    if name.startswith("phoenix"):
        if lane.name.endswith("r34"): return parameter.lower()+"-register-renamed"
        if lane.name.endswith("r28"): return parameter.lower()+"-fused-theta"
        return parameter.lower()+("-compact-chi" if lane.name.endswith("r26") else "-fused-shake")
    return parameter.lower() if name.startswith(("thunderxof","mofang","llh","feilian")) else "yuanyang-2048" if name=="yuanyang2048" else "tsuov-512"

def selected_config_equal(accepted, published, parameter):
    assert {k:v for k,v in accepted.items() if k!="overrides"}=={k:v for k,v in published.items() if k!="overrides"}
    assert set(accepted["overrides"])==set(published["overrides"])
    assert accepted["overrides"][parameter]==published["overrides"][parameter]
    return [p for p in accepted["overrides"] if accepted["overrides"][p]!=published["overrides"][p]]

def setup(name):
    identity, parameter, lane = paths(name)
    lane.mkdir()
    for side in ("installed", "candidate"):
        root = lane / side / "project"
        root.mkdir(parents=True)
        for folder in ("tools", "src", "include", "cmake", "tests", "metadata"):
            shutil.copytree(R / folder, root / folder, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        shutil.copy2(R / "CMakeLists.txt", root / "CMakeLists.txt")
        (root / "vendor").mkdir()
        # Complete immutable receipt is verified by the ordinary builder.
        (root / "vendor/ngcc").symlink_to(R / "vendor/ngcc", target_is_directory=True)
        dest = root / "vendor/ngcc-opt-aarch64" / identity
        dest.parent.mkdir()
        shutil.copytree(R / "vendor/ngcc-opt-aarch64" / identity, dest)
    base = lane / "candidate/project/vendor/ngcc-opt-aarch64" / identity
    config = json.loads((base / "implementation.json").read_text())
    config["parameters"].append(parameter)
    if name == "yuanyang2048":
        text = (base / "glue/ntt1024.c").read_text().replace("yy1024", "yy2048")
        # Every non-forward routine must remain the exact 2048 reference.
        original = (R / "vendor/ngcc/kem-40/Implementations/Reference_Implementation/yuanyang-2048/ntt.c").read_text()
        begin, end = text.index("void\nqntt_forward_partial"), text.index("\nvoid\nqntt_forward(")
        a, b = original.index("void\nqntt_forward_partial"), original.index("\nvoid\nqntt_forward(")
        original = original[:a] + text[begin:end] + original[b:]
        original = original.replace('#include "ntttable.h"', '#include "ntttable.h"\n\n#if YUANYANG_D != 2048 || YUANYANG_LOGD != 11\n#error "This overlay requires yuanyang-2048"\n#endif\nextern void yy2048_forward4(uint32_t *, uint32_t *, unsigned long, uint32_t);')
        original = original.replace("This file was generated for yuanyang-512:", "Root tables are supplied by the yuanyang-2048 reference ntttable.h;")
        original = original.replace(" *   d       = 512", " *   d       = 2048").replace(" *   logd    = 9", " *   logd    = 11")
        original = original.replace(" *   psi     = 898500465", " *   psi     = 1543607367").replace(" *   psi^-1  = 487056385", f" *   psi^-1  = {pow(1543607367,-1,2147352577)}")
        (base / "glue/ntt2048.c").write_text(original)
        (base / "asm/forward2048.S").write_text((base / "asm/forward1024.S").read_text().replace("yy1024","yy2048"))
        config["assembly"].append("asm/forward2048.S")
        config["overrides"][parameter] = {"replace": {"src/yuanyang-2048/ntt.c":"glue/ntt2048.c"}}
    else:
        dest = base / "glue/TSUOV_512"
        dest.mkdir()
        ref = R / "vendor/ngcc/sign-31/Implementations/Digital_Signature-TSUOV-x86-Reference_Implementation/API_PKC/Implementations/Reference_Implementation/TSUOV_512"
        for header in ref.glob("*.h"):
            shutil.copy2(header, dest / header.name)
        text = (base / "glue/TSUOV_256/tsuov_core.c").read_text().replace("pqf_tsuov256", "pqf_tsuov512").replace("TSUOV_VARIANT != 256","TSUOV_VARIANT != 512").replace("TSUOV_V != 114","TSUOV_V != 218").replace("TSUOV_N != 119","TSUOV_N != 230").replace("specific to TSUOV_256","specific to TSUOV_512")
        (dest / "tsuov_core.c").write_text(text)
        (base / "asm/dot4_512.S").write_text((base / "asm/dot4_256.S").read_text().replace("pqf_tsuov256","pqf_tsuov512").replace("TSUOV256 uses 128-byte","TSUOV512 uses 224-byte"))
        config["assembly"].append("asm/dot4_512.S")
        config["overrides"][parameter] = {"replace": {"tsuov_core.c":"glue/TSUOV_512/tsuov_core.c"}}
    save(base / "implementation.json", config)
    save(lane / "selection.json", {"schema":1,"candidates":[{"id":identity,"parameters":[parameter],"backends":["reference"]}]})
    save(lane / "frozen-inputs.json", {"reference_receipt":sha(R / "vendor/ngcc/upstream.json"),
        "reference_root":str(R / "vendor/ngcc"),"sources":{str(p.relative_to(lane)):sha(p) for side in ("installed","candidate") for p in (lane / side / "project").rglob("*") if p.is_file() and not p.is_symlink()},
        "note":"Small project copies with complete read-only reference snapshot shared; no full repository archive."})
    print("setup", name, flush=True)

def reference(name):
    identity, parameter, lane = paths(name)
    root, build = lane / "installed/project", lane / "installed/cmake"
    run(lane,"configure",[CM,"-S",root,"-B",build,"-DCMAKE_BUILD_TYPE=Release",
        "-DCMAKE_C_FLAGS_RELEASE=-O2 -DNDEBUG","-DCMAKE_CXX_FLAGS_RELEASE=-O2 -DNDEBUG",
        "-DPython3_EXECUTABLE="+PY,"-DPQFORGE_SELECTION="+str(lane / "selection.json"),
        "-DPQFORGE_PROVIDER=OFF","-DPQFORGE_FROST=OFF","-DBUILD_TESTING=OFF",
        "-DCMAKE_INSTALL_PREFIX="+str(lane / "installed/prefix")])
    run(lane,"reference-build",[CM,"--build",build,"--parallel","1"])
    run(lane,"reference-install",[CM,"--install",build])
    installed = libraries(name)[0]
    assert sha(installed) == sha(build / "modules" / identity / "lib" / f"lib{parameter}.so")
    shutil.copy2(build / "pqforge-ngcc", lane / "timing-runner")
    save(lane / "install-receipt.json", {"path":str(installed),"sha256":sha(installed),"ordinary_install_exact":True})
    save(lane / "runner-freeze.json", {"sha256":sha(lane / "timing-runner"),"source_sha256":sha(root / "tools/ngcc_runner.c"),
        "core":str(build / "lib/libpqforge.0.2.0.dylib"),"core_sha256":sha(build / "lib/libpqforge.0.2.0.dylib"),
        "samples":30,"batches":3,"message_bytes":56,"seed_schedule":"original-48-byte-sample-index-v1"})

def candidate(name, parent=False, main=False, current=False):
    identity, parameter, lane = paths(name)
    root = R if main else lane / ("installed/project" if current else "candidate/project")
    sys.path.insert(0, str(root / "tools"))
    spec = importlib.util.spec_from_file_location("arm",root / "tools/arm_optimization.py")
    arm = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(arm)
    arm.subprocess.check_output = lambda argv, **kw: budget.run(argv, check=True, stdout=subprocess.PIPE, **kw).stdout
    folder = "main" if main else "current" if current else "parent" if parent else "candidate"
    arm.build(identity,[parameter],lane / folder / "work",lane / folder / "build",jobs=1)
    print("candidate",name,folder,flush=True)

def formal(name):
    _, _, lane = paths(name)
    assert sha(lane / "timing-runner") == json.loads((lane / "runner-freeze.json").read_text())["sha256"]
    libs = dict(zip(("installed","candidate"),libraries(name)))
    incremental = (name.startswith("phoenix") and lane.name.endswith(("r26","r28","r34","r43"))) or name.startswith(("cedrus","alpha","pike","resolved"))
    if incremental:
        identity, parameter, _ = paths(name)
        libs["current"] = lane / "current/build/modules" / identity / "lib" / f"lib{parameter}.so"
    for batch in range(3):
        checks = {}
        order = (("installed","current","candidate"),("candidate","installed","current"),("current","candidate","installed"))[batch] if incremental else (("installed","candidate") if batch % 2 == 0 else ("candidate","installed"))
        for side in order:
            tag = f"incremental-current-{batch}" if side=="current" else f"formal-{side}-{batch}"
            repeats = ["256"] if name.startswith(("thunderxof","mofang","llh","feilian")) else []
            run(lane, tag, [lane / "timing-runner","speed-cpu",libs[side],"30",lane / (tag+".json"),"56",*repeats])
            data = json.loads((lane / (tag+".json")).read_text())
            assert data["samples"] == 30
            checks[side] = data["public_case_fnv1a64"]
        assert all(value==checks["installed"] for value in checks.values())

if __name__ == "__main__":
    action, name = sys.argv[1:]
    {"setup":setup,"reference":reference,"candidate":candidate,"formal":formal,
     "parent":lambda n:candidate(n,True),"main":lambda n:candidate(n,main=True),
     "current":lambda n:candidate(n,current=True)}[action](name)
