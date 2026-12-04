#!/usr/bin/env python3
"""Kernel and public-API differential tests against immutable reference bytes."""
import argparse
import ctypes as C
import hashlib
import json
import random
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
IDENTITY = Path(__file__).resolve().parents[1].name
BASE = Path("/Users/bytedance/Library/Caches/pqforge/bundled-delivery-verification-20261202/modules")
U64 = C.c_uint64
BYTE = C.c_ubyte
PTR = C.c_void_p


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def bind(library, symbol, args, restype=None):
    fn = getattr(library, symbol)
    fn.argtypes = args
    fn.restype = restype
    return fn


def reference_kernel(parameter, output):
    source_root = ROOT / "vendor/ngcc" / IDENTITY
    filename = f"CryptHash_{parameter}.c" if IDENTITY == "hash-06" else (
        "axis_core.c" if IDENTITY == "hash-02" else "CryptHash_AlgorithmInstance.c")
    paths = list(source_root.rglob(f"{parameter}/{filename}"))
    source = next((p for p in paths if "Dragon-x86" in str(p)), paths[0])
    wrapper = output / f"{parameter}-reference.c"
    text = f'#include "{source}"\n'
    if IDENTITY == "hash-04":
        typ = "u128" if parameter.endswith("512") else "u256"
        text += f"void reference_kernel({typ} *r, const {typ} *a, const {typ} *b) {{ mulmod(r,a,b); }}\n"
    elif IDENTITY == "hash-02":
        text += "void reference_kernel(axis_soa_state_t *s, const uint32_t *m) { axis_soa_step_default_block32_register_seqs(s,m); }\n"
    elif IDENTITY == "hash-06":
        constants = "PI" if parameter.endswith("512") else "E_CONST"
        text += f"""void reference_kernel(const uint64_t *k, const uint64_t *cnt,
            const uint64_t *a, const uint64_t *b, uint64_t *c, uint64_t *d) {{
            octarx_encrypt(a,k,cnt,c); octarx_encrypt(b,k,cnt,d); }}
            const uint64_t *reference_constants(void) {{ return {constants}; }}
        """
    wrapper.write_text(text)
    lib = wrapper.with_suffix(".dylib")
    command = ["clang", "-O2", "-fPIC", "-dynamiclib", "-fwrapv", "-fno-strict-aliasing",
               "-I"+str(source.parent), str(wrapper), "-o", str(lib)]
    subprocess.run(command, check=True, capture_output=True)
    return C.CDLL(str(lib)), {"source_sha256": sha(source), "wrapper_sha256": sha(wrapper),
                            "library_sha256": sha(lib), "command": command}


def kernels(parameter, baseline, optimized, output, rng):
    receipt = {}
    cases = 0
    if IDENTITY in ("hash-01", "hash-07"):
        symbol = "afs_lmds1600_s6" if IDENTITY == "hash-01" else "permutation"
        args = [PTR,C.c_uint] if IDENTITY == "hash-01" else [PTR]
        b = bind(baseline,symbol,args)
        o = bind(optimized,symbol,args)
        for i in range(512):
            words = [rng.getrandbits(64) for _ in range(25)]
            if i < 25:
                words = [int(k==i) for k in range(25)]
            a,z = (U64*25)(*words),(U64*25)(*words)
            extra = [i%48] if IDENTITY == "hash-01" else []
            b(a,*extra)
            o(z,*extra)
            assert bytes(a)==bytes(z), (parameter,"permutation",i)
            cases += 1
        if IDENTITY == "hash-01":
            b = bind(baseline,"afs64_t5_k2",[U64,C.c_uint32],U64)
            o = bind(optimized,"afs64_t5_k2",[U64,C.c_uint32],U64)
            for i in range(4096):
                x,c = rng.getrandbits(64),rng.getrandbits(32)
                assert b(x,c)==o(x,c),("sbox",i)
                cases += 1
        else:
            cases += dragon_modes(parameter, baseline, optimized, rng)
    else:
        reference,receipt = reference_kernel(parameter,output)
        if IDENTITY == "hash-04":
            n = 2 if parameter.endswith("512") else 4
            modulus = (1<<(64*n))-(15449 if n==2 else 36113)
            b = bind(reference,"reference_kernel",[PTR,PTR,PTR])
            o = bind(optimized,"pqf_champ_mul"+parameter.split("-")[-1],[PTR,PTR,PTR])
            special = [0,1,2,modulus-1,modulus-2,(1<<64)-1,1<<64]
            values = [(x,y) for x in special for y in special]
            values += [(rng.randrange(modulus),rng.randrange(modulus)) for _ in range(4096)]
            def limbs(value):
                return (U64*n)(*[(value>>(64*i))&((1<<64)-1) for i in range(n)])
            for i,(x,y) in enumerate(values):
                a,c = limbs(x),limbs(y)
                r,z = (U64*n)(),(U64*n)()
                b(r,a,c)
                o(z,a,c)
                expected = limbs(x*y%modulus)
                assert bytes(r)==bytes(z)==bytes(expected),("mulmod",parameter,i)
                o(a,a,c)
                assert bytes(a)==bytes(expected),("mulmod_alias",i)
                cases += 2
        elif IDENTITY == "hash-02":
            b = bind(reference,"reference_kernel",[PTR,PTR])
            o = bind(optimized,"pqf_axis_block32",[PTR,PTR])
            for i in range(1024):
                words = [rng.getrandbits(64) for _ in range(24)]
                a,z = (U64*24)(*words),(U64*24)(*words)
                m = (C.c_uint32*8)(*[rng.getrandbits(32) for _ in range(8)])
                b(a,m)
                o(z,m)
                assert bytes(a)==bytes(z),("tapes",parameter,i)
                cases += 1
        else:
            n = 4 if parameter.endswith("512") else 8
            b = bind(reference,"reference_kernel",[PTR]*6)
            o = bind(optimized,f"pqf_octarx_pair{n}",[PTR]*7)
            constants = bind(reference,"reference_constants",[],PTR)()
            for i in range(512):
                key = (U64*(16+n))(*[rng.getrandbits(64) for _ in range(16+n)])
                cnt = (U64*2)(rng.getrandbits(64),rng.getrandbits(64))
                a,c = [(U64*n)(*[rng.getrandbits(64) for _ in range(n)]) for _ in range(2)]
                r,s,z,w = [(U64*n)() for _ in range(4)]
                b(key,cnt,a,c,r,s)
                o(key,cnt,a,c,z,w,constants)
                assert bytes(r)==bytes(z) and bytes(s)==bytes(w),("octarx",parameter,i)
                o(key,cnt,a,c,a,c,constants)
                assert bytes(r)==bytes(a) and bytes(s)==bytes(c),("octarx_alias",i)
                cases += 2
    return {"cases":cases,**receipt}

def dragon_modes(parameter, baseline, optimized, rng):
    """Exercise both fused entry points independently of padding and IV setup."""
    permute = bind(baseline, "permutation", [PTR])
    absorb = bind(optimized, "pqf_dragon_blocks", [PTR, PTR, U64, U64])
    squeeze = bind(optimized, "pqf_dragon_squeeze", [PTR, PTR, U64, U64, U64])
    cases = 0

    def lane(j):
        return (j % 5) * 5 + j // 5

    def forward(state, capacity):
        saved = [state[lane(j)] for j in range(capacity)]
        permute(state)
        for j, value in enumerate(saved):
            state[lane(j)] ^= value

    for capacity, width in ((9, 20), (13, 18), (17, 16)):
        rate = (25 - capacity) * 8
        absorb(None, None, 0, capacity)
        squeeze(None, None, 0, capacity, width)
        cases += 2
        for count in (0, 1, 2, 3, 17):
            for offset in (0, 1, 7):
                words = [rng.getrandbits(64) for _ in range(25)]
                a, z = (U64 * 25)(*words), (U64 * 25)(*words)
                payload = bytes(rng.getrandbits(8) for _ in range(rate * count))
                inp = (BYTE * (len(payload) + offset + 1))()
                C.memmove(C.addressof(inp) + offset, payload, len(payload))
                for block in range(count):
                    for i in range(25 - capacity):
                        word = payload[block * rate + i * 8:block * rate + i * 8 + 8]
                        a[lane(24 - i)] ^= int.from_bytes(word, "big")
                    forward(a, capacity)
                absorb(z, C.addressof(inp) + offset, count, capacity)
                assert bytes(a) == bytes(z), (parameter, "fused_absorb", capacity, count, offset)
                cases += 1

                a, z = (U64 * 25)(*words), (U64 * 25)(*words)
                for _ in range(count):
                    forward(a, capacity)
                absorb(z, None, count, capacity)
                assert bytes(a) == bytes(z), (parameter, "fused_forward", capacity, count)
                cases += 1

                a, z = (U64 * 25)(*words), (U64 * 25)(*words)
                expected = bytearray()
                for block in range(count):
                    for j in reversed(range(width)):
                        expected.extend(int(a[lane(j)]).to_bytes(8, "big"))
                    if block + 1 < count:
                        forward(a, capacity)
                out = (BYTE * (len(expected) + offset + 16))()
                C.memset(out, 0xa5, C.sizeof(out))
                squeeze(z, C.addressof(out) + offset, count, capacity, width)
                assert bytes(a) == bytes(z), (parameter, "fused_squeeze_state", capacity, count)
                assert bytes(out)[offset:offset + len(expected)] == expected, (
                    parameter, "fused_squeeze_bytes", capacity, count, offset)
                assert bytes(out)[:offset] == b"\xa5" * offset
                assert bytes(out)[offset + len(expected):] == b"\xa5" * 16
                cases += 1
    return cases


def dragon_variable_output(parameter, baseline, optimized, rng):
    if "XOF" not in parameter:
        return {"cases": 0}
    level = int(parameter.split("-")[-1])
    width = {256: 1280, 384: 1152, 512: 1024}[level]
    rate = {256: 1024, 384: 768, 512: 512}[level]
    b = bind(baseline, "CryptHash", [C.c_int, PTR, U64, PTR], C.c_int)
    o = bind(optimized, "CryptHash", [C.c_int, PTR, U64, PTR], C.c_int)
    outputs = sorted(set([-1] + list(range(66)) + [
        127, 128, 129, 255, 256, 257,
        width - 1, width, width + 1, 2 * width - 1, 2 * width,
        2 * width + 1, 3 * width - 1, 3 * width, 3 * width + 1,
        4 * width + 7]))
    lengths = (0, 7, 8, rate - 1, rate, rate + 1, 2 * rate - 1, 2 * rate + 1)
    cases = 0
    for length in lengths:
        payload = bytes(rng.getrandbits(8) for _ in range((length + 7) // 8 + 1))
        for requested in outputs:
            size = (max(requested, 0) + 7) // 8
            inp = (BYTE * (len(payload) + 1))()
            C.memmove(C.addressof(inp) + 1, payload, len(payload))
            for delta in (None, 0, 1, 8):
                if delta is None:
                    a, z = (BYTE * (size + 32))(), (BYTE * (size + 32))()
                    C.memset(a, 0xa5, C.sizeof(a))
                    C.memset(z, 0xa5, C.sizeof(z))
                    input_a = input_z = C.addressof(inp) + 1
                    output_a, output_z = C.addressof(a) + 16, C.addressof(z) + 16
                else:
                    total = max(len(payload), size + delta) + 32
                    a, z = (BYTE * total)(), (BYTE * total)()
                    C.memset(a, 0xa5, total)
                    C.memset(z, 0xa5, total)
                    C.memmove(a, payload, len(payload))
                    C.memmove(z, payload, len(payload))
                    input_a, input_z = C.addressof(a), C.addressof(z)
                    output_a, output_z = input_a + delta, input_z + delta
                ra = b(requested, input_a, length, output_a)
                rz = o(requested, input_z, length, output_z)
                assert ra == rz and bytes(a) == bytes(z), (
                    parameter, "variable_XOF", length, requested, delta)
                if delta is None:
                    assert bytes(z)[:16] == b"\xa5" * 16 and bytes(z)[-16:] == b"\xa5" * 16
                    if requested > 0 and requested % 8:
                        assert z[16 + size - 1] & ((1 << (8 - requested % 8)) - 1) == 0
                cases += 1
    return {"cases": cases, "input_lengths": lengths, "output_lengths": outputs}


def public_api(parameter, baseline, optimized, rng):
    bits = int(parameter.split("-")[-1])
    if "XOF" in parameter:
        bits = {256:1280,384:1152,512:1024}[bits]
    b = bind(baseline,"CryptHash",[C.c_int,PTR,U64,PTR],C.c_int)
    o = bind(optimized,"CryptHash",[C.c_int,PTR,U64,PTR],C.c_int)
    lengths = sorted(set(list(range(66)) + [n+d for n in range(64,4097,64) for d in (-1,0,1)] + [
        95,96,97,127,128,129,191,192,193,255,256,257,383,384,385,
        447,448,449,511,512,513,639,640,641,767,768,769,
        895,896,897,1023,1024,1025,1279,1280,1281,1535,1536,1537,
        1599,1600,1601,2047,2048,2049,4095,4096,4097]))
    cases,alias_unsupported = 0,0
    transcript = hashlib.sha256()
    for length in lengths:
        payload = bytes(rng.getrandbits(8) for _ in range((length+7)//8+1))
        for offset in (0,1,7):
            inp = (BYTE*(len(payload)+offset))()
            C.memmove(C.addressof(inp)+offset,payload,len(payload))
            a,z = (BYTE*(bits//8+32))(),(BYTE*(bits//8+32))()
            C.memset(a,0xa5,C.sizeof(a))
            C.memset(z,0xa5,C.sizeof(z))
            ra = b(bits,C.addressof(inp)+offset,length,C.addressof(a)+16)
            rz = o(bits,C.addressof(inp)+offset,length,C.addressof(z)+16)
            assert ra==rz and bytes(a)==bytes(z),("API",parameter,length,offset)
            assert bytes(a)[:16]==b"\xa5"*16 and bytes(a)[-16:]==b"\xa5"*16,("canary",length)
            expected = bytes(a)[16:-16]
            transcript.update(expected)
            cases += 1
            for delta in (0,1,8):
                size = max(len(payload),bits//8+delta)+32
                aa,zz = (BYTE*size)(),(BYTE*size)()
                C.memmove(aa,payload,len(payload))
                C.memmove(zz,payload,len(payload))
                raa = b(bits,aa,length,C.addressof(aa)+delta)
                rzz = o(bits,zz,length,C.addressof(zz)+delta)
                outa = bytes(aa)[delta:delta+bits//8]
                outz = bytes(zz)[delta:delta+bits//8]
                assert raa==rzz and outa==outz,("API_alias",parameter,length,delta)
                alias_unsupported += outa!=expected
                cases += 1
    return {"cases":cases,"lengths":lengths,"digest_transcript_sha256":transcript.hexdigest(),
            "alias_reference_not_equal_to_nonalias_cases":alias_unsupported,
            "alias_contract":"Compare reference overlap behavior; equality with nonoverlap is recorded separately."}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--build-report",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--baseline-root",type=Path,default=BASE,
                   help="Directory containing immutable reference hash-07/lib modules")
    args = p.parse_args()
    args.output.mkdir(parents=True,exist_ok=False)
    report = json.loads(args.build_report.read_text())
    assert report["id"]==IDENTITY and report["build_exit"]==0
    records = []
    for module in report["modules"]:
        parameter = module["parameter"]
        optpath = args.build_report.parent / "modules" / module["path"]
        basepath = args.baseline_root / module["path"]
        assert sha(optpath)==module["sha256"]
        baseline,optimized = C.CDLL(str(basepath)),C.CDLL(str(optpath))
        rng = random.Random(0xE411+int(IDENTITY[-2:]))
        row = {"parameter":parameter,"baseline_sha256":sha(basepath),"optimized_sha256":sha(optpath)}
        row["kernel"] = kernels(parameter,baseline,optimized,args.output,rng)
        print(parameter,"kernel PASS",row["kernel"]["cases"],flush=True)
        row["differential"] = public_api(parameter,baseline,optimized,rng)
        if IDENTITY == "hash-07":
            row["variable_output"] = dragon_variable_output(parameter, baseline, optimized, rng)
        row["status"] = "pass"
        records.append(row)
        print(parameter,"API PASS",row["differential"]["cases"],flush=True)
    result = {"id":IDENTITY,"status":"pass","build_report_sha256":sha(args.build_report),
              "test_script_sha256":sha(__file__),"results":records}
    (args.output/"verification.json").write_text(json.dumps(result,indent=2)+"\n")


if __name__=="__main__":
    main()
