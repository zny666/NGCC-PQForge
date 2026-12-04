"""Release-gated complete hash, primitive, alignment, and guard differential tests."""
import argparse
import ctypes as C
import hashlib
import json
import os
from pathlib import Path
import random
import subprocess

ROOT = Path("/Users/bytedance/dev/PQForge")
CACHE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/hash-batch-b")
BASELINE = Path("/Users/bytedance/Library/Caches/pqforge/bundled-delivery-verification-20261202/modules")
OWN = ("hash-08", "hash-16", "hash-17", "hash-19", "hash-20")
U8 = C.c_ubyte


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def bind(lib, name, args):
    fn = getattr(lib, name)
    fn.argtypes = args
    fn.restype = C.c_int if name == "CryptHash" else None
    return fn


def guarded(data, offset):
    buf = (U8 * (len(data) + offset + 64))(*([0xA5] * (len(data) + offset + 64)))
    C.memmove(C.addressof(buf) + 32 + offset, data, len(data))
    return buf, C.c_void_p(C.addressof(buf) + 32 + offset)


def check_guard(buf, offset, size):
    raw = bytes(buf)
    assert raw[:32+offset] == b"\xa5" * (32+offset), "leading output guard"
    assert raw[32+offset+size:] == b"\xa5" * 32, "trailing output guard"
    return raw[32+offset:32+offset+size]


def run(identity, label, module, output):
    rng = random.Random(0x4841534842)
    baseline = BASELINE / identity / "lib" / f"lib{label}.so"
    reference, optimized = C.CDLL(str(baseline)), C.CDLL(str(module))
    args = [C.c_int, C.c_void_p, C.c_ulonglong, C.c_void_p]
    functions = [bind(lib, "CryptHash", args) for lib in (reference, optimized)]
    # Registered output width; MoFang XOF labels retain their source header width.
    numbers = [int(s) for s in label.split("-") if s.isdigit()]
    digest_bits = numbers[-1]
    rate = {"Duet-512":48,"Duet-768":136,"Duet-1024":96}[label] if identity == "hash-08" else (
        digest_bits//8 if identity == "hash-16" else (
        {512:120,768:88,1024:56}[digest_bits] if identity == "hash-17" else (
        144 if identity == "hash-19" else (
        160 if numbers[0] == 384 else 128 if numbers[0] == 512 else
        152 if numbers[0] == 768 else 120))))
    lengths = set(range(0,33))
    for boundary in (rate,2*rate,3*rate,4096):
        lengths.update(range(boundary*8-9,boundary*8+10))
    lengths.update((56*8,127*8,255*8,1024*8))
    records = []
    hash_overlap_checks = 0
    output_widths = [digest_bits]
    if identity == "hash-08" or (identity == "hash-19" and "XOF" in label):
        output_widths += [1,7,8,255,256,257,511,512,513,767,768,769,
                          1024,1535,1536,1537,2048]
    elif "XOF" in label:
        output_widths += [8,256,1024,2048]
    for bits in sorted(lengths):
        data = bytes(rng.getrandbits(8) for _ in range((bits+7)//8))
        for offset in (0,1,7,15):
            input_buf, ptr = guarded(data, offset)
            before = bytes(input_buf)
            for outbits in output_widths:
                size = (outbits+7)//8
                results = []
                for fn in functions:
                    out, outptr = guarded(b"\x6d"*size, offset)
                    rc = fn(outbits, ptr, bits, outptr)
                    results.append((rc, check_guard(out,offset,size)))
                assert results[0] == results[1], (identity,label,bits,outbits,offset)
                assert bytes(input_buf) == before, "input modified"
                records.append(hashlib.sha256(results[1][1]).hexdigest())
                if identity == "hash-19" and offset == 0:
                    # Hash-level input is fully copied before any digest write.
                    for delta in (-7, 0, 7):
                        msg_start = 32 + max(0, -delta)
                        out_start = msg_start + delta
                        end = max(msg_start + len(data), out_start + size)
                        for fn in functions:
                            overlap = (U8 * (end + 32))(*([0xA5] * (end + 32)))
                            address = C.addressof(overlap)
                            C.memmove(address + msg_start, data, len(data))
                            wanted = bytearray(bytes(overlap))
                            wanted[out_start:out_start+size] = results[0][1]
                            rc = fn(outbits, C.c_void_p(address + msg_start), bits,
                                    C.c_void_p(address + out_start))
                            assert (rc, bytes(overlap)) == (results[0][0], bytes(wanted)), (
                                label, bits, outbits, delta, "hash overlap/guard")
                            hash_overlap_checks += 1
    # Primitive reference includes original source, never modifies the baseline.
    primitive_source = CACHE / "reference" / identity / f"{label}.c"
    scalar = output / "scalar.dylib"
    command = ["clang","-O2","-fPIC","-fwrapv","-fno-strict-aliasing",
               "-dynamiclib",str(primitive_source),"-o",str(scalar)]
    with (output/"scalar.build.log").open("w") as log:
        subprocess.run(command,check=True,stdout=log,stderr=subprocess.STDOUT)
    lib = C.CDLL(str(scalar))
    lib.pqf_reference_constants.restype = C.c_void_p
    constants = lib.pqf_reference_constants()
    reference_core = (bind(lib,"pqf_reference_core",[C.c_void_p,C.c_uint])
                      if identity != "hash-19" else None)
    primitive_checks = 0
    if identity in ("hash-08","hash-16","hash-17","hash-20"):
        size = 120 if label == "Duet-512" else 240 if identity == "hash-08" else (
            96 if label == "LLH-256" else 192 if label == "LLH-512" else
            384 if identity == "hash-16" else 192 if identity == "hash-17" else 256)
        for offset in range(16):
            for trial in range(12):
                data = bytes(rng.getrandbits(8) for _ in range(size))
                controls = (1,2) if identity == "hash-08" else (
                    (0,1) if identity == "hash-17" else (0,1,4,9,20,24) if identity == "hash-20" else (0,))
                for control in controls:
                    expected, ep = guarded(data,offset)
                    actual, ap = guarded(data,offset)
                    reference_core(ep,control)
                    if identity == "hash-08":
                        width = 960 if label == "Duet-512" else 1920
                        rounds = 12 if width == 960 else 18
                        fn = bind(optimized,f"pqf_duet{width}",[C.c_void_p,C.c_void_p,C.c_uint])
                        fn(ap,constants+(rounds*8 if control==2 else 0),rounds)
                    elif identity == "hash-16":
                        width=digest_bits//8
                        bind(optimized,f"pqf_llh{width}",[C.c_void_p,C.c_void_p,C.c_uint])(
                            ap,constants,8+(width//32)*8)
                    elif identity == "hash-17":
                        bind(optimized,"pqf_mcube_inverse" if control else "pqf_mcube_forward",
                             [C.c_void_p,C.c_int])(ap,9)
                    else:
                        bind(optimized,"pqf_mozi",[C.c_void_p,C.c_int,C.c_void_p])(ap,control,constants)
                    ebytes=check_guard(expected,offset,size)
                    abytes=check_guard(actual,offset,size)
                    if label == "LLH-768":
                        # Struct padding is not part of the mathematical word.
                        ebytes=b"".join(ebytes[i:i+4]+ebytes[i+8:i+16] for i in range(0,size,16))
                        abytes=b"".join(abytes[i:i+4]+abytes[i+8:i+16] for i in range(0,size,16))
                    assert abytes == ebytes,(label,control,offset,trial,"primitive")
                    primitive_checks += 1
    else:
        # DM and paired DBL feedforward, including output/input aliasing.
        dbl = numbers[0] in (768,1024)
        ref = bind(lib,"pqf_reference_mofang",[C.c_void_p]*5)
        opt = bind(optimized,"pqf_mofang_dbl" if dbl else "pqf_mofang_dm",
                   [C.c_void_p]*6 if dbl else [C.c_void_p]*3)
        for offset in range(16):
            for trial in range(24):
                data=[bytes(rng.getrandbits(8) for _ in range(n)) for n in (72,72,144)]
                for alias in (False,True):
                    buffers=[guarded(d,offset) for d in data]
                    expected=[guarded(d,offset) for d in data]
                    outs=[guarded(b"\0"*72,offset) for _ in range(2)]
                    eouts=[guarded(b"\0"*72,offset) for _ in range(2)]
                    if dbl:
                        optrs=[buffers[i][1] if alias else outs[i][1] for i in range(2)]
                        ref(*[x[1] for x in expected],*[x[1] for x in eouts])
                        opt(*[x[1] for x in buffers],*optrs,constants)
                        got=buffers[:2] if alias else outs
                        want=eouts
                    else:
                        ref(expected[0][1],expected[2][1],None,None,None)
                        opt(buffers[0][1],buffers[2][1],constants)
                        got,want=buffers[:1],expected[:1]
                    for a,b in zip(got,want):
                        assert check_guard(a[0],offset,72)==check_guard(b[0],offset,72),(label,alias,trial)
                    assert check_guard(buffers[2][0],offset,144) == data[2], "message key modified"
                    if dbl and not alias:
                        for i in range(2):
                            assert check_guard(buffers[i][0],offset,72) == data[i], "DBL input modified"
                    primitive_checks+=1
    receipt={"status":"pass","id":identity,"parameter":label,
             "hash_checks":len(records),"hash_overlap_checks":hash_overlap_checks,
             "primitive_checks":primitive_checks,
             "output_sha256":hashlib.sha256("".join(records).encode()).hexdigest(),
             "inputs_sha256":{str(p):sha(p) for p in (
                 baseline,module,primitive_source,Path(__file__),scalar)},
             "scalar_build_command":command}
    (output/"differential.json").write_text(json.dumps(receipt,indent=2)+"\n")
    return receipt


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release-tests",action="store_true")
    parser.add_argument("--id",choices=OWN,required=True)
    parser.add_argument("--parameter",required=True)
    parser.add_argument("--module",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    if not args.release_tests:
        parser.error("quiet window: parent must send RELEASE TESTS before execution")
    if not args.output.resolve().is_relative_to(CACHE):
        parser.error("all test products must stay inside hash-batch-b cache")
    os.environ["PYTHONDONTWRITEBYTECODE"]="1"
    args.output.mkdir(parents=True,exist_ok=False)
    run(args.id,args.parameter,args.module,args.output)


if __name__ == "__main__":
    main()
