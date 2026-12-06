"""Run API/core differential, register-preservation and integer-model gates."""
import argparse
import ctypes as C
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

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
probe.argtypes = [C.c_void_p] * 5
probe.restype = C.c_int
results = []
for label in ("LLH-256", "LLH-512", "LLH-768", "LLH-1024"):
    output = args.output / label
    output.mkdir()
    module = args.build / "modules/hash-16/lib" / f"lib{label}.so"
    result = test.run("hash-16", label, module, output)
    lib = C.CDLL(str(module))
    scalar = C.CDLL(str(output / "scalar.dylib"))
    scalar.pqf_reference_constants.restype = C.c_void_p
    constants = scalar.pqf_reference_constants()
    width = int(label.split("-")[1])
    state = (C.c_ubyte * 384)()
    for rounds in (1, 2, 8 + width // 256 * 8):
        assert probe(getattr(lib, f"pqf_llh{width//8}"), state,
                     C.c_void_p(constants), C.c_void_p(rounds), None) == 0
    message, digest = (C.c_ubyte * 600)(), (C.c_ubyte * 128)()
    for bits in (0, 1, 7, 448, 1024, 4097):
        assert probe(lib.CryptHash, C.c_void_p(width), message,
                     C.c_void_p(bits), digest) == 0
    result["abi_checks"] = 9
    results.append(result)
    print(label, "API/core/ABI PASS", flush=True)
(args.output / "results.json").write_text(json.dumps(
    {"status": "pass", "results": results}, indent=2) + "\n")
subprocess.run([sys.executable, str(HERE / "model.py"), "--build", str(args.build),
                "--output", str(args.output / "model.json"),
                "--abi-probe", str(args.abi_probe)], check=True)
