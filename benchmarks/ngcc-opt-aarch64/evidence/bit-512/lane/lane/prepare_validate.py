"""Retain generic full API binding, supply a separate int32 arithmetic model."""
from pathlib import Path
L = Path(__file__).resolve().parent
old = L.parent / "bit256-breadth-r08/validate.py"
text = old.read_text()
start, end = text.index("Q, N, RINV ="), text.index("\ndef main():")
model = '''
Q, N, RINV = 25601, 1024, 2494
SOURCE = L/"installed/project/vendor/ngcc/sign-02/Implementations/Reference_Implementation/BiT-512/ntt_tables.h"
ROOTS = list(map(int, re.findall(r"\\d+", re.search(
    r"ntt_roots\\[BIT_N / 2\\] = \\{(.*?)\\};", SOURCE.read_text(), re.S).group(1))))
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
'''
text = text[:start] + model + text[end:]
text = text.replace("BiT-256", "BiT-512").replace('{"pk":2528,"sk":3392,"sig":2976}',
                    '{"pk":5824,"sk":7488,"sig":7474}').replace("(0,2976)", "(0,7474)")
text = text.replace('str(L/"support/breadth-r06")',
                    '"/Users/bytedance/Library/Caches/pqforge-supervision/breadth-r06"')
(L/"validate.py").write_text(text)
print("Prepared int32 NTT model and generic full API binding.")
