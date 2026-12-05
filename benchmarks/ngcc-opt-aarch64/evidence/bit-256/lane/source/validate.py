"""Independent BiT-256 integer oracle and frozen-runner secret binding."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import random
import re
import sys

L = Path(__file__).resolve().parent
sys.path.insert(0, str(L/"support/breadth-r06"))
from parent_signature_api import API, checksum

Q, N, RINV = 7681, 512, 900
SOURCE = L/"installed/project/vendor/ngcc/sign-02/Implementations/Reference_Implementation/BiT-256/ntt.c"
TABLES = {name: list(map(int, re.findall(r"\d+", re.search(
    r"static const int16_t " + name + r"\[BIT_N\] = \{(.*?)\};",
    SOURCE.read_text(), re.S).group(1)))) for name in ("M", "Mn")}
assert all(len(table) == 256 for table in TABLES.values())
assert 65536*RINV % Q == 1


def transform(vector, inverse):
    a = list(vector)
    cadence = []
    lazy = 0
    if inverse:
        t, m = 2, 256
        while m > 1:
            h = m//2
            lazy += 1
            reduce = lazy == 2 and m > 2
            for i in range(h):
                s = TABLES["Mn"][h+i]
                for j in range(2*i*t, (2*i+1)*t):
                    u, v = a[j], a[j+t]
                    a[j] = (u+v) % Q if reduce else u+v
                    a[j+t] = (u-v+2*Q)*s*RINV % Q
            assert min(a) >= 0 and max(a) < (Q if reduce else 4*Q)
            cadence.append({"m":m,"t":t,"reduce":reduce,"max":max(a)})
            lazy = 0 if reduce else lazy
            t, m = t*2, m//2
        return [x*256*RINV % Q for x in a], cadence
    t, m = N, 1
    while m < 256:
        t //= 2
        lazy += 1
        reduce = lazy == 3 or m == 128
        for i in range(m):
            s = TABLES["M"][m+i]
            for j in range(2*i*t, (2*i+1)*t):
                u, v = a[j], a[j+t]*s*RINV % Q
                a[j] = (u+v) % Q if reduce else u+v
                a[j+t] = (u-v+Q) % Q if reduce else u-v+Q
        assert min(a) >= 0 and max(a) < (Q if reduce else (lazy+1)*Q)
        cadence.append({"m":m,"t":t,"reduce":reduce,"max":max(a)})
        lazy = 0 if reduce else lazy
        m *= 2
    return a, cadence


def base(a, b):
    mul = lambda x, y: x*y*RINV % Q
    result = [0]*N
    for i in range(0, N, 4):
        z = TABLES["M"][N//4+i//4]
        for offset, twiddle in ((0,z),(2,Q-z)):
            k = i+offset
            result[k] = (mul(a[k],b[k])+mul(mul(a[k+1],b[k+1]),twiddle)) % Q
            result[k+1] = (mul(a[k],b[k+1])+mul(a[k+1],b[k])) % Q
    return result


def arithmetic(apis):
    rng = random.Random(0x424954323536)
    vectors = [[x]*N for x in (0,1,Q//2,Q-1)]
    vectors += [[0 if i%2 else Q-1 for i in range(N)]]
    vectors += [[Q-1 if i == position else 0 for i in range(N)]
                for position in (0,1,2,3,255,256,510,511)]
    vectors += [[rng.randrange(Q) for _ in range(N)] for _ in range(115)]
    checks, cadence = 0, []
    for api in apis:
        for name in ("ntt_forward","ntt_inverse","ntt_montgomery_lift"):
            fn = getattr(api.lib,name)
            fn.argtypes, fn.restype = [C.POINTER(C.c_int16)], None
        api.lib.ntt_basemul_raw.argtypes = [C.POINTER(C.c_int16)]*3
        api.lib.ntt_basemul_raw.restype = None
        for case, vector in enumerate(vectors):
            for inverse in (False,True):
                expected, stages = transform(vector,inverse)
                raw = (C.c_int16*(N+32))(*([23130]*16+vector+[23130]*16))
                getattr(api.lib,"ntt_inverse" if inverse else "ntt_forward")(
                    C.cast(C.byref(raw,32),C.POINTER(C.c_int16)))
                assert list(raw)[16:16+N] == expected
                assert list(raw)[:16] == list(raw)[16+N:] == [23130]*16
                checks += 1
                if api == apis[0]:
                    cadence.append({"case":case,"inverse":inverse,"stages":stages})
            other = [rng.randrange(Q) for _ in range(N)]
            aa, bb, rr = (C.c_int16*N)(*vector), (C.c_int16*N)(*other), (C.c_int16*N)()
            api.lib.ntt_basemul_raw(rr,aa,bb)
            assert list(rr) == base(vector,other)
            checks += 1
    return {"vectors":len(vectors),"full_transform_checks":2*len(vectors)*2,
            "incomplete_basemul_checks":len(vectors)*2,"total":checks,"cadence":cadence}


def main():
    apis = [API(str(path)) for path in (
        L/"installed/prefix/lib/pqforge/modules/sign-02/lib/libBiT-256.so",
        L/"candidate/build/modules/sign-02/lib/libBiT-256.so")]
    assert apis[0].sizes == apis[1].sizes == {"pk":2528,"sk":3392,"sig":2976}
    math = arithmetic(apis)
    records, checksums = [], []
    for case in range(46):
        formal = case < 30
        seed = (bytes((j+(case >> ((j%8)*8))) & 255 for j in range(48)) if formal
                else bytes((j*7+case*19) & 255 for j in range(48)))
        length = 56 if formal else (0,1,7,15,16,31,32,55,56,63,64,127,128,255,256,1024)[case-30]
        message = bytes(range(56)) if formal else bytes((i*13+case)&255 for i in range(length))
        keys = []
        for api in apis:
            api.seed(seed)
            keys.append(api.keygen(case%16))
        assert keys[0] == keys[1]
        signatures = [api.sign(key[1],message,(case+3)%16) for api,key in zip(apis,keys)]
        assert signatures[0] == signatures[1] and signatures[0][:2] == (0,2976)
        verified = [api.verify(key[0],signature[2],message,case%16)
                    for api,key,signature in zip(apis,keys,signatures)]
        assert verified[0] == verified[1] and verified[0][0] == 0
        for side,api in enumerate(apis):
            assert api.verify(keys[1-side][0],signatures[1-side][2],message,7) == verified[side]
        if formal:
            changed = bytes([message[0]^128])+message[1:]
            rejected = [api.verify(key[0],sig[2],changed,1)
                        for api,key,sig in zip(apis,keys,signatures)]
            assert rejected[0] == rejected[1] and rejected[0][0] == -1
            checksums.append(checksum((keys[0][0],changed,signatures[0][2],b"")))
        records.append({"case":case,"seed":seed.hex(),"message":message.hex(),
            "pk":keys[0][0].hex(),"sk":keys[0][1].hex(),"signature":signatures[0][2].hex(),
            "keygen_drng":keys[0][2].hex(),"sign_drng":signatures[0][3].hex(),
            "verify_drng":verified[0][1].hex(),"post_verify_probe":verified[0][2][0].hex(),
            "probe_state":verified[0][2][1].hex()})
    formal_paths = sorted(L.glob("formal-*-?.json"))
    if formal_paths:
        assert len(formal_paths) == 6
        for path in formal_paths:
            assert json.loads(path.read_text())["public_case_fnv1a64"] == checksums
    output = {"status":"PASS","sizes":apis[0].sizes,"exact_full_records":46,
        "formal_seed_records":30,"cross_verifications":92,"formal_rejections":30,
        "formal_checksum_samples_bound":180 if formal_paths else 0,
        "arithmetic":math,"records":records,"public_case_fnv1a64":checksums,
        "libraries":{api.path:hashlib.sha256(Path(api.path).read_bytes()).hexdigest() for api in apis}}
    (L/("full-binding.json" if formal_paths else "independent-checks.json")).write_text(
        json.dumps(output,indent=2)+"\n")
    print(json.dumps({k:v for k,v in output.items() if k not in ("arithmetic","records","libraries","public_case_fnv1a64")}))
    print("Independent integer NTT checks:",math["total"])


if __name__ == "__main__":
    main()
