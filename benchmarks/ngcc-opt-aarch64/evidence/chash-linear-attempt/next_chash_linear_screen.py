"""Further C Hash linear half-rotation simplification and table preload screen."""
from next_pair import H,budget,run,save,sha
from next_chash_fused_screen import assembly as fused,constants
from next_chash_model import permute
from next_guarded_region import EndRegion
import ctypes as CT
import random
import statistics
import json


def assembly():
    text=fused()
    start=text.index(".macro linear a,b,c,d,n")
    end=text.index(".endm",start)
    old=text[start:end]
    body=old.replace(".macro linear a,b,c,d,n\n","",1)
    optimized=r'''.macro linear a,b,c,d,n
.if \n == 16
    eor v25.16b, v\a\().16b, v\c\().16b
    eor v26.16b, v\b\().16b, v\d\().16b
    eor v\a\().16b, v\a\().16b, v26.16b
    eor v\b\().16b, v\b\().16b, v25.16b
    eor v27.16b, v\c\().16b, v26.16b
    eor v28.16b, v\d\().16b, v25.16b
    ext v\c\().16b, v28.16b, v27.16b, #15
    ext v\d\().16b, v27.16b, v28.16b, #15
.else
'''+body+".endif\n"
    text=text[:start]+optimized+text[end:]
    old="    mov w2, #28"
    text=text.replace(old,"    ldp q29, q30, [x3]\n    ldr q31, [x3, #32]\n"+old)
    for row,reg in enumerate((29,30,31)):
        old=f"    ldr q25, [x3, #{row*16}]\n"
        for state in range(row*4,row*4+4):
            old+=f"    tbl v{state}.16b, {{v25.16b}}, v{state}.16b\n"
        new="\n".join(f"    tbl v{state}.16b, {{v{reg}.16b}}, v{state}.16b" for state in range(row*4,row*4+4))+"\n"
        assert text.count(old)==1;text=text.replace(old,new)
    return text


def main():
    work=H/"chash-linear-screen-01";work.mkdir();prior=H/"chash-fused-screen-01"
    (work/"compression.S").write_text(assembly())
    run(work,"compile",["clang","-O2","-march=armv8.4-a+crypto+sha3","-dynamiclib",work/"compression.S","-o",work/"candidate.dylib"])
    rng=random.Random(0x43484154);checks=0
    with budget.slot():
        fn=CT.CDLL(str(work/"candidate.dylib")).pqf_chash_permute
        fn.argtypes=[CT.c_void_p]*2;fn.restype=None
        ref=CT.CDLL(str(prior/"oracle.dylib")).pqf_chash_reference
        ref.argtypes=[CT.c_void_p];ref.restype=None
        abi=CT.CDLL(str(prior/"abi.dylib")).pqf_check_abi
        abi.argtypes=[CT.c_void_p]*9;abi.restype=CT.c_int
        rc=CT.create_string_buffer(constants())
        for index in range(1536+100):
            if index<1536:
                data=bytearray(192);data[index//8]=1<<(index%8);data=bytes(data)
            else:data=rng.randbytes(192)
            expected=CT.create_string_buffer(data);ref(expected)
            buffer=CT.create_string_buffer(b"\xa5"*3+data+b"\xa5"*3)
            fn(CT.byref(buffer,3),rc)
            assert buffer.raw[:-1]==b"\xa5"*3+expected.raw[:192]+b"\xa5"*3,index
            if index>=1536 and index<1546:assert expected.raw[:192]==permute(data)
            checks+=1
        for offset in range(16):
            data=rng.randbytes(192);expected=CT.create_string_buffer(data);ref(expected)
            state=CT.create_string_buffer(b"\xa5"*offset+data+b"\xa5"*16)
            assert abi(CT.cast(fn,CT.c_void_p),CT.byref(state,offset),rc,*([None]*6))==0
            assert state.raw[:-1]==b"\xa5"*offset+expected.raw[:192]+b"\xa5"*16;checks+=1
        state=EndRegion(bytes(192));rcpage=EndRegion(constants())
        try:
            fn(state.pointer,rcpage.pointer)
            assert state.bytes()==permute(bytes(192)) and rcpage.bytes()==constants();checks+=1
        finally:state.close();rcpage.close()
    save(work/"correctness.json",dict(status="PASS",checks=checks,basis_bits=1536,assembly_sha256=sha(work/"compression.S")))
    run(work,"timing",[prior/"runner",prior/"candidate.dylib",work/"candidate.dylib",prior/"constants.bin"])
    raw=json.loads((work/"timing.log").read_text())
    for batch in range(90):
        pair=[r for r in raw["records"] if r["batch"]==batch]
        assert len(pair)==2 and pair[0]["checksum"]==pair[1]["checksum"]
    stats={clock:{side:{metric:getter([r[clock]/4096 for r in raw["records"] if r["side"]==side])
                       for metric,getter in (("mean",statistics.mean),("median",statistics.median))}
                  for side in ("current","candidate")} for clock in ("wall_ns","cpu_ns")}
    gains={clock:{m:100*(1-stats[clock]["candidate"][m]/stats[clock]["current"][m]) for m in ("mean","median")} for clock in stats}
    save(work/"summary.json",dict(status="PASS",compression_only=True,current_control="r98 fused tables",stats=stats,reduction_percent=gains))
    print(json.dumps(gains),flush=True)


if __name__=="__main__":main()
