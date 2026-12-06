"""Whole WChain V1 compression, scalar persistent state, isolated screen."""
from next_pair import H, R, budget, run, save, sha
from next_small_hash_trial import BASELINE
import ctypes as CT
import random
import statistics
import json
import sys
sys.path.insert(0, str(H.parent/"breadth-r05"))
from parent_wchain_oracle import PI, ME, INDEX, ROT, compress


def assembly():
    # x3..11 state; x12..17,x19..21 nonlinear state; x22..24 scratch.
    a=[f"x{i}" for i in (12,13,14,15,16,17,19,20,21)]
    x=[f"x{i}" for i in range(3,12)]
    lines=["#ifdef __APPLE__","#define F _pqf_wchain_fused","#else",
           "#define F pqf_wchain_fused","#endif",".text",".p2align 4",
           ".globl F","F:","sub sp, sp, #208"]
    for i in range(19,25,2):
        lines.append(f"stp x{i}, x{i+1}, [sp, #{144+(i-19)*8}]")
    lines += ["stp x0, x1, [sp, #192]"]
    for i in range(18):
        lines += [f"ldr x22, [x2, #{i*8}]","rev x22, x22",f"str x22, [sp, #{i*8}]"]
    for i in range(9):
        lines.append(f"ldr {x[i]}, [x1, #{i*8}]")
    p2,p1=0,72
    def message(final=False):
        nonlocal lines
        for i,n in enumerate(ME):
            lines.append(f"ldr {a[i]}, [sp, #{p1+i*8}]")
            if n: lines.append(f"ror {a[i]}, {a[i]}, #{64-n}")
        for i in range(9):
            lines += [f"orn x22, {a[(i+1)%9]}, {a[(i+2)%9]}",
                      f"eor x22, x22, {a[i]}",
                      f"ldr x23, [sp, #{p2+i*8}]",
                      "eor x22, x22, x23",
                      f"eor {x[i]}, {x[i]}, x22"]
            if not final: lines.append(f"str x22, [sp, #{p2+i*8}]")
    for j,c in enumerate(PI):
        if j<2:
            for i in range(9):
                lines += [f"ldr x22, [sp, #{(p2 if j==0 else p1)+i*8}]",
                          f"eor {x[i]}, {x[i]}, x22"]
        else:
            message()
            p2,p1=p1,p2
        lines.append(f"mov x22, #{c}")
        for i in range(9):
            lines.append(f"eor {x[i]}, {x[i]}, x22, lsl #{i}")
        for i in range(9):
            lines += [f"orn {a[i]}, {x[(i+1)%9]}, {x[(i+2)%9]}",
                      f"eor {a[i]}, {a[i]}, {x[i]}"]
        for i,(idx,rot) in enumerate(zip(INDEX,ROT)):
            n=rot[0]
            lines.append(f"ror {x[i]}, {a[idx[0]]}, #{(64-n)%64}" if n else f"mov {x[i]}, {a[idx[0]]}")
            for k,n in zip(idx[1:],rot[1:]):
                lines.append(f"eor {x[i]}, {x[i]}, {a[k]}, ror #{(64-n)%64}")
    message(final=True)
    lines += ["ldp x0, x1, [sp, #192]"]
    for i in range(9):
        lines += [f"ldr x22, [x1, #{i*8}]",f"eor {x[i]}, {x[i]}, x22"]
    for i in range(9): lines.append(f"str {x[i]}, [x0, #{i*8}]")
    for i in range(19,25,2):
        lines.append(f"ldp x{i}, x{i+1}, [sp, #{144+(i-19)*8}]")
    lines += ["add sp, sp, #208","ret"]
    return "\n".join(lines)+"\n"


def main():
    work=H/"wchain-fused-screen-02";work.mkdir()
    (work/"compression.S").write_text(assembly())
    run(work,"compile-asm",["clang","-O2","-dynamiclib",work/"compression.S","-o",work/"candidate.dylib"])
    run(work,"compile-runner",["clang","-O2",H/"next_wchain_micro.c","-o",work/"runner"])
    rng=random.Random(0x57434891)
    cases=[([0]*9,bytes(144)),([(1<<64)-1]*9,bytes([255])*144)]
    cases += [([rng.getrandbits(64) for _ in range(9)],rng.randbytes(144)) for _ in range(100)]
    for bit in range(1728):
        state=[0]*9;block=bytearray(144)
        if bit<576: state[bit//64]=1<<(bit%64)
        else: block[(bit-576)//8]=1<<((bit-576)%8)
        cases.append((state,bytes(block)))
    with budget.slot():
        lib=CT.CDLL(str(work/"candidate.dylib"))
        fn=lib.pqf_wchain_fused;fn.argtypes=[CT.c_void_p]*3
        for index,(st,block) in enumerate(cases):
            expected=compress(st,block)
            for alias in (False,True):
                state=(CT.c_uint64*13)(*([0xa5]*2+st+[0xa5]*2))
                out=state if alias else (CT.c_uint64*13)(*([0xa5]*13))
                msg=(CT.c_ubyte*148).from_buffer_copy(b"\xa5"*2+block+b"\xa5"*2)
                fn(CT.byref(out,16),CT.byref(state,16),CT.byref(msg,2))
                assert list(out)==[0xa5]*2+expected+[0xa5]*2,(index,alias)
                if not alias: assert list(state)==[0xa5]*2+st+[0xa5]*2
                assert bytes(msg)==b"\xa5"*2+block+b"\xa5"*2
    save(work/"correctness.json",dict(status="PASS",checks=len(cases)*2,basis_bits=1728,assembly_sha256=sha(work/"compression.S")))
    run(work,"timing",[work/"runner",BASELINE/"hash-34/lib/libWChain-V1-512.so",work/"candidate.dylib"])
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


if __name__=="__main__": main()
