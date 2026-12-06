"""Exact API replay, generated KAT, integer oracle and preserved ABI checks."""
import ctypes
import json
from pathlib import Path
import sys
from next_pair import H, C, R, PY, paths, libraries, run, save, sha

def prepare(name):
    identity, parameter, lane = paths(name)
    libs = libraries(name)
    parent = {"libraries":dict(zip(("installed","candidate"),[{"path":str(p),"sha256":sha(p)} for p in libs])),"raw_sha256":{}}
    if name == "yuanyang2048":
        text = (H / "parent_yuanyang1024.py").read_text()
        text = text.replace('str(Path(__file__).resolve().parent.parent / "breadth-r06")',repr(str(H.parent / "breadth-r06")))
        text = text.replace('HERE = Path(__file__).resolve().parent','HERE = Path(__file__).resolve().parent')
        text = text.replace("yuanyang1024-parent-review.json","yuanyang2048-parent-review.json").replace("yuanyang1024-parent-api.json","api.json")
        text = text.replace("q, psi, radix = 2147352577, 1606082042","q, psi, radix = 2147352577, 1543607367")
        text = text.replace("pow(psi, 1024, q)", "pow(psi, 2048, q)").replace("pow(psi, 2048, q) == 1","pow(psi, 4096, q) == 1")
        text = text.replace('010b','011b').replace("range(1, 1024)","range(1, 2048)").replace("yuanyang-1024/ntttable","yuanyang-2048/ntttable").replace("range(1, 11)","range(1, 12)").replace("bitreverse10","bitreverse11").replace("logn1..10","logn1..11")
        save(lane / "yuanyang2048-parent-review.json",parent)
        oracle = (C / "yuanyang1024-breadth-r08/oracle.c").read_text()
        oracle = oracle.replace("ntt1024.c","ntt2048.c").replace("yy1024","yy2048")
        oracle = oracle.replace("j < 10", "j < 11").replace("power(power(1543607367, 2), rev)","power(1543607367, rev)")
        oracle = oracle.replace("eq(power(1543607367, 2), 1606082042);","eq(power(1543607367, 4096), 1);")
        oracle = oracle.replace("eq(power(1606082042, 1024), QNTT-1);","eq(power(1543607367, 2048), QNTT-1);")
        oracle = oracle.replace("i < 1024","i < 2048").replace("n <= 512","n <= 1024")
        oracle = oracle.replace("ea[512], eb[512]","ea[1024], eb[1024]").replace("aa[2176], bb[2176]","aa[4352], bb[4352]")
        oracle = oracle.replace("logn <= 10","logn <= 11").replace("logn == 10","logn == 11")
        oracle = oracle.replace("a[1026], b[1024], c[1024], d[1024], expected[1024]","a[2050], b[2048], c[2048], d[2048], expected[2048]")
        oracle = oracle.replace("zeta^2 bitrev10","zeta bitrev11")
        include = R / "vendor/ngcc/kem-40/Implementations/Reference_Implementation/yuanyang-2048"
        asm = lane / "candidate/project/vendor/ngcc-opt-aarch64/kem-40/asm/forward2048.S"
        flags = ["-I"+str(include)]
    else:
        text = (H.parent / "breadth-r06/parent_signature_api.py").read_text()
        text = text.replace('str(Path(__file__).resolve().parent.parent / "breadth-r03")',repr(str(H.parent / "breadth-r03")))
        text = text.replace("pqf_tsuov128_dot4","pqf_tsuov512_dot4")
        text = text.replace("96, 128, 160, 256","96, 128, 160, 218, 224, 230, 240, 256")
        text = text.replace('else:\n        destination = HERE / (name + "-parent-api.json")','else:\n        destination = HERE / "api.json"')
        save(lane / "tsuov512-parent-review.json", parent)
        oracle = (C / "tsuov256-breadth-r08/oracle.c").read_text().replace("pqf_tsuov256","pqf_tsuov512")
        asm = lane / "candidate/project/vendor/ngcc-opt-aarch64/sign-31/asm/dot4_512.S"
        flags = []
    (lane / "api_check.py").write_text(text)
    (lane / "oracle.c").write_text(oracle)
    for suffix, sanitizer in (("",[]),("-sanitized",["-fsanitize=address,undefined","-fno-sanitize-recover=all"])):
        run(lane,"oracle"+suffix+"-compile",["clang","-O2","-std=gnu11",*sanitizer,*flags,lane / "oracle.c",asm,"-o",lane / ("oracle"+suffix)])
        run(lane,"oracle"+suffix,[lane / ("oracle"+suffix)])
    run(lane,"abi-compile",["clang","-dynamiclib",C / "abi8.S","-o",lane / "abi.dylib"])
    api = R / "vendor/ngcc/api"
    run(lane,"kat-compile",["clang","-O2","-std=gnu11","-I"+str(api),api / "ngcc_kat.c",api / "drng.c","-o",lane / "ngcc_kat"])
    for side, lib in zip(("installed","candidate"),libs):
        folder = lane / ("kat-"+side)
        folder.mkdir()
        run(lane,"kat-"+side,[lane / "ngcc_kat","--out-dir",folder,"--count","100","--timeout","0",lib],allowed=(0,2))
    a, b = [list((lane / ("kat-"+side)).glob("KAT_*.txt")) for side in ("installed","candidate")]
    assert len(a)==len(b)==1 and a[0].name==b[0].name and a[0].read_bytes()==b[0].read_bytes()
    assert a[0].read_text().count("Count = ")==100
    save(lane / "kat-parity.json", {"status":"PASS","records_per_side":100,"full_file_equal":True,"sha256":sha(a[0]),"official_vectors_checked":False})
    api_check(name, "candidate",False)

def api_check(name, side="candidate", bind=True):
    identity, parameter, lane = paths(name)
    parent_path = lane / (name+"-parent-review.json")
    parent = json.loads(parent_path.read_text())
    if bind:
        parent["raw_sha256"] = {str(p):sha(p) for p in lane.glob("formal-*.json") if ".command." not in p.name and ".exit." not in p.name}
        assert len(parent["raw_sha256"])==6
        save(parent_path,parent)
    lib = libraries(name)[1] if side == "candidate" else lane / side / "build/modules" / identity / "lib" / f"lib{parameter}.so"
    argv = [PY,"-B",lane / "api_check.py"]
    if name == "tsuov512": argv.append(name)
    argv += [lib,lane / ("api-"+side+("-bound" if bind else "")+".json")]
    run(lane,"api-"+side+("-bound" if bind else ""),[PY,"-B",H.parent / "run_four_native.py",*argv])
    if not (lane / ("abi-"+side+".exit.json")).exists():
        run(lane,"abi-"+side,[PY,"-B",H.parent / "run_four_native.py",PY,"-B",__file__,"abi",name,side])
    else:
        assert json.loads((lane / ("abi-"+side+".exit.json")).read_text())["exit"]==0

def abi(name, side):
    identity, parameter, lane = paths(name)
    lib = libraries(name)[1] if side == "candidate" else lane / side / "build/modules" / identity / "lib" / f"lib{parameter}.so"
    kernel = ctypes.CDLL(str(lib))
    checker = ctypes.CDLL(str(lane / "abi.dylib")).pqf_check_abi
    checker.argtypes = [ctypes.c_void_p]*9
    checker.restype = ctypes.c_int
    if name == "yuanyang2048":
        arrays = [(ctypes.c_uint32 * 1024)(*range(1024)) for _ in range(2)]
        args = [*arrays,ctypes.c_void_p(1024),ctypes.c_void_p(123456)]
        symbol = kernel.yy2048_forward4
    else:
        arrays = [(ctypes.c_uint8 * 224)(*([30]*224)) for _ in range(4)]
        output = (ctypes.c_uint32 * 4)()
        args = [*arrays,ctypes.c_void_p(224),output]
        symbol = kernel.pqf_tsuov512_dot4
    assert checker(symbol,*(args+[None]*(8-len(args))))==0
    print("PASS callee-saved GPR/SIMD registers and stack",flush=True)

if __name__ == "__main__":
    action,name,*rest = sys.argv[1:]
    if action == "prepare": prepare(name)
    elif action == "bound": api_check(name,rest[0] if rest else "candidate")
    elif action == "abi": abi(name,rest[0])
