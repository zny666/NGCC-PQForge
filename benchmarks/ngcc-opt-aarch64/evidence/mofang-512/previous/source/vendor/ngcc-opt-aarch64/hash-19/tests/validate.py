"""MoFang differential and eight-argument ABI gates for a built module set."""
import argparse
import ctypes as C
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--build", type=Path, required=True)
parser.add_argument("--output", type=Path, required=True)
parser.add_argument("--abi-probe", type=Path, required=True)
args = parser.parse_args()
args.output.mkdir(parents=True, exist_ok=False)
spec = importlib.util.spec_from_file_location("differential", HERE.parent / "test_differential.py")
test = importlib.util.module_from_spec(spec)
spec.loader.exec_module(test)
probe = C.CDLL(str(args.abi_probe)).pqf_check_abi
probe.argtypes = [C.c_void_p] * 9
probe.restype = C.c_int
results = []
for label in ("MoFang-256", "MoFang-512", "MoFang-768", "MoFang-1024",
              "MoFang-256-XOF", "MoFang-768-XOF"):
    output = args.output / label
    output.mkdir()
    module = args.build / "modules/hash-19/lib" / f"lib{label}.so"
    result = test.run("hash-19", label, module, output)
    lib = C.CDLL(str(module))
    scalar = C.CDLL(str(output / "scalar.dylib"))
    scalar.pqf_reference_constants.restype = C.c_void_p
    constants = C.c_void_p(scalar.pqf_reference_constants())
    width = int(label.split("-")[1])
    g, h, key, out_g, out_h = [(C.c_ubyte * n)() for n in (72,72,144,72,72)]
    dbl = width in (768,1024)
    for _ in range(3):
        core = lib.pqf_mofang_dbl if dbl else lib.pqf_mofang_dm
        parameters = [g,h,key,out_g,out_h,constants] if dbl else [g,key,constants]
        assert probe(core, *(parameters + [None]*(8-len(parameters)))) == 0
    message, digest = (C.c_ubyte * 600)(), (C.c_ubyte * 256)()
    for bits in (0,1,7,448,1024,4097):
        assert probe(lib.CryptHash, C.c_void_p(width), message, C.c_void_p(bits),
                     digest,None,None,None,None) == 0
    result["abi_checks"] = 9
    results.append(result)
    print(label,"API/core/ABI PASS",flush=True)
(args.output / "results.json").write_text(json.dumps(
    {"status":"pass","results":results},indent=2)+"\n")
