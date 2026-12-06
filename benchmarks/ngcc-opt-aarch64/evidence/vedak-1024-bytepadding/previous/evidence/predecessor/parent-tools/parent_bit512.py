"""Independent BiT-512 integer oracle and frozen-runner secret binding."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import random
import re
import sys

L = Path('/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/bit512-breadth-r11')
sys.path.insert(0, "/Users/bytedance/Library/Caches/pqforge-supervision/breadth-r06")
from parent_signature_api import API, checksum


Q, N, RINV = 25601, 1024, 2494
SOURCE = L/"installed/project/vendor/ngcc/sign-02/Implementations/Reference_Implementation/BiT-512/ntt_tables.h"
ROOTS = list(map(int, re.findall(r"\d+", re.search(
    r"ntt_roots\[BIT_N / 2\] = \{(.*?)\};", SOURCE.read_text(), re.S).group(1))))
assert len(ROOTS) == N//2 and (1<<32)*RINV % Q == 1
assert ROOTS == [pow(12725,int(f"{i:09b}"[::-1],2),Q)*(1<<32)%Q for i in range(N//2)]

def transform(vector, inverse, raw=False):
    a = list(vector)
    if inverse:
        if not raw: a = [x%Q for x in a]
        t, m = 2, N//2
        while m > 1:
            for i in range(m//2):
                root = -ROOTS[m-1-i] % Q
                for j in range(2*i*t,(2*i+1)*t):
                    u,v = a[j],a[j+t]
                    a[j],a[j+t] = u+v,(u-v)*root*RINV%Q
            m,t = m//2,t*2
        scale = 7449 if raw else 17081
        return [x*scale*RINV%Q for x in a], []
    t,m = N,1
    while m < N//2:
        t //= 2
        for i in range(m):
            for j in range(2*i*t,(2*i+1)*t):
                u,v = a[j],a[j+t]*ROOTS[m+i]*RINV%Q
                a[j],a[j+t] = u+v,u-v+Q
        m *= 2
    assert min(a)>=0 and max(a)<10*Q
    return a,[]

def base(a,b):
    mul = lambda x,y:x*y*RINV%Q
    out = [0]*N
    for i in range(0,N,4):
        z = ROOTS[N//4+i//4]
        for k,tw in ((i,z),(i+2,Q-z)):
            out[k] = (mul(a[k],b[k])+mul(mul(a[k+1],b[k+1]),tw))%Q
            out[k+1] = (mul(a[k],b[k+1])+mul(a[k+1],b[k]))%Q
    return out

def arithmetic(apis):
    rng = random.Random(0x512b17)
    vectors = [[v]*N for v in (0,1,Q//2,Q-1)]
    vectors += [[Q-1 if i==p else 0 for i in range(N)] for p in (0,1,2,3,511,512,1022,1023)]
    vectors += [[rng.randrange(Q) for _ in range(N)] for _ in range(20)]
    checks = 0
    for api in apis:
        pointer = C.POINTER(C.c_int32)
        for name in ("ntt_forward","ntt_inverse","ntt_inverse_raw","ntt_montgomery_lift"):
            fn = getattr(api.lib,name); fn.argtypes,fn.restype=[pointer],None
        api.lib.ntt_basemul_raw.argtypes=[pointer]*3
        api.lib.ntt_basemul_raw.restype=None
        for vector in vectors:
            forward,_ = transform(vector,False)
            for name,initial,expected in (
                ("ntt_forward",vector,forward),
                ("ntt_inverse",forward,vector),
                ("ntt_inverse_raw",vector,transform(vector,True,True)[0]),
                ("ntt_montgomery_lift",[3*x-Q for x in vector],[(3*x-Q)*(1<<32)%Q for x in vector])):
                raw = (C.c_int32*(N+32))(*([0x5a5a5a5a]*16+initial+[0x5a5a5a5a]*16))
                getattr(api.lib,name)(C.cast(C.byref(raw,64),pointer))
                assert list(raw)[16:16+N]==expected,name
                assert list(raw)[:16]==list(raw)[16+N:]==[0x5a5a5a5a]*16
                checks += 1
            other=[rng.randrange(Q) for _ in range(N)]
            aa,bb,rr=(C.c_int32*N)(*forward),(C.c_int32*N)(*other),(C.c_int32*N)()
            api.lib.ntt_basemul_raw(rr,aa,bb)
            assert list(rr)==base(forward,other)
            checks += 1
    return {"vectors":len(vectors),"total":checks,"modulus":Q,"radix":1<<32,"radix_inverse":RINV}

def main():
    apis = [API(str(path)) for path in (
        L/"installed/prefix/lib/pqforge/modules/sign-02/lib/libBiT-512.so",
        Path('/Users/bytedance/Library/Caches/pqforge-supervision/resume-optimization/bit512-parent-build/build/modules/sign-02/lib/libBiT-512.so'))]
    assert apis[0].sizes == apis[1].sizes == {"pk":5824,"sk":7488,"sig":7474}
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
        assert signatures[0] == signatures[1] and signatures[0][:2] == (0,7474)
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
    Path('/Users/bytedance/Library/Caches/pqforge-supervision/resume-optimization/bit512-parent-build/integer-api.json').write_text(
        json.dumps(output,indent=2)+"\n")
    print(json.dumps({k:v for k,v in output.items() if k not in ("arithmetic","records","libraries","public_case_fnv1a64")}))
    print("Independent integer NTT checks:",math["total"])


if __name__ == "__main__":
    main()
