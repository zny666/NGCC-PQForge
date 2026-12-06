"""Independent signed-int32 oracle for fused Compass signature small layers."""
import ctypes as CT
import json
import random
from next_pair import H,C,budget,run,save,sha
L=C/"focus-compass-sig-small-r129"
I32=CT.c_int32
def narrow(x):
    x&=0xffffffff
    return x if x<0x80000000 else x-0x100000000
def oracle(a,z2,z1,q,qi,inverse):
    a=list(a)
    def mont(x,z):
        product=x*z
        return narrow((product-narrow(product*qi)*q)//4294967296)
    for length,zetas in ((1,z1),(2,z2)) if inverse else ((2,z2),(1,z1)):
        for group,start in enumerate(range(0,len(a),length*2)):
            z=-zetas[len(zetas)-1-group] if inverse else zetas[group]
            for j in range(start,start+length):
                x,y=a[j],a[j+length]
                if inverse:a[j],a[j+length]=narrow(x+y),mont(narrow(x-y),z)
                else:
                    t=mont(y,z);a[j],a[j+length]=narrow(x+t),narrow(x-t)
    return a
def main():
    L.mkdir()
    run(L,"build",["clang","-O2","-march=armv8.4-a+crypto+sha3","-dynamiclib",
                   H/"compass_small_fused.S","-o",L/"fused.dylib"])
    run(L,"build-abi",["clang","-O2","-dynamiclib",C/"abi8.S","-o",L/"abi.dylib"])
    lib=CT.CDLL(str(L/"fused.dylib"));abi=CT.CDLL(str(L/"abi.dylib")).pqf_check_abi
    abi.argtypes=[CT.c_void_p]*9;abi.restype=CT.c_int
    rng=random.Random(0x434f4d50);records=[]
    with budget.slot():
        for n,q,qi in ((256,2081281,58728449),(512,8380417,2263105025)):
            z2=[rng.randrange(-q//2,q//2) for _ in range(n//4)]
            z1=[rng.randrange(-q//2,q//2) for _ in range(n//2)]
            tables=[(I32*len(z))(*z) for z in (z2,z1)]
            vectors=[[v]*n for v in (0,1,-1,2147483647,-2147483648,q,-q)]
            vectors+=[[2147483647 if i==j else 0 for i in range(n)] for j in range(n)]
            vectors+=[[rng.randrange(-2147483648,2147483648) for _ in range(n)] for _ in range(128)]
            count=0
            for inverse in (False,True):
                fn=getattr(lib,"pqf_compass_small_inverse" if inverse else "pqf_compass_small_forward")
                fn.argtypes=[CT.c_void_p,CT.c_void_p,CT.c_void_p,CT.c_size_t,CT.c_uint32,CT.c_uint32];fn.restype=None
                p2=CT.addressof(tables[0])+(len(z2)-1)*4 if inverse else CT.addressof(tables[0])
                p1=CT.addressof(tables[1])+(len(z1)-1)*4 if inverse else CT.addressof(tables[1])
                for index,values in enumerate(vectors):
                    offset=16+index%16
                    buf=(CT.c_ubyte*(offset+n*4+16))(*([0xa5]*(offset+n*4+16)))
                    ptr=CT.addressof(buf)+offset
                    CT.memmove(ptr,(I32*n)(*values),n*4)
                    fn(ptr,p2,p1,n,q,qi)
                    assert list((I32*n).from_address(ptr))==oracle(values,z2,z1,q,qi,inverse),(n,inverse,index)
                    assert bytes(buf[:offset])==b"\xa5"*offset and bytes(buf[-16:])==b"\xa5"*16
                    count+=1
                a=(I32*n)(*range(n))
                assert abi(CT.cast(fn,CT.c_void_p),a,CT.c_void_p(p2),CT.c_void_p(p1),
                    CT.c_void_p(n),CT.c_void_p(q),CT.c_void_p(qi),None,None)==0
            records.append(dict(n=n,q=q,checks=count,abi="PASS",offsets=list(range(16))))
    save(L/"screen.json",dict(status="PASS",results=records,publication_pending=True,
         source_sha256=sha(H/"compass_small_fused.S"),helper_sha256=sha(__file__)))
    print("COMPASS SIG FUSED SMALL INTEGER SCREEN PASS",records,flush=True)
if __name__=="__main__":main()
