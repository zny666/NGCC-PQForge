"""QCTM finite-field multiply-XOR row kernel with exact table representative."""
from next_pair import H,R,C,budget,run,save,sha
from next_small_hash_trial import BASELINE
from next_guarded_region import EndRegion
import ctypes as CT
import json
import random
import statistics

LIB=BASELINE/"kem-32/lib/libQCTM128.so"


def assembly():
    out=[".text",".p2align 4",".globl _pqf_qctm_row","_pqf_qctm_row:","cmp x2, #4","b.lo Ltail","Lrows:",
        "ldp w8, w9, [x1]","ldp w10, w11, [x1, #8]"]
    for reg,src in zip(range(12,16),range(8,12)):out.append(f"ldr w{reg}, [x5, w{src}, uxtw #2]")
    for reg in range(12,16):
        out += [f"add w{reg}, w{reg}, w3",f"lsr w16, w{reg}, w7",
            f"and w{reg}, w{reg}, w6",f"add w{reg}, w{reg}, w16"]
    for reg in range(12,16):out.append(f"ldr w{reg}, [x4, w{reg}, uxtw #2]")
    for reg,src in zip(range(12,16),range(8,12)):
        out += [f"cmp w{src}, #0",f"csel w{reg}, wzr, w{reg}, eq"]
    out += ["fmov s1, w12","mov v1.s[1], w13","mov v1.s[2], w14","mov v1.s[3], w15",
        "ldr q0, [x0]","eor v0.16b, v0.16b, v1.16b","str q0, [x0], #16",
        "add x1, x1, #16","sub x2, x2, #4","cmp x2, #4","b.hs Lrows","Ltail:","cbz x2, Lend",
        "ldr w8, [x1], #4","ldr w12, [x5, w8, uxtw #2]","add w12, w12, w3",
        "lsr w16, w12, w7","and w12, w12, w6","add w12, w12, w16","ldr w12, [x4, w12, uxtw #2]",
        "cmp w8, #0","csel w12, wzr, w12, eq","ldr w16, [x0]","eor w16, w16, w12",
        "str w16, [x0], #4","subs x2, x2, #1","b.ne Ltail","Lend:","ret"]
    return "\n".join(out)+"\n"


def multiply(a,b,m,modulus):
    value=0
    for _ in range(m):
        if b&1:value^=a
        b>>=1;a<<=1
        if a&(1<<m):a^=modulus
    return value


def main():
    lane=H/"qctm128-row-screen-01";lane.mkdir()
    (lane/"candidate.S").write_text(assembly())
    (lane/"reference.c").write_text("""
#include <stdint.h>
#include <stddef.h>
void pqf_qctm_row(uint32_t *out,const uint32_t *src,size_t n,uint32_t loga,const uint32_t *exp,const uint32_t *log,uint32_t order,unsigned m){
    for(size_t i=0;i<n;i++){uint32_t y=src[i],sum=loga+log[y];out[i]^=y?exp[(sum&order)+(sum>>m)]:0;}
}
""")
    for side in ("reference","candidate"):
        run(lane,side+"-compile",["clang","-O2","-fwrapv","-fno-strict-aliasing","-dynamiclib",
            lane/("reference.c" if side=="reference" else "candidate.S"),"-o",lane/(side+".dylib")])
    run(lane,"abi-compile",["clang","-O2","-dynamiclib",C/"abi8.S","-o",lane/"abi.dylib"])
    U=CT.c_uint32;ptr=CT.POINTER(U);checks=0;rng=random.Random(0x128285)
    with budget.slot():
        baseline=CT.CDLL(str(LIB));baseline.gf_init.argtypes=[CT.c_int];baseline.gf_init.restype=CT.c_int
        assert baseline.gf_init(18)==18
        exp=ptr.in_dll(baseline,"gf_exp");logs=ptr.in_dll(baseline,"gf_log")
        m=18;order=(1<<m)-1;modulus=int("1000011",8)
        assert logs[0]==order and exp[order]==1
        for _ in range(1000):
            a,b=rng.randrange(1<<m),rng.randrange(1<<m)
            expected=multiply(a,b,m,modulus)
            actual=exp[((logs[a]+logs[b])&order)+((logs[a]+logs[b])>>m)] if a and b else 0
            assert expected==actual
        fns=[CT.CDLL(str(lane/(side+".dylib"))).pqf_qctm_row for side in ("reference","candidate")]
        for fn in fns:fn.argtypes=[CT.c_void_p,CT.c_void_p,CT.c_size_t,U,CT.c_void_p,CT.c_void_p,U,U];fn.restype=None
        abi=CT.CDLL(str(lane/"abi.dylib")).pqf_check_abi;abi.argtypes=[CT.c_void_p]*9;abi.restype=CT.c_int
        for n in (*range(17),31,32,33,127,128,129,284,285,286,571):
            for case in range(12):
                a=rng.randrange(1,1<<m)
                src=[0 if i%7==case%7 else rng.randrange(1<<m) for i in range(n)]
                original=[rng.randrange(1<<m) for _ in range(n)]
                if n and case==0:src[0]=order
                expected=[v^multiply(a,y,m,modulus) for v,y in zip(original,src)]
                for fn in fns:
                    for offset in range(8):
                        sb=CT.create_string_buffer(4*n+32);ob=CT.create_string_buffer(4*n+32)
                        CT.memset(sb,0xa5,len(sb));CT.memset(ob,0xa5,len(ob))
                        sp,op=CT.addressof(sb)+8+offset,CT.addressof(ob)+8+offset
                        aa,bb=(U*n)(*src),(U*n)(*original)
                        CT.memmove(sp,aa,4*n);CT.memmove(op,bb,4*n)
                        fn(op,sp,n,logs[a],exp,logs,order,m)
                        assert list((U*n).from_buffer_copy(CT.string_at(op,4*n)))==expected
                        assert CT.string_at(sp,4*n)==bytes(aa)
                        for buf in (sb,ob):
                            assert buf.raw[:8+offset]==b"\xa5"*(8+offset) and buf.raw[8+offset+4*n:]==b"\xa5"*(24-offset)
                        checks+=1
                    aliased=(U*n)(*src)
                    fn(aliased,aliased,n,logs[a],exp,logs,order,m)
                    assert list(aliased)==[y^multiply(a,y,m,modulus) for y in src];checks+=1
                    if n:
                        sr,orr=EndRegion(bytes((U*n)(*src))),EndRegion(bytes((U*n)(*original)))
                        try:
                            fn(orr.pointer,sr.pointer,n,logs[a],exp,logs,order,m)
                            assert list((U*n).from_buffer_copy(orr.bytes()))==expected and sr.bytes()==bytes((U*n)(*src))
                            checks+=1
                        finally:sr.close();orr.close()
                if n==285 and case==0:
                    for fn in fns:
                        aa,bb=(U*n)(*src),(U*n)(*original)
                        assert abi(CT.cast(fn,CT.c_void_p),bb,aa,CT.c_void_p(n),CT.c_void_p(logs[a]),exp,logs,CT.c_void_p(order),CT.c_void_p(m))==0
                        assert list(bb)==expected and list(aa)==src
        save(lane/"correctness.json",dict(status="PASS",checks=checks,field_degree=m,integer_oracle=True,
            basis_polynomial=modulus,unaligned_offsets=8,exact_alias=True,page_end_bounds=True,abi=True))
    run(lane,"timing-compile",["clang","-O2","-std=gnu11",H/"next_qctm_row_micro.c","-o",lane/"timing"])
    run(lane,"timing",[lane/"timing",LIB,lane/"reference.dylib",lane/"candidate.dylib"])
    raw=json.loads((lane/"timing.log").read_text());assert len(raw["records"])==60
    for batch in range(30):
        pair=[r for r in raw["records"] if r["batch"]==batch]
        assert len(pair)==2 and pair[0]["checksum"]==pair[1]["checksum"]
    stats={clock:{side:{metric:fn([r[clock]/r["rows"] for r in raw["records"] if r["side"]==side])
        for metric,fn in (("mean_ns",statistics.mean),("median_ns",statistics.median))}
        for side in ("reference","candidate")} for clock in ("wall_ns","cpu_ns")}
    gains={clock:{metric:100*(1-v["candidate"][metric]/v["reference"][metric]) for metric in ("mean_ns","median_ns")} for clock,v in stats.items()}
    save(lane/"summary.json",dict(status="PASS",arithmetic_only=True,statistics=stats,reductions_percent=gains,
        decision="CONTINUE" if all(x>=1 for v in gains.values() for x in v.values()) else "HOLD",
        raw_sha256=sha(lane/"timing.log"),source_sha256=sha(lane/"candidate.S"),baseline_module_sha256=sha(LIB)))
    print("QCTM ROW SCREEN",json.dumps(gains),flush=True)


if __name__=="__main__":main()
