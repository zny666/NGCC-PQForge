"""Isolated WChain V2 paired-half NEON correctness and timing screen."""
from next_pair import H, C, R, budget, run, save, sha
from next_small_hash_trial import BASELINE
from next_wchain_v2_model import PI, ME, INDEX, LEFT, DELTA, CROSS, compress, digest
from next_guarded_region import EndRegion
import ctypes as CT
import random
import json
import statistics


def assembly(loaded=False):
    name="pqf_wchain_v2_loaded" if loaded else "pqf_wchain_v2_neon"
    lines=["#ifdef __APPLE__",f"#define F _{name}","#else",f"#define F {name}",
           "#endif",".text",".p2align 4",".globl F","F:","sub sp, sp, #304",
           "str d8, [sp, #288]"]
    def emit(*ops): lines.extend(ops)
    def loadpair(reg,base,offset):
        emit(f"ldr d{reg}, [{base}, #{offset}]",f"ldr x4, [{base}, #{offset+72}]",
             f"ins v{reg}.d[1], x4")
    def rotate(dst,src,n):
        if n:emit(f"shl v{dst}.2d, v{src}.2d, #{n}",f"sri v{dst}.2d, v{src}.2d, #{64-n}")
        elif dst!=src:emit(f"mov v{dst}.16b, v{src}.16b")
    for half in range(2):
        for i in range(9):
            loadpair(25,("x2" if half==0 else "x3") if loaded else "x2",
                     i*8 if loaded else half*144+i*8)
            if not loaded:emit("rev64 v25.16b, v25.16b")
            emit(f"str q25, [sp, #{half*144+i*16}]")
    for i in range(9):loadpair(i,"x1",i*8)
    p2,p1=0,144
    def message(final=False):
        for i,n in enumerate(ME):
            emit(f"ldr q25, [sp, #{p1+i*16}]")
            rotate(16+i,25,n)
        for i in range(9):
            emit(f"orn v25.16b, v{16+(i+1)%9}.16b, v{16+(i+2)%9}.16b",
                 f"eor v25.16b, v25.16b, v{16+i}.16b",
                 f"ldr q26, [sp, #{p2+i*16}]",
                 "eor v25.16b, v25.16b, v26.16b",
                 f"eor v{i}.16b, v{i}.16b, v25.16b")
            if not final:emit(f"str q25, [sp, #{p2+i*16}]")
    for j,c in enumerate(PI):
        if j<2:
            for i in range(9):
                emit(f"ldr q25, [sp, #{(p2 if j==0 else p1)+i*16}]",
                     f"eor v{i}.16b, v{i}.16b, v25.16b")
        else:
            message()
            p2,p1=p1,p2
        emit(f"mov x4, #{c}","dup v25.2d, x4","lsl x4, x4, #9","ins v25.d[1], x4")
        for i in range(9):
            rotate_reg=25
            if i:
                emit(f"shl v26.2d, v25.2d, #{i}")
                rotate_reg=26
            emit(f"eor v{i}.16b, v{i}.16b, v{rotate_reg}.16b")
        for i in range(9):
            emit(f"orn v{16+i}.16b, v{(i+1)%9}.16b, v{(i+2)%9}.16b",
                 f"eor v{16+i}.16b, v{16+i}.16b, v{i}.16b")
        for idx in set(v%9 for v in CROSS if v>=9):
            emit(f"ext v{16+idx}.16b, v{16+idx}.16b, v{16+idx}.16b, #8")
        mapping=[16+v%9 for v in CROSS]
        for i,(indices,rotations,d) in enumerate(zip(INDEX,LEFT,DELTA)):
            rotate(i,mapping[indices[0]],rotations[0])
            for k,n in zip(indices[1:],rotations[1:]):
                rotate(25,mapping[k],n)
                emit(f"eor v{i}.16b, v{i}.16b, v25.16b")
            emit(f"umov x4, v{i}.d[1]",f"ror x4, x4, #{64-d}",f"ins v{i}.d[1], x4")
    message(final=True)
    for i in range(9):
        loadpair(25,"x1",i*8)
        emit(f"eor v{i}.16b, v{i}.16b, v25.16b")
    for i in range(9):
        emit(f"str d{i}, [x0, #{i*8}]",f"umov x4, v{i}.d[1]",f"str x4, [x0, #{72+i*8}]")
    emit("ldr d8, [sp, #288]","add sp, sp, #304","ret")
    return "\n".join(lines)+"\n"


def main():
    work=H/"wchain-v2-neon-screen-01";work.mkdir()
    (work/"compression.S").write_text(assembly())
    run(work,"compile-asm",["clang","-O2","-dynamiclib",work/"compression.S","-o",work/"candidate.dylib"])
    run(work,"compile-abi",["clang","-O2","-dynamiclib",C/"abi8.S","-o",work/"abi.dylib"])
    micro=(H/"next_wchain_micro.c").read_text().replace("wchain_v1_compress_c","wchain_v2_compress_c").replace(
        "pqf_wchain_fused","pqf_wchain_v2_neon").replace("[9]","[18]").replace("[144]","[288]").replace(
        "i<9","i<18").replace("i<144","i<288")
    (work/"micro.c").write_text(micro)
    run(work,"compile-runner",["clang","-O2",work/"micro.c","-o",work/"runner"])
    rng=random.Random(0x57435632);checks=0
    with budget.slot():
        lib=CT.CDLL(str(work/"candidate.dylib"));fn=lib.pqf_wchain_v2_neon
        ref=CT.CDLL(str(BASELINE/"hash-34/lib/libWChain-V2-1024.so"));rf=ref.wchain_v2_compress_c
        for f in (fn,rf):f.argtypes=[CT.c_void_p]*3;f.restype=None
        hf=ref.CryptHash;hf.argtypes=[CT.c_int,CT.c_void_p,CT.c_ulonglong,CT.c_void_p];hf.restype=CT.c_int
        lengths=set(range(17))
        for center in (2304,4608,6912):
            lengths.update(center+d for d in (-8,-7,-1,0,1,7,8))
        for bits in sorted(lengths):
            msg=rng.randbytes(max(1,(bits+7)//8));source=CT.create_string_buffer(msg)
            out=CT.create_string_buffer(b"\xa5"*160)
            assert hf(1024,source,bits,out)==0
            assert out.raw[:160]==digest(msg,bits)+b"\xa5"*32,bits
            checks+=1
        for index in range(3456+102):
            st=[0]*18;block=bytearray(288)
            if index<3456:
                if index<1152:st[index//64]=1<<(index%64)
                else:block[(index-1152)//8]=1<<((index-1152)%8)
            elif index==3456:pass
            elif index==3457:st=[(1<<64)-1]*18;block[:]=b"\xff"*288
            else:st=[rng.getrandbits(64) for _ in range(18)];block[:]=rng.randbytes(288)
            expected=compress(st,bytes(block))
            state=(CT.c_uint64*18)(*st);source=CT.create_string_buffer(bytes(block))
            target=(CT.c_uint64*18)()
            rf(target,state,source);assert list(target)==expected,("reference",index)
            for alias in (False,True):
                state=(CT.c_uint64*22)(*([0xa5]*2+st+[0xa5]*2))
                out=state if alias else (CT.c_uint64*22)(*([0xa5]*22))
                msg=CT.create_string_buffer(b"\xa5"*3+bytes(block)+b"\xa5"*3)
                fn(CT.byref(out,16),CT.byref(state,16),CT.byref(msg,3))
                assert list(out)==[0xa5]*2+expected+[0xa5]*2,(index,alias)
                if not alias:assert list(state)==[0xa5]*2+st+[0xa5]*2
                assert msg.raw[:-1]==b"\xa5"*3+bytes(block)+b"\xa5"*3
                checks+=1
            if index%512==0:print("basis",index,flush=True)
        abi=CT.CDLL(str(work/"abi.dylib")).pqf_check_abi
        abi.argtypes=[CT.c_void_p]*9;abi.restype=CT.c_int
        for offset in range(16):
            st=[rng.getrandbits(64) for _ in range(18)];block=rng.randbytes(288)
            state=CT.create_string_buffer(b"\xa5"*offset+b"".join(v.to_bytes(8,"little") for v in st)+b"\xa5"*16)
            out=CT.create_string_buffer(b"\xa5"*(offset+144+16));msg=CT.create_string_buffer(b"\xa5"*offset+block+b"\xa5"*16)
            assert abi(CT.cast(fn,CT.c_void_p),CT.byref(out,offset),CT.byref(state,offset),CT.byref(msg,offset),*([None]*5))==0
            assert out.raw[:-1]==b"\xa5"*offset+b"".join(v.to_bytes(8,"little") for v in compress(st,block))+b"\xa5"*16
            checks+=1
        st=[rng.getrandbits(64) for _ in range(18)];block=rng.randbytes(288)
        regions=[EndRegion(b"\xa5"*144),EndRegion(b"".join(v.to_bytes(8,"little") for v in st)),EndRegion(block)]
        try:
            fn(*(r.pointer for r in regions))
            assert regions[0].bytes()==b"".join(v.to_bytes(8,"little") for v in compress(st,block))
            assert regions[1].bytes()==b"".join(v.to_bytes(8,"little") for v in st) and regions[2].bytes()==block
            checks+=1
        finally:
            for r in regions:r.close()
    save(work/"correctness.json",dict(status="PASS",checks=checks,basis_bits=3456,assembly_sha256=sha(work/"compression.S"),model_sha256=sha(H/"next_wchain_v2_model.py")))
    run(work,"timing",[work/"runner",BASELINE/"hash-34/lib/libWChain-V2-1024.so",work/"candidate.dylib"])
    raw=json.loads((work/"timing.log").read_text())
    for batch in range(90):
        pair=[r for r in raw["records"] if r["batch"]==batch]
        assert len(pair)==2 and pair[0]["checksum"]==pair[1]["checksum"]
    stats={clock:{side:{metric:getter([r[clock]/4096 for r in raw["records"] if r["side"]==side])
                       for metric,getter in (("mean",statistics.mean),("median",statistics.median))}
                  for side in ("reference","candidate")} for clock in ("wall_ns","cpu_ns")}
    gain={clock:{m:100*(1-stats[clock]["candidate"][m]/stats[clock]["reference"][m])
                 for m in ("mean","median")} for clock in stats}
    save(work/"summary.json",dict(status="PASS",compression_only=True,stats=stats,reduction_percent=gain))
    print(json.dumps(gain,indent=2),flush=True)


if __name__=="__main__":main()
