"""Independent SM3 stream oracle with page guards and digest wrap cases."""
import ctypes as CT
import hashlib
import random
from next_pair import C,H,R,budget,run,save,sha
from next_guarded_region import EndRegion
L=C/"focus-compass-sig-stream-screen-r146"
def expected(seed,nonce,length,start=0):
    prefix=seed+nonce.to_bytes(2,"little");out=b""
    for i in range(start,start+(length+31)//32):
        c=((i+1)&0xffffffff).to_bytes(4,"big")
        message=prefix+c+(b"\0\0\0\1" if i>=64 else b"")
        out+=hashlib.new("sm3",message).digest()
    return out[:length]
def main():
    L.mkdir()
    run(L,"compile",["clang","-O2","-dynamiclib","-I"+str(H),
        H/"compass_sig_matrix_stream_screen.c",R/"vendor/ngcc-opt-aarch64/sign-06/asm/sm3.S","-o",L/"probe.dylib"])
    fn=CT.CDLL(str(L/"probe.dylib")).pqf_sig_matrix_probe
    fn.argtypes=[CT.c_void_p,CT.c_void_p,CT.c_uint16,CT.c_size_t,CT.c_size_t,CT.c_uint64]
    fn.restype=None
    rng=random.Random(146);checks=0
    with budget.slot():
        for nonce in (0,1,255,256,257,65535):
            seed=rng.randbytes(32)
            for n in (0,1,31,32,33,127,128,129,168,840,2047,2048,2049,2080,4096):
                for first in sorted({0,n//2,min(n,168),n}):
                    src,out=EndRegion(seed),EndRegion(b"\xa5"*n)
                    try:
                        fn(out.pointer,src.pointer,nonce,first,n-first,0)
                        assert src.bytes()==seed and out.bytes()==expected(seed,nonce,n)
                        checks+=1
                    finally:src.close();out.close()
        for start in (60,63,64,65,0xfffffffe,0xffffffff,0x100000000):
            for n in (1,32,33,127,128,129,257):
                seed=rng.randbytes(32);src,out=EndRegion(seed),EndRegion(bytes(n))
                try:
                    fn(out.pointer,src.pointer,65535,0,n,start)
                    assert src.bytes()==seed and out.bytes()==expected(seed,65535,n,start)
                    checks+=1
                finally:src.close();out.close()
    save(L/"screen.json",dict(status="PASS",checks=checks,independent_hashlib_sm3=True,
        submitted_post2048_semantics=True,exact_page_bounds=True,counter_wrap=True,
        source_sha256=sha(H/"compass_sig_matrix_stream.h"),helper_sha256=sha(__file__)))
    print("COMPASS SIG PRIVATE STREAM HASHLIB PAGE WRAP PASS",checks,flush=True)
if __name__=="__main__":main()
