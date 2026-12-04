"""M-Cube public API, independent round oracle, ABI and guard-page gates."""
import argparse
import ctypes as C
import hashlib
import importlib.util
import json
import mmap
from pathlib import Path
import random
import subprocess

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--build", type=Path, required=True)
parser.add_argument("--output", type=Path, required=True)
parser.add_argument("--abi-probe", type=Path, required=True)
parser.add_argument("--neon", type=Path, required=True)
args = parser.parse_args()
args.output.mkdir(parents=True, exist_ok=False)
spec = importlib.util.spec_from_file_location("differential", HERE.parent / "test_differential.py")
test = importlib.util.module_from_spec(spec)
spec.loader.exec_module(test)
reference = REPO / "vendor/ngcc/hash-17/MasterCube/Implementations/Reference_Implementation/MasterCube-512/MasterCube-512.c"
source = args.output / "round-oracle.c"
source.write_text(f'#include "{reference}"\n'
                  'void pqf_reference_rounds(void *s,int n,int inverse) {\n'
                  'if(inverse) _core_inverse(s,n); else _core(s,n);\n}\n')
oracle_path = args.output / "round-oracle.dylib"
command = ["clang", "-O2", "-fPIC", "-fwrapv", "-fno-strict-aliasing",
           "-dynamiclib", str(source), "-o", str(oracle_path)]
with (args.output / "oracle-build.log").open("w") as log:
    subprocess.run(command, stdout=log, stderr=subprocess.STDOUT, check=True)
ref = C.CDLL(str(oracle_path)).pqf_reference_rounds
ref.argtypes = [C.c_void_p, C.c_int, C.c_int]
ref.restype = None
probe = C.CDLL(str(args.abi_probe)).pqf_check_abi
probe.argtypes = [C.c_void_p] * 9
probe.restype = C.c_int
libc = C.CDLL(None)
libc.mprotect.argtypes = [C.c_void_p, C.c_size_t, C.c_int]
libc.mprotect.restype = C.c_int


def page_case(fn, rounds, inverse, end):
    pages = mmap.mmap(-1, 3*mmap.PAGESIZE, prot=mmap.PROT_READ | mmap.PROT_WRITE)
    view = (C.c_ubyte * (3*mmap.PAGESIZE)).from_buffer(pages)
    address = C.addressof(view)
    assert libc.mprotect(address, mmap.PAGESIZE, 0) == 0
    assert libc.mprotect(address+2*mmap.PAGESIZE, mmap.PAGESIZE, 0) == 0
    ptr = address + (2*mmap.PAGESIZE-192 if end else mmap.PAGESIZE)
    data = bytes((i*17+rounds) & 255 for i in range(192))
    expected, ep = test.guarded(data, 0)
    ref(ep, rounds, inverse)
    C.memmove(ptr, data, 192)
    fn(ptr, rounds)
    assert C.string_at(ptr, 192) == test.check_guard(expected, 0, 192)
    assert libc.mprotect(address, 3*mmap.PAGESIZE, 3) == 0
    del view
    pages.close()


def core_gate(module):
    lib = C.CDLL(str(module))
    rng = random.Random(0x4D4355424532)
    counts = {"round_checks": 0, "abi_checks": 0, "page_checks": 0}
    digest = hashlib.sha256()
    for inverse, name in enumerate(("pqf_mcube_forward", "pqf_mcube_inverse")):
        fn = getattr(lib, name)
        fn.argtypes = [C.c_void_p, C.c_int]
        fn.restype = None
        for rounds in (-1, 0, 1, 2, 3, 8, 9, 10, 17, 18, 19, 32):
            for offset in range(16):
                for trial in range(8):
                    data = bytes(rng.getrandbits(8) for _ in range(192))
                    expected, ep = test.guarded(data, offset)
                    actual, ap = test.guarded(data, offset)
                    ref(ep, rounds, inverse)
                    fn(ap, rounds)
                    got = test.check_guard(actual, offset, 192)
                    assert got == test.check_guard(expected, offset, 192), (
                        name, rounds, offset, trial)
                    digest.update(got)
                    counts["round_checks"] += 1
            state = (C.c_ubyte * 192)()
            assert probe(fn, state, C.c_void_p(rounds & 0xffffffff),
                         None, None, None, None, None, None) == 0
            counts["abi_checks"] += 1
            for end in (False, True):
                page_case(fn, rounds, inverse, end)
                counts["page_checks"] += 1
    counts["output_sha256"] = digest.hexdigest()
    counts["module_sha256"] = test.sha(module)
    return counts


results = []
for width in (512, 768, 1024):
    label = f"MasterCube-{width}"
    module = args.build / "modules/hash-17/lib" / f"lib{label}.so"
    output = args.output / label
    output.mkdir()
    result = test.run("hash-17", label, module, output)
    result["core"] = core_gate(module)
    optimized = C.CDLL(str(module))
    baseline = C.CDLL(str(test.BASELINE / "hash-17/lib" / f"lib{label}.so"))
    functions = [test.bind(lib, "CryptHash", [C.c_int, C.c_void_p, C.c_ulonglong, C.c_void_p])
                 for lib in (baseline, optimized)]
    checks = 0
    for bits in (0, 1, 7, 448, 959, 960, 961, 4097):
        data = bytes((i*19+bits) & 255 for i in range((bits+7)//8))
        for outbits in (-1, 0, 1, 7, 8, 256, 511, 512, 768, 1024, 2048):
            outputs = []
            for fn in functions:
                buf, ptr = test.guarded(b"\x6d"*256, 0)
                message, mp = test.guarded(data, 0)
                before = bytes(message)
                rc = fn(outbits, mp, bits, ptr)
                assert bytes(message) == before
                outputs.append((rc, bytes(buf)))
            assert outputs[0] == outputs[1], (label, bits, outbits, "API width")
            checks += 1
        expected = (C.c_ubyte * (width//8))()
        message, mp = test.guarded(data, 0)
        rc = functions[0](width, mp, bits, expected)
        for delta in (-17, 0, 1, 17):
            start = 64
            out = start + delta
            buf = (C.c_ubyte * (max(start+len(data), out+width//8)+32))()
            C.memset(C.addressof(buf), 0xa5, len(buf))
            C.memmove(C.addressof(buf)+start, data, len(data))
            wanted = bytearray(bytes(buf))
            wanted[out:out+width//8] = bytes(expected)
            assert functions[1](width, C.addressof(buf)+start, bits,
                                C.addressof(buf)+out) == rc
            assert bytes(buf) == bytes(wanted), (label, bits, delta, "overlap")
            checks += 1
        assert probe(optimized.CryptHash, C.c_void_p(width), mp, C.c_void_p(bits),
                     expected, None, None, None, None) == 0
    result["api_contract_checks"] = checks
    result["api_abi_checks"] = 8
    results.append(result)
    print(label, "API/full-state/ABI/guard-page PASS", flush=True)
neon = core_gate(args.neon)
(args.output / "results.json").write_text(json.dumps({
    "status": "pass", "results": results, "neon": neon,
    "oracle_source_sha256": test.sha(reference),
    "oracle_sha256": test.sha(oracle_path), "oracle_build": command,
    "validator_sha256": test.sha(Path(__file__))}, indent=2)+"\n")
print("Pure NEON full-state/ABI/guard-page PASS", flush=True)
