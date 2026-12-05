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
HEAD = "4b3a7cd11303037397425bde4b4fe79fd4db4ef2"
sys.path.insert(0, "/Users/bytedance/Library/Caches/pqforge-supervision/four-worker-budget")
import budget
os.environ["PQF_THREE_SLOT_BUDGET"] = str(budget.BUDGET)
os.environ["PATH"] = "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin:/opt/homebrew/bin:" + os.environ["PATH"]
budget.install()

def admitted_output(argv, **kwargs):
    name="output-"+str(len(list(LANE.glob("output-*.command.json"))))
    run(name, argv, kwargs.get("cwd"))
    p=LANE/(name+".log")
    return p.read_text() if kwargs.get("text") or kwargs.get("universal_newlines") else p.read_bytes()

subprocess.check_output = admitted_output

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def save(p, data):
    Path(p).write_text(json.dumps(data, indent=2) + "\n")

def run(name, argv, cwd=None, allowed=(0,)):
    argv = list(map(str, argv))
    save(LANE/(name+".command.json"), {"argv":argv, "cwd":str(cwd or LANE)})
    start = time.monotonic()
    with (LANE/(name+".log")).open("x") as log:
        r = budget.run(argv, cwd=cwd or LANE, stdout=log, stderr=subprocess.STDOUT)
    save(LANE/(name+".exit.json"), {"exit":r.returncode,"seconds":time.monotonic()-start})
    print(name, r.returncode, flush=True)
    if r.returncode not in allowed:
        raise RuntimeError(name)

def lib(side):
    if side == "installed":
        return LANE/"installed/prefix/lib/pqforge/modules/sign-31/lib/libTSUOV_256.so"
    return LANE/"candidate/build/modules/sign-31/lib/libTSUOV_256.so"

def ref(side):
    return LANE/side/"project/vendor/ngcc/sign-31/Implementations/Digital_Signature-TSUOV-x86-Reference_Implementation/API_PKC/Implementations/Reference_Implementation/TSUOV_256"

if __name__ == "__main__":
    action = sys.argv[1]
    if action == "prepare":
        run("frozen-object", ["git","cat-file","-t",HEAD], REPO)
        run("archive", ["git","archive","--format=tar","-o",LANE/"head.tar",HEAD], REPO)
        for side in ("installed","candidate"):
            root=LANE/side/"project"
            root.mkdir(parents=True)
            run("extract-"+side, ["tar","-xf",LANE/"head.tar","-C",root])
        for name in ("contract.md","baseline.json","assignments.json"):
            shutil.copy2(Path("/Users/bytedance/Library/Caches/pqforge-supervision/breadth-r08")/name,LANE/name)
        shutil.copy2("/Users/bytedance/Library/Caches/pqforge-supervision/breadth-r06/contract.md",LANE/"contract-r06.md")
        save(LANE/"selection.json", {"schema":1,"candidates":[{"id":"sign-31","parameters":["TSUOV_256"],"backends":["reference"]}]})
    elif action == "stage":
        base=LANE/"candidate/project/vendor/ngcc-opt-aarch64/sign-31"
        dest=base/"glue/TSUOV_256"
        dest.mkdir()
        for p in ref("candidate").glob("*.h"):
            shutil.copy2(p,dest/p.name)
        shutil.copy2(ref("candidate")/"tsuov_core.c",dest/"tsuov_core.c")
        prior=Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/tsuov128-breadth-r06")
        for name in ("api-parity.c","oracle.c"):
            shutil.copy2(prior/name,LANE/name)
    elif action == "reference":
        root=LANE/"installed/project"
        build=LANE/"installed/cmake"
        run("configure",["cmake","-S",root,"-B",build,"-DCMAKE_BUILD_TYPE=Release",
            "-DCMAKE_C_FLAGS_RELEASE=-O2 -DNDEBUG","-DCMAKE_CXX_FLAGS_RELEASE=-O2 -DNDEBUG",
            "-DPython3_EXECUTABLE=/opt/homebrew/bin/python3.12",
            "-DPQFORGE_SELECTION="+str(LANE/"selection.json"),"-DPQFORGE_PROVIDER=OFF",
            "-DPQFORGE_FROST=OFF","-DBUILD_TESTING=OFF",
            "-DCMAKE_INSTALL_PREFIX="+str(LANE/"installed/prefix")])
        run("reference-build",["cmake","--build",build,"--parallel","1"])
        run("reference-install",["cmake","--install",build])
        built=build/"modules/sign-31/lib/libTSUOV_256.so"
        assert sha(built)==sha(lib("installed"))
        save(LANE/"install-receipt.json",{"built":str(built),"installed":str(lib("installed")),"sha256":sha(built),"exact":True})
        shutil.copy2(build/"pqforge-ngcc",LANE/"timing-runner")
        shutil.copytree(root/"tools",LANE/"timing-source/tools")
        shutil.copytree(root/"src/core",LANE/"timing-source/core")
        core=build/"lib/libpqforge.0.2.0.dylib"
        save(LANE/"runner-freeze.json",{"runner":sha(LANE/"timing-runner"),
            "source":sha(root/"tools/ngcc_runner.c"),"schedule":"original-48-byte-sample-index-v1",
            "message_bytes":56,"samples":30,"paired_batches":3,
            "libpqforge":str(core),"libpqforge_sha256":sha(core)})
    elif action == "candidate":
        root=LANE/"candidate/project"
        sys.path.insert(0,str(root/"tools"))
        import arm_optimization as arm
        arm.build("sign-31",["TSUOV_256"],LANE/"candidate/work",LANE/"candidate/build",jobs=1)
    elif action == "compile":
        api=LANE/"installed/project/vendor/ngcc/api"
        run("kat-compile",["clang","-O2","-std=gnu11","-I"+str(api),api/"ngcc_kat.c",api/"drng.c","-o",LANE/"ngcc_kat"])
        run("api-compile",["clang","-O2","-std=gnu11","-I"+str(api),LANE/"api-parity.c","-o",LANE/"api-parity"])
        for suffix,flags in (("",[]),("-sanitized",["-fsanitize=address,undefined","-fno-sanitize-recover=all"])):
            run("oracle"+suffix+"-compile",["clang","-O2",*flags,LANE/"oracle.c",
                LANE/"candidate/project/vendor/ngcc-opt-aarch64/sign-31/asm/dot4_256.S","-o",LANE/("oracle"+suffix)])
    elif action == "correctness":
        run("oracle",[LANE/"oracle"])
        run("oracle-sanitized",[LANE/"oracle-sanitized"])
        run("api-parity",[LANE/"api-parity",lib("installed"),lib("candidate")])
        for side in ("installed","candidate"):
            folder=LANE/("kat-"+side)
            folder.mkdir()
            run("kat-"+side,[LANE/"ngcc_kat","--out-dir",folder,"--count","100","--timeout","0",lib(side)],allowed=(0,2))
        a=LANE/"kat-installed/KAT_SIG_TSUOV_256.txt"
        b=LANE/"kat-candidate/KAT_SIG_TSUOV_256.txt"
        assert a.read_bytes()==b.read_bytes()
        assert a.read_text().count("Count = ")==100
        save(LANE/"correctness.json",{"generated_kat_records_per_side":100,"full_file_exact":True,
            "kat_sha256":sha(a),"official_vectors_checked":False,
            "direct_api":"api-parity.log","arithmetic":"oracle.log","sanitizer_scope":"oracle C only; assembly uninstrumented"})
    elif action == "formal":
        assert sha(LANE/"timing-runner")==json.loads((LANE/"runner-freeze.json").read_text())["runner"]
        for batch in range(3):
            checks={}
            for side in (("installed","candidate") if batch%2==0 else ("candidate","installed")):
                name=f"formal-{side}-{batch}"
                raw=LANE/(name+".json")
                run(name,[LANE/"timing-runner","speed-cpu",lib(side),"30",raw,"56"])
                d=json.loads(raw.read_text())
                assert d["samples"]==30
                checks[side]=d["public_case_fnv1a64"]
            assert checks["installed"]==checks["candidate"]
    elif action == "abi":
        for side in ("installed","candidate"):
            run("exports-"+side,["nm","-gU",lib(side)])
            run("dependencies-"+side,["otool","-L",lib(side)])
        run("disassembly",["otool","-tvV",lib("candidate")])
        run("compiler",["clang","--version"])
        run("sdk",["xcrun","--show-sdk-path"])
        run("sdk-version",["xcrun","--show-sdk-version"])
        run("host",["sysctl","hw.model","hw.ncpu","machdep.cpu.brand_string"])
        run("runner-dependencies",["otool","-L",LANE/"timing-runner"])
        run("os",["sw_vers"])
    elif action == "full-output":
        api=LANE/"installed/project/vendor/ngcc/api"
        run("full-compile",["clang","-O2","-std=gnu11","-I"+str(api),LANE/"full-output.c","-o",LANE/"full-output"])
        run("full-output",[LANE/"full-output",lib("installed"),lib("candidate")])
        assert (LANE/"full-installed.bin").read_bytes()==(LANE/"full-candidate.bin").read_bytes()
        checks=(LANE/"full-output.log").read_text().splitlines()
        assert len(checks)==30
        for side in ("installed","candidate"):
            for batch in range(3):
                assert checks==json.loads((LANE/f"formal-{side}-{batch}.json").read_text())["public_case_fnv1a64"]
        save(LANE/"full-output.json",{"cases_per_side":30,"exact":True,"checksums_match_all_formal_batches":True,
            "binary_sha256":sha(LANE/"full-installed.bin"),"scope":"untimed seed replay; not an additional formal sequence"})
    elif action == "dependencies":
        receipt=json.loads((LANE/"installed/cmake/ngcc-reports/build.json").read_text())
        cwd=LANE/"installed/cmake/ngcc-work/sign-31"
        run("reference-dry-commands",["make","-n","-B","-j1","lib/libTSUOV_256.so",
            "NGCC_CFLAGS="+receipt["cflags"],"NGCC_CXXFLAGS="+receipt["cxxflags"],
            "CC=clang","CXX=clang++","NGCC_LDFLAGS=-dynamiclib -Wl,-undefined,error",
            "NGCC_LDLIBS=-lm -L/opt/homebrew/opt/openssl@3/lib -L/opt/homebrew/opt/gmp/lib"],cwd)
        index=[]
        for side,log,cwd in (
            ("reference",LANE/"reference-dry-commands.log",cwd),
            ("candidate",LANE/"candidate/build/sign-31.build.log",LANE/"candidate/work/sign-31")):
            for i,line in enumerate(log.read_text().splitlines()):
                if not line.startswith("clang ") or " -c " not in line: continue
                args=shlex.split(line); clean=[]; j=0
                while j<len(args):
                    if args[j]=="-o": j+=2; continue
                    if args[j]=="-c": j+=1; continue
                    clean.append(args[j]); j+=1
                name=f"dependency-{side}-{i}"
                run(name,[*clean,"-M","-MT","proof"],cwd)
                index.append({"name":name,"cwd":str(cwd),"original_argv":args})
        for name in ("api-compile","kat-compile","oracle-compile","full-compile"):
            args=json.loads((LANE/(name+".command.json")).read_text())["argv"]
            i=args.index("-o"); args=args[:i]+args[i+2:]
            dep="dependency-"+name
            run(dep,[*args,"-M","-MT","proof"])
            index.append({"name":dep,"cwd":str(LANE),"original_argv":args})
        save(LANE/"dependency-index.json",index)
    elif action == "tool-identities":
        run("tool-dependencies",["otool","-L","/Library/Developer/CommandLineTools/usr/bin/clang",
            "/opt/homebrew/bin/python3.12",
            "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin/cmake"])
    elif action == "patch":
        run("patch-generate",["/opt/homebrew/bin/python3.12","-B",
            "/Users/bytedance/Library/Caches/pqforge-supervision/run_four_native.py",
            "/opt/homebrew/bin/python3.12","-B",LANE/"seal.py","--patch"])
        root=LANE/"patch-replay"
        dest=root/"vendor/ngcc-opt-aarch64/sign-31"
        dest.parent.mkdir(parents=True)
        shutil.copytree(LANE/"installed/project/vendor/ngcc-opt-aarch64/sign-31",dest)
        run("patch-check",["git","apply","--check",LANE/"promotion.patch"],root)
        run("patch-apply",["git","apply",LANE/"promotion.patch"],root)
        original=LANE/"candidate/project/vendor/ngcc-opt-aarch64/sign-31"
        for p in original.rglob("*"):
            if p.is_file(): assert p.read_bytes()==(dest/p.relative_to(original)).read_bytes()
        save(LANE/"patch-replay.json",{"exact_bytes":True,"patch_sha256":sha(LANE/"promotion.patch"),
            "files":{str(p.relative_to(root)):sha(p) for p in dest.rglob("*") if p.is_file()}})
    elif action in ("seal","seal-r2","verify"):
        run(action,["/opt/homebrew/bin/python3.12","-B",
            "/Users/bytedance/Library/Caches/pqforge-supervision/run_four_native.py",
            "/opt/homebrew/bin/python3.12","-B",LANE/"seal.py",*(["--verify"] if action=="verify" else [])])
    else:
        raise ValueError(action)
