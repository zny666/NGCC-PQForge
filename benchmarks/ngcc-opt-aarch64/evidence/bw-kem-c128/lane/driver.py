import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import time

L = Path(__file__).resolve().parent
R = Path("/Users/bytedance/dev/PQForge")
HEAD = "bd54c62f9d3e8eed481ceee80d114abef4a7d232"
B = Path("/Users/bytedance/Library/Caches/pqforge-supervision/four-worker-budget")
sys.path.insert(0, str(B))
import budget
os.environ["PQF_THREE_SLOT_BUDGET"] = str(budget.BUDGET)
subprocess.run = budget.run
def output(argv, **kw):
    return budget.run(argv, stdout=subprocess.PIPE, check=True, **kw).stdout
subprocess.check_output = output
def save(p, obj):
    Path(p).write_text(json.dumps(obj, indent=2) + "\n")
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def native(argv, name, accepted=(0,), cwd=None):
    argv = list(map(str, argv))
    save(L/(name+".command.json"), {"argv": argv, "cwd": str(cwd or L)})
    t = time.monotonic()
    with (L/(name+".stdout")).open("xb") as out, (L/(name+".stderr")).open("xb") as err:
        p = budget.native_run(argv, cwd=cwd or L, stdout=out, stderr=err)
    save(L/(name+".exit.json"), {"exit": p.returncode, "seconds": time.monotonic()-t})
    print(name, p.returncode, flush=True)
    if p.returncode not in accepted:
        raise RuntimeError(name)
def lib(side):
    return L/side/"build/modules/kem-08/lib/libBW_KEM_C128.so"
action = sys.argv[1]
if action == "setup-finish":
    shutil.copy2(L/"installed/project/vendor/ngcc/api/ngcc_kat.c", L/"ngcc_kat.c")
    save(L/"selection.json", {"head":HEAD, "parameter":"BW_KEM_C128", "approaches":1,
         "mechanism":"NEON NTT len >= 8 exact signed Montgomery and Barrett; inline scalar tails",
         "send_message":"unavailable in this session; commentary checkpoints"})
elif action == "setup":
    if not (L/"frozen.tar").exists():
        native(["git", "-C", R, "archive", "--format=tar", "--output="+str(L/"frozen.tar"), HEAD], "archive")
    for side in ("installed", "candidate"):
        root = L/side/"project"
        root.mkdir(parents=True, exist_ok=True)
        with tarfile.open(L/"frozen.tar") as t:
            members = [m for m in t.getmembers() if not (m.issym() and m.linkname.startswith("/"))]
            t.extractall(root, members=members, filter="data")
    root = L/"candidate/project"
    ref = root/"vendor/ngcc/kem-08/Implementations/Reference_Implementation/BW_KEM_C128"
    shutil.copy2(ref/"ntt.c", root/"vendor/ngcc-opt-aarch64/kem-08/glue/BW_KEM_C128/ntt.c")
    prior = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/greatwall128f-breadth-r02")
    shutil.copytree(prior/"timing-source", L/"timing-source", dirs_exist_ok=True)
    shutil.copy2(prior/"timing-runner", L/"timing-runner")
    shutil.copy2(root/"vendor/ngcc/api/ngcc_kat.c", L/"ngcc_kat.c")
    save(L/"selection.json", {"head": HEAD, "parameter": "BW_KEM_C128",
         "source": str(ref/"ntt.c"), "mechanism": "NEON exact Montgomery/Barrett butterflies for len >= 8; inline scalar tails",
         "approaches": 1, "send_message": "Tool unavailable; commentary and checkpoint artifacts used"})
elif action in ("build", "build-candidate"):
    if action == "build-candidate":
        for name in ("kem-08.build.json", "kem-08.build.log"):
            shutil.copy2(L/"candidate/build"/name, L/"candidate/build"/(name+".failed-first"))
    for side in (("installed", "candidate") if action == "build" else ("candidate",)):
        root = L/side/"project"
        sys.path.insert(0, str(root/"tools"))
        import arm_optimization as arm
        arm.ROOT = root
        arm.SOURCE = root/"vendor/ngcc"
        arm.OPT = root/"vendor/ngcc-opt-aarch64"
        t = time.monotonic()
        receipt = arm.build("kem-08", ["BW_KEM_C128"], L/side/"work", L/side/"build", jobs=1)
        save(L/side/"build.exit.json", {"exit": receipt["build_exit"], "seconds": time.monotonic()-t})
        shutil.copy2(L/side/"work/kem-08/assembly.mk", L/side/"expanded-mapping.mk")
        print(side, sha(lib(side)), flush=True)
elif action == "compile":
    ref = L/"candidate/project/vendor/ngcc/kem-08/Implementations/Reference_Implementation/BW_KEM_C128"
    flags = ["-O2", "-std=gnu11", "-fwrapv", "-fno-strict-aliasing", "-DBWKEM128_INTERNAL_COMPAT", "-I"+str(ref)]
    api = L/"installed/project/vendor/ngcc/api"
    native(["clang", "-O2", "-std=gnu11", "-I"+str(api), L/"ngcc_kat.c", api/"drng.c", "-o", L/"kat"], "compile-kat")
    native(["clang", "-O2", "-std=gnu11", "-I"+str(api), L/"api.c", "-o", L/"api"], "compile-api")
    for suffix, extra in (("", []), ("-san", ["-fsanitize=address,undefined", "-fno-sanitize-recover=all"])):
        native(["clang", *flags, *extra, L/"oracle.c", "-o", L/("oracle"+suffix)], "compile-oracle"+suffix)
elif action in ("correctness", "correctness-rest"):
    if action == "correctness":
        native([L/"oracle"], "oracle")
        native([L/"oracle-san"], "oracle-san")
        native([L/"api", lib("installed"), lib("candidate")], "api")
    else:
        api = L/"installed/project/vendor/ngcc/api"
        native(["clang", "-O2", "-std=gnu11", "-I"+str(api), L/"api.c", "-o", L/"api-r1"], "compile-api-r1")
        native([L/"api-r1", lib("installed"), lib("candidate")], "api-r1")
    for side in ("installed", "candidate"):
        folder = L/("kat-"+side)
        folder.mkdir()
        native([L/"kat", "--out-dir", folder, "--count", 100, "--timeout", 0, lib(side)], "kat-"+side, (0,2))
    a = next((L/"kat-installed").glob("KAT_KEM*"))
    b = L/"kat-candidate"/a.name
    assert a.read_bytes() == b.read_bytes()
    save(L/"correctness.json", {"complete_generated_kat_records":100, "exact_file_parity":True,
         "installed_sha256":sha(a), "candidate_sha256":sha(b), "official_vectors":"not supplied; inspect NOKAT",
         "api": "see api.stdout", "oracle":"see oracle.stdout and oracle-san.stdout"})
elif action == "smoke" or action.startswith("formal"):
    batches = [0] if action == "smoke" else [int(action.split("-")[1])]
    count = 5 if action == "smoke" else 30
    for batch in batches:
        checks = []
        for side in (("installed","candidate") if batch % 2 == 0 else ("candidate","installed")):
            tag = f"{'smoke' if count == 5 else 'formal'}-{side}-{batch}"
            native([L/"timing-runner", "speed-cpu", lib(side), count, L/(tag+".json"), 56], tag)
            d = json.loads((L/(tag+".json")).read_text())
            checks.append(d["public_case_fnv1a64"])
        assert checks[0] == checks[1]
elif action == "abi":
    for side in ("installed", "candidate"):
        native(["nm", "-gU", lib(side)], "exports-"+side)
        native(["nm", "-u", lib(side)], "undefined-"+side)
        native(["otool", "-L", lib(side)], "dependencies-"+side)
elif action == "oracle-extended":
    ref = L/"candidate/project/vendor/ngcc/kem-08/Implementations/Reference_Implementation/BW_KEM_C128"
    flags = ["-O2", "-std=gnu11", "-fwrapv", "-fno-strict-aliasing", "-DBWKEM128_INTERNAL_COMPAT", "-I"+str(ref)]
    for suffix, extra in (("", []), ("-san", ["-fsanitize=address,undefined", "-fno-sanitize-recover=all"])):
        native(["clang", *flags, *extra, L/"oracle.c", "-o", L/("oracle-extended"+suffix)], "compile-oracle-extended"+suffix)
        native([L/("oracle-extended"+suffix)], "oracle-extended"+suffix)
elif action == "deps":
    import shlex
    for side in ("installed", "candidate"):
        log = (L/side/"build/kem-08.build.log").read_text().splitlines()
        for i, line in enumerate(line for line in log if line.startswith("clang ") and " -c " in line):
            argv = shlex.split(line)
            out = argv.index("-o")
            del argv[out:out+2]
            argv[argv.index("-c")] = "-M"
            native(argv, f"source-deps-{side}-{i}", cwd=L/side/"work/kem-08")
elif action == "identity":
    native(["clang", "--version"], "compiler-identity")
    native(["otool", "-L", L/"timing-runner"], "runner-dependencies")
    native(["sysctl", "-a"], "host-identity")
    native(["git", "-C", R, "rev-parse", HEAD+"^{tree}"], "frozen-tree")
elif action in ("audit-build", "audit-candidate"):
    audit_index = len(list(L.glob("audit-probe-*.command.json")))
    audit_side = ""
    def audited_output(argv, **kw):
        global audit_index
        name=f"audit-probe-{audit_side}-{audit_index}"
        audit_index+=1
        save(L/(name+".command.json"), {"argv":list(map(str,argv)),"cwd":str(kw.get("cwd",L))})
        t=time.monotonic()
        kw.pop("stderr",None)
        with (L/(name+".stderr")).open("xb") as err:
            p=budget.run(argv,stdout=subprocess.PIPE,stderr=err,**kw)
        data=p.stdout.encode() if isinstance(p.stdout,str) else p.stdout
        (L/(name+".stdout")).write_bytes(data)
        save(L/(name+".exit.json"),{"exit":p.returncode,"seconds":time.monotonic()-t})
        p.check_returncode()
        return p.stdout
    subprocess.check_output=audited_output
    for side in (("installed","candidate") if action=="audit-build" else ("candidate",)):
        audit_side=side
        root=L/side/"project"
        sys.path.insert(0,str(root/"tools"))
        import arm_optimization as arm
        arm.ROOT=root;arm.SOURCE=root/"vendor/ngcc";arm.OPT=root/"vendor/ngcc-opt-aarch64"
        t=time.monotonic()
        receipt=arm.build("kem-08",["BW_KEM_C128"],L/side/"work",L/side/"audit-build",jobs=1)
        save(L/side/"audit-build/build.exit.json",{"exit":receipt["build_exit"],"seconds":time.monotonic()-t})
        audited=L/side/"audit-build/modules/kem-08/lib/libBW_KEM_C128.so"
        save(L/side/"audit-build/hash-comparison.json",{"measured_sha256":sha(lib(side)),"audit_sha256":sha(audited),
             "identical":sha(audited)==sha(lib(side))})
        print(side,"audited ordinary build hash",sha(audited),flush=True)
elif action == "audit-compare":
    for side in ("installed","candidate"):
        native(["cmp","-l",lib(side),L/side/"audit-build/modules/kem-08/lib/libBW_KEM_C128.so"],"audit-cmp-"+side,(0,1))
        native(["otool","-l",lib(side)],"load-commands-"+side)
        native(["otool","-l",L/side/"audit-build/modules/kem-08/lib/libBW_KEM_C128.so"],"audit-load-commands-"+side)
elif action == "audit-log-diff":
    native(["diff","-u",L/"installed/build/kem-08.build.log",L/"installed/audit-build/kem-08.build.log"],"audit-log-diff",(0,1))
    native(["nm","-gU",L/"installed/audit-build/modules/kem-08/lib/libBW_KEM_C128.so"],"audit-exports-installed")
elif action == "verify":
    native(["/opt/homebrew/bin/python3.12", "-B", L/"verify.py"], "verify")
elif action.startswith("finalize"):
    native(["/opt/homebrew/bin/python3.12", "-B", L/"finalize.py"], action)
