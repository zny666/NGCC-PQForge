"""Independent compact loop alternative; prior generators remain immutable."""
from next_pair import H, budget, run, save, sha
from next_wchain_v2_neon_screen import assembly as unrolled
from next_wchain_v2_model import PI,compress
from next_small_hash_trial import BASELINE
import ctypes as CT
import random
import json
import statistics


def assembly():
    text=unrolled()
    starts=[text.index(f"mov x4, #{c}\n") for c in PI]
    ends=[text.index("ins v8.d[1], x4\n",start)+len("ins v8.d[1], x4\n") for start in starts]
    inject_start=text.index("ldr q25, [sp, #0]\neor v0.16b")
    prefix=text[:inject_start]
    core=text[starts[0]:ends[0]].replace(f"mov x4, #{PI[0]}","ldrh w4, [x5], #2")
    assert all(text[start:end].replace(f"mov x4, #{c}",f"mov x4, #{PI[0]}")==text[starts[0]:ends[0]]
               for start,end,c in zip(starts,ends,PI))
    def dynamic(message):
        for i in range(9):
            message=message.replace(f"ldr q25, [sp, #{144+i*16}]",f"ldr q25, [x8, #{i*16}]")
            message=message.replace(f"ldr q26, [sp, #{i*16}]",f"ldr q26, [x7, #{i*16}]")
            message=message.replace(f"str q25, [sp, #{i*16}]",f"str q25, [x7, #{i*16}]")
        return message
    message=dynamic(text[ends[1]:starts[2]])
    final_start=ends[-1]
    final_end=text.index("ldr d25, [x1, #0]",final_start)
    final=dynamic(text[final_start:final_end])
    inject="\n".join(f"ldr q25, [x4, #{i*16}]\neor v{i}.16b, v{i}.16b, v25.16b" for i in range(9))+"\n"
    result=prefix+"""adr x5, L_v2_constants
mov w6, #24
mov x7, sp
add x8, sp, #144
L_v2_round:
cmp w6, #24
b.eq L_v2_first
cmp w6, #23
b.eq L_v2_second
"""+message+"""mov x4, x7
mov x7, x8
mov x8, x4
b L_v2_core
L_v2_first:
mov x4, x7
b L_v2_inject
L_v2_second:
mov x4, x8
L_v2_inject:
"""+inject+"L_v2_core:\n"+core+"""subs w6, w6, #1
b.ne L_v2_round
"""+final+text[final_end:]
    return result+".p2align 1\nL_v2_constants:\n.hword "+",".join(hex(c) for c in PI)+"\n"


def main():
    work=H/"wchain-v2-loop-screen-01";work.mkdir()
    (work/"compression.S").write_text(assembly())
    run(work,"compile-asm",["clang","-O2","-dynamiclib",work/"compression.S","-o",work/"candidate.dylib"])
    prior=H/"wchain-v2-neon-screen-01";rng=random.Random(0x57435633)
    with budget.slot():
        fn=CT.CDLL(str(work/"candidate.dylib")).pqf_wchain_v2_neon
        fn.argtypes=[CT.c_void_p]*3;fn.restype=None
        for case in range(3456+100):
            st=[0]*18;block=bytearray(288)
            if case<1152:st[case//64]=1<<(case%64)
            elif case<3456:block[(case-1152)//8]=1<<((case-1152)%8)
            else:st=[rng.getrandbits(64) for _ in range(18)];block[:]=rng.randbytes(288)
            state=(CT.c_uint64*18)(*st);source=CT.create_string_buffer(bytes(block))
            expected=compress(st,bytes(block))
            fn(state,state,source);assert list(state)==expected,case
    save(work/"correctness.json",dict(status="PASS",checks=3556,basis_bits=3456,assembly_sha256=sha(work/"compression.S")))
    run(work,"timing",[prior/"runner",BASELINE/"hash-34/lib/libWChain-V2-1024.so",work/"candidate.dylib"])
    raw=json.loads((work/"timing.log").read_text())
    for batch in range(90):
        pair=[r for r in raw["records"] if r["batch"]==batch]
        assert len(pair)==2 and pair[0]["checksum"]==pair[1]["checksum"]
    stats={clock:{side:{metric:getter([r[clock]/4096 for r in raw["records"] if r["side"]==side])
                       for metric,getter in (("mean",statistics.mean),("median",statistics.median))}
                  for side in ("reference","candidate")} for clock in ("wall_ns","cpu_ns")}
    gains={clock:{m:100*(1-stats[clock]["candidate"][m]/stats[clock]["reference"][m])
                  for m in ("mean","median")} for clock in stats}
    save(work/"summary.json",dict(status="PASS",compression_only=True,stats=stats,reduction_percent=gains))
    print(json.dumps(gains),flush=True)


if __name__=="__main__":main()
