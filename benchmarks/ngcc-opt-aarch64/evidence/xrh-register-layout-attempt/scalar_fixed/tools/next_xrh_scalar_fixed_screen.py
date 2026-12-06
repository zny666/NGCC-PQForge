"""Handwritten twenty-register XRH round; independent screening only."""
from next_pair import H, R, budget, run, save, sha
from next_small_hash_trial import BASELINE
import ctypes as CT
import random
import re
import sys
import json
import statistics
sys.path.insert(0,str(H.parent/"breadth-r04"))
from parent_xrh_oracle import permutation


def assembly():
    lines = ["#ifdef __APPLE__", "#define F _pqf_xrh_screen", "#else",
             "#define F pqf_xrh_screen", "#endif", ".text", ".p2align 4",
             ".globl F", "F:", "cmp w0, w1", "b.ge 9f", "sub sp, sp, #64"]
    for i in range(8,16,2):
        lines.append(f"stp d{i}, d{i+1}, [sp, #{(i-8)*8}]")
    for i in range(20):
        lines.append(f"ldr d{i}, [x2, #{i*8}]")
    lines += ["mov w4, #3", "udiv w5, w0, w4", "msub w5, w5, w4, w0",
              "add x3, x3, x0, lsl #3", "b 4f"]
    def op(name,d,*sources):
        lines.append(name+" "+", ".join(f"v{v}.16b" for v in (d,*sources)))
    def box(reg):
        a,b,c,d,e=reg
        op("eor",20,a,b); op("mvn",20,20)
        op("eor",21,c,e); op("orr",22,a,c)
        op("eor",23,d,20); op("and",24,b,e); op("eor",24,24,21)
        op("eor",25,a,e); op("and",26,d,21); op("and",27,c,23)
        op("eor",28,d,24)
        op("eor3",29,b,22,26); op("eor",30,28,27)
        op("orr",31,25,23); op("eor3",31,c,26,31)
        op("and",24,a,e); op("eor",22,22,24)
        op("orr",24,b,28); op("eor",22,22,24)
        op("and",25,25,20); op("and",21,e,21)
        op("eor3",20,25,21,27)
        for dest,source in zip(reg,(20,22,31,29,30)):
            op("mov",dest,source)
    def mds(reg):
        def xor(i,*js):
            op("eor3" if len(js)==2 else "eor",reg[i],reg[i],*(reg[j] for j in js))
        for i in range(5): xor(i,i+5)
        for i in range(10,15): xor(i,i+5)
        for i in range(5,10): xor(i,i+5)
        for i,js in ((15,(4,)),(16,(0,)),(17,(1,4)),(18,(2,)),(19,(3,))): xor(i,*js)
        op("eor",reg[6],reg[6],reg[9])
        reg[5:10]=[reg[9],reg[5],reg[6],reg[7],reg[8]]
        for i,js in ((10,(19,)),(11,(15,)),(12,(16,19)),(13,(17,)),(14,(18,))): xor(i,*js)
        for i in range(5): xor(i,i+5)
        for i in range(15,20): xor(i,i-15)
        for i in range(5,10): xor(i,i+5)
    def shift(reg,phase,inverse):
        nonlocal lines
        width=(4,16,64)[phase]
        for group in range(1,4):
            dist=group*width//4
            if inverse: dist=width-dist
            if width<64:
                mask=sum((((1<<width)-1)^((1<<dist)-1))<<i for i in range(0,64,width))
                lines.append(f"mov x6, #{mask&65535}")
                for part in range(1,4):
                    lines.append(f"movk x6, #{(mask>>(16*part))&65535}, lsl #{16*part}")
                lines.append("dup v22.2d, x6")
            for v in reg[group*5:group*5+5]:
                if width==16 and dist==8:
                    lines.append(f"rev16 v{v}.16b, v{v}.16b")
                else:
                    lines += [f"shl v20.2d, v{v}.2d, #{dist}",
                              f"ushr v21.2d, v{v}.2d, #{width-dist}"]
                    if width<64:
                        op("and",20,20,22); op("bic",21,21,22)
                    op("orr",v,20,21)
    lines += ["4:", "cmp w5, #1", "b.eq 2f", "cmp w5, #2", "b.eq 3f", "1:"]
    for phase,label in ((0,"1"),(1,"2"),(2,"3")):
        if phase: lines.append(label+":")
        reg=list(range(20))
        for i in range(0,20,5): box(reg[i:i+5])
        mds(reg)
        for i in range(0,20,5): box(reg[i:i+5])
        shift(reg,phase,False); mds(reg); shift(reg,phase,True)
        lines += ["ldr x6, [x3], #8", "dup v20.2d, x6"]
        op("eor",reg[0],reg[0],20)
        # The twice-renamed multiply is restored to canonical ordering.
        moves=[(i,reg[i]) for i in range(20) if i!=reg[i]]
        # Snapshot all five words before resolving the MUL permutation.
        for j,(dest,source) in enumerate(moves): op("mov",20+j,source)
        for j,(dest,source) in enumerate(moves): op("mov",dest,20+j)
        lines += ["add w0, w0, #1","cmp w0, w1","b.ge 8f",
                  f"mov w5, #{(phase+1)%3}",f"b {('2','3','1')[phase]}b" if phase==2 else f"b {('2','3','1')[phase]}f"]
    lines.append("8:")
    for i in range(20): lines.append(f"str d{i}, [x2, #{i*8}]")
    for i in range(8,16,2): lines.append(f"ldp d{i}, d{i+1}, [sp, #{(i-8)*8}]")
    lines += ["add sp, sp, #64","9:","ret"]
    return "\n".join(lines)+"\n"


def main():
    from next_xrh_scalar_fixed_asm import assembly
    work=H/"xrh-scalar-fixed-screen-01"
    work.mkdir()
    (work/"permutation.S").write_text(assembly())
    run(work,"compile-asm",["clang","-O2","-march=armv8.4-a+sha3","-dynamiclib",
                          work/"permutation.S","-o",work/"candidate.dylib"])
    run(work,"compile-runner",["clang","-O2",H/"next_xrh_micro.c","-o",work/"runner"])
    source=R/"vendor/ngcc/hash-28/XRH-1/Implementations/Reference_Implementation/XRH-1-512/CryptHash_AlgorithmInstance.c"
    constants=[int(x,16) for x in re.findall(r"0x([0-9a-f]+)ULL",source.read_text().split("ROUND_CONSTANTS[24] = {")[1].split("};")[0])]
    checks=0
    with budget.slot():
        lib=CT.CDLL(str(work/"candidate.dylib"))
        fn=lib.pqf_xrh_screen
        fn.argtypes=[CT.c_int,CT.c_int,CT.c_void_p,CT.c_void_p]
        rc=(CT.c_uint64*24)(*constants)
        rng=random.Random(0x58524890)
        states=[[0]*20,[(1<<64)-1]*20]+[[rng.getrandbits(64) for _ in range(20)] for _ in range(16)]
        for bit in range(1280):
            st=[0]*20; st[bit//64]=1<<(bit%64); states.append(st)
        for index,st in enumerate(states):
            intervals=[(0,1),(1,2),(2,3)] if index>=18 else [(0,0),(24,24),(0,1),(1,2),(2,3),(0,9),(9,18),(0,18),(0,24),(1,24),(2,24)]
            for first,last in intervals:
                expected=permutation(st,first,last,constants)
                buf=(CT.c_uint64*24)(*([0xa5]*2+st+[0xa5]*2))
                fn(first,last,CT.byref(buf,16),rc)
                assert list(buf)==[0xa5]*2+expected+[0xa5]*2,(index,first,last)
                checks+=1
    save(work/"correctness.json",dict(status="PASS",checks=checks,basis_bits=1280,assembly_sha256=sha(work/"permutation.S")))
    summaries={}
    for first,last in ((0,9),(9,18),(0,18),(0,24)):
        tag=f"timing-{first}-{last}"
        run(work,tag,[work/"runner",BASELINE/"hash-28/lib/libXRH-1-512.so",work/"candidate.dylib",first,last])
        raw=json.loads((work/(tag+".log")).read_text())
        for batch in range(30):
            pair=[r for r in raw["records"] if r["batch"]==batch]
            assert len(pair)==2 and pair[0]["state0"]==pair[1]["state0"]
        stats={clock:{side:{metric:getter([r[clock]/4096 for r in raw["records"] if r["side"]==side])
                       for metric,getter in (("mean",statistics.mean),("median",statistics.median))}
               for side in ("reference","candidate")} for clock in ("wall_ns","cpu_ns")}
        summaries[tag]=stats
    save(work/"summary.json",dict(status="PASS",direct_permutation_only=True,timings=summaries))
    print(json.dumps(summaries,indent=2),flush=True)


if __name__=="__main__": main()
