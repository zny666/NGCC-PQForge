"""Exact signed Montgomery dot-product model with page guards and ABI."""
import ctypes as CT
import random
from next_pair import H,C,budget,run,save,sha
from next_guarded_region import EndRegion
from next_focus_compass_sig_screen import narrow
L=C/"focus-compass-accumulate-screen-r136"
def oracle(a,b,n,columns,q,qi):
    out=[]
    for j in range(n):
        total=0
        for k in range(columns):
            t=a[k*n+j]*b[k*n+j]
            value=narrow((t-narrow(t*qi)*q)>>32)
            total=narrow(total+value)
        out.append(total)
    return bytes((CT.c_int32*n)(*out))
def main():
    L.mkdir()
    run(L,"compile",["clang","-O2","-dynamiclib",H/"compass_accumulate.S","-o",L/"kernel.dylib"])
    run(L,"abi",["clang","-O2","-dynamiclib",C/"abi8.S","-o",L/"abi.dylib"])
    fn=CT.CDLL(str(L/"kernel.dylib")).pqf_compass_accumulate
    fn.argtypes=[CT.c_void_p]*3+[CT.c_size_t]*2+[CT.c_uint32]*2;fn.restype=None
    abi=CT.CDLL(str(L/"abi.dylib")).pqf_check_abi
    abi.argtypes=[CT.c_void_p]*9;abi.restype=CT.c_int
    rng=random.Random(0xacc);checks=0
    with budget.slot():
        for n,cols,q,qi in ((256,4,2081281,2263105025),(256,7,2081281,2263105025),(512,6,8380417,58728449),(512,7,8380417,58728449)):
            vectors=[([a]*(n*cols),[b]*(n*cols)) for a in (0,1,-1,q,-q,2147483647,-2147483648) for b in (0,1,-1,q,-q,2147483647,-2147483648)]
            vectors += [([rng.randrange(-q,q) for _ in range(n*cols)],[rng.randrange(-q,q) for _ in range(n*cols)]) for _ in range(64)]
            for a,b in vectors:
                aa,bb=bytes((CT.c_int32*(n*cols))(*a)),bytes((CT.c_int32*(n*cols))(*b))
                src1,src2,out=EndRegion(aa),EndRegion(bb),EndRegion(bytes(n*4))
                try:
                    fn(out.pointer,src1.pointer,src2.pointer,n,cols,q,qi)
                    assert out.bytes()==oracle(a,b,n,cols,q,qi)
                    assert src1.bytes()==aa and src2.bytes()==bb;checks+=1
                finally:src1.close();src2.close();out.close()
            a=(CT.c_int32*(n*cols))();b=(CT.c_int32*(n*cols))();o=(CT.c_int32*n)()
            assert abi(CT.cast(fn,CT.c_void_p),o,a,b,CT.c_void_p(n),CT.c_void_p(cols),CT.c_void_p(q),CT.c_void_p(qi),None)==0
    save(L/"screen.json",dict(status="PASS",checks=checks,source_sha256=sha(H/"compass_accumulate.S"),helper_sha256=sha(__file__),publication_pending=True))
    print("COMPASS MATRIX ACCUMULATE INTEGER PAGE ABI PASS",checks,flush=True)
if __name__=="__main__":main()
