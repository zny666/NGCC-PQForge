"""NIIKE-lv128 exact radix52 Montgomery multiplication arithmetic screen."""
from next_pair import H,R,C,PY,budget,run,save,sha
from next_guarded_region import EndRegion
import ctypes as CT
import json
import random
import re
from pathlib import Path

SOURCE=R/"vendor/ngcc/kex-08/Implementations and Test_Vectors/Implementations/Reference_Implementation/NIIKE-lv128/gf/fp.c"
P=int("53d1c0debdc0c1ba3edd760148d21a078008f642a9f26f65995c4d86fc6efff7",16)
MASK=(1<<52)-1
NDASH=0x3a641f9a28e39


def limbs(v):
    return [(v>>(52*i))&MASK for i in range(4)]+[v>>208]


def assembly():
    # Load all source limbs before any output store, so both in-place aliases work.
    out=["/* NIIKE-lv128 exact reference Montgomery schedule, radix52. */",
        ".text",".p2align 4",".globl _pqf_niike128_mul","_pqf_niike128_mul:",
        "sub sp, sp, #80","stp x19, x20, [sp]","stp x21, x22, [sp, #16]",
        "stp x23, x24, [sp, #32]","stp x25, x26, [sp, #48]",
        "str x27, [sp, #64]",
        "ldp x3, x4, [x1]","ldp x5, x6, [x1, #16]","ldr x7, [x1, #32]",
        "ldp x8, x9, [x2]","ldp x10, x11, [x2, #16]","ldr x12, [x2, #32]",
        "mov x13, #0","mov x14, #0"]
    def emit(*s):out.extend(s)
    def constant(reg,v):
        emit(f"movz x{reg}, #{v&65535}")
        for shift in (16,32,48):
            part=(v>>shift)&65535
            if part:emit(f"movk x{reg}, #{part}, lsl #{shift}")
    ps=limbs(P)
    for reg,val in zip(range(19,24),ps):constant(reg,val)
    constant(24,NDASH)
    def product(a,b):
        emit(f"mul x15, x{a}, x{b}",f"umulh x16, x{a}, x{b}",
             "adds x13, x13, x15","adc x14, x14, x16")
    def shift():
        emit("extr x13, x14, x13, #52","lsr x14, x14, #52")
    for k in range(9):
        for i in range(5):
            j=k-i
            if 0<=j<5:product(3+i,8+j)
        for i in range(min(k,5)):
            j=k-i
            if 0<=j<5:
                emit(f"mov x25, x{[1,2,17,26,27][i]}")
                product(25,19+j)
        if k<5:
            vreg=[1,2,17,26,27][k]
            emit(f"mul x{vreg}, x13, x24",f"and x{vreg}, x{vreg}, #0xfffffffffffff")
            product(vreg,19)
            shift()
        else:
            emit("and x15, x13, #0xfffffffffffff",f"str x15, [x0, #{8*(k-5)}]")
            shift()
    emit("str x13, [x0, #32]","ldp x19, x20, [sp]","ldp x21, x22, [sp, #16]",
         "ldp x23, x24, [sp, #32]","ldp x25, x26, [sp, #48]","ldr x27, [sp, #64]","add sp, sp, #80","ret")
    return "\n".join(out)+"\n"


def integer(a,b):
    # Independent REDC quotient construction on the whole integer product.
    value=sum(a[i]<<(52*i) for i in range(5))*sum(b[i]<<(52*i) for i in range(5))
    for _ in range(5):
        digit=(value*NDASH)&MASK
        assert (value+digit*P)&MASK==0
        value=(value+digit*P)>>52
    return limbs(value)


def main():
    lane=H/"niike128-field-screen-01";lane.mkdir()
    source=SOURCE.read_text()
    assert "#define Nlimbs 5" in source and "#define Radix 52" in source
    prefix=source[:source.index("#include <fp.h>")]
    (lane/"reference.c").write_text(prefix+"\nvoid pqf_niike128_mul(uint64_t *out,const uint64_t *a,const uint64_t *b){modmul(a,b,out);}\n")
    (lane/"candidate.S").write_text(assembly())
    run(lane,"reference-compile",["clang","-O2","-std=gnu11","-fwrapv","-fno-strict-aliasing","-dynamiclib",lane/"reference.c","-o",lane/"reference.dylib"])
    run(lane,"candidate-compile",["clang","-O2","-dynamiclib",lane/"candidate.S","-o",lane/"candidate.dylib"])
    run(lane,"abi-compile",["clang","-O2","-dynamiclib",C/"abi8.S","-o",lane/"abi.dylib"])
    checks=0;rng=random.Random(0x12852);A=CT.c_uint64*5
    cases=[(x,y) for x in (0,1,P-1,P,P+1,2*P-1) for y in (0,1,P-1,P,P+1,2*P-1)]
    cases += [(rng.randrange(2*P),rng.randrange(2*P)) for _ in range(20000)]
    with budget.slot():
        libs=[CT.CDLL(str(lane/(side+".dylib"))) for side in ("reference","candidate")]
        fns=[lib.pqf_niike128_mul for lib in libs]
        for fn in fns:fn.argtypes=[CT.c_void_p]*3;fn.restype=None
        abi=CT.CDLL(str(lane/"abi.dylib")).pqf_check_abi
        abi.argtypes=[CT.c_void_p]*9;abi.restype=CT.c_int
        for x,y in cases:
            a,b=limbs(x),limbs(y);expected=integer(a,b)
            for fn in fns:
                for alias in (0,1,2):
                    aa,bb=A(*a),A(*b);cc=A()
                    if alias==1:cc=aa
                    if alias==2:cc=bb
                    fn(cc,aa,bb);assert list(cc)==expected,(checks,x,y,alias,list(cc),expected)
                    if alias!=1:assert list(aa)==a
                    if alias!=2:assert list(bb)==b
                    checks+=1
        for x,y in cases[:36]:
            a,b=limbs(x),limbs(y);expected=integer(a,b)
            for fn in fns:
                aa,bb,cc=A(*a),A(*b),A()
                assert abi(CT.cast(fn,CT.c_void_p),cc,aa,bb,*([None]*5))==0
                assert list(cc)==expected
                for offset in range(8):
                    buffers=[CT.create_string_buffer(64) for _ in range(3)]
                    for buf in buffers:CT.memset(buf,0xa5,64)
                    ap,bp,cp=[CT.addressof(buf)+8+offset for buf in buffers]
                    CT.memmove(ap,aa,40);CT.memmove(bp,bb,40)
                    fn(cp,ap,bp)
                    assert list(A.from_buffer_copy(CT.string_at(cp,40)))==expected
                    assert buffers[0].raw[8+offset:48+offset]==bytes(aa) and buffers[1].raw[8+offset:48+offset]==bytes(bb)
                    for buf in buffers:
                        assert buf.raw[:8+offset]==b"\xa5"*(8+offset) and buf.raw[48+offset:]==b"\xa5"*(16-offset)
                    checks+=1
                regions=[EndRegion(data) for data in (bytes(aa),bytes(bb),b"\xa5"*40)]
                try:
                    fn(regions[2].pointer,regions[0].pointer,regions[1].pointer)
                    assert list(A.from_buffer_copy(regions[2].bytes()))==expected
                    assert regions[0].bytes()==bytes(aa) and regions[1].bytes()==bytes(bb)
                    checks+=1
                finally:
                    for region in regions:region.close()
    save(lane/"correctness.json",dict(status="PASS",checks=checks,whole_integer_oracle=True,
        exact_reference_representatives=True,aliases=3,abi=True,unaligned_offsets=8,end_page_bounds=True,
        source_sha256=sha(SOURCE),assembly_sha256=sha(lane/"candidate.S")))
    run(lane,"timing-compile",["clang","-O2","-std=gnu11",H/"next_niike_field_micro.c","-o",lane/"timing"])
    run(lane,"timing",[lane/"timing",lane/"reference.dylib",lane/"candidate.dylib"])
    raw=json.loads((lane/"timing.log").read_text())
    import statistics
    stats={clock:{side:{metric:fn([r[clock]/r["iterations"] for r in raw["records"] if r["side"]==side])
        for metric,fn in (("mean_ns",statistics.mean),("median_ns",statistics.median))}
        for side in ("reference","candidate")} for clock in ("wall_ns","cpu_ns")}
    gains={clock:{metric:100*(1-v["candidate"][metric]/v["reference"][metric]) for metric in ("mean_ns","median_ns")} for clock,v in stats.items()}
    assert len(raw["records"])==60
    for batch in range(30):
        pair=[r for r in raw["records"] if r["batch"]==batch]
        assert len(pair)==2 and pair[0]["checksum"]==pair[1]["checksum"]
    save(lane/"summary.json",dict(status="PASS",arithmetic_only=True,statistics=stats,reductions_percent=gains,
        decision="CONTINUE" if all(x>=1 for v in gains.values() for x in v.values()) else "HOLD",
        raw_sha256=sha(lane/"timing.log"),correctness_sha256=sha(lane/"correctness.json")))
    print("NIIKE128 FIELD SCREEN",json.dumps(gains),flush=True)


if __name__=="__main__":main()
