"""Liveness-scheduled scalar XRH with all twenty words in GPRs."""
import json
from next_pair import H


def assembly():
    ops=json.loads((H/"xrh-scalar-sbox-schedule.json").read_text())["operations"]
    outputs={"y"+str(i) for i in range(5)}
    pool=list(range(4,18))+list(range(19,30))
    canonical=pool[:20]
    lines=["#ifdef __APPLE__","#define F _pqf_xrh_screen","#else",
           "#define F pqf_xrh_screen","#endif",".text",".p2align 4",
           ".globl F","F:","cmp w0, w1","b.ge 9f","sub sp, sp, #96"]
    for i in range(19,31,2):lines.append(f"stp x{i}, x{i+1}, [sp, #{(i-19)*8}]")
    lines += ["mov w25, #3","udiv w26, w0, w25","msub w25, w26, w25, w0",
              "add x3, x3, x0, lsl #3"]
    for i,v in enumerate(canonical):lines.append(f"ldr x{v}, [x2, #{i*8}]")
    lines += ["cmp w25, #1","b.eq 2f","cmp w25, #2","b.eq 3f","1:"]
    def op(name,d,*args):
        lines.append(name+" "+", ".join(f"x{r}" for r in (d,*args)))
    def box(reg,other):
        values=dict(zip("abcde",reg))
        for index,(dest,opcode,args) in enumerate(ops):
            needed=outputs|{a for _,_,aa in ops[index+1:] for a in aa}
            dead=[v for v in values if v not in needed]
            reuse=next((values[v] for v in dead),None)
            if reuse is None:
                reuse=next((v for v in pool if v not in other and v not in values.values()),None)
            assert reuse is not None,(index,values)
            op(opcode,reuse,*(values[v] for v in args))
            values={k:v for k,v in values.items() if k in needed}
            values[dest]=reuse
        return [values["y"+str(i)] for i in range(5)]
    def mds(reg):
        def xor(i,*js):
            for j in js:op("eor",reg[i],reg[i],reg[j])
        for i in range(5):xor(i,i+5)
        for i in range(10,15):xor(i,i+5)
        for i in range(5,10):xor(i,i+5)
        for i,js in ((15,(4,)),(16,(0,)),(17,(1,4)),(18,(2,)),(19,(3,))):xor(i,*js)
        op("eor",reg[6],reg[6],reg[9])
        reg[5:10]=[reg[9],reg[5],reg[6],reg[7],reg[8]]
        for i,js in ((10,(19,)),(11,(15,)),(12,(16,19)),(13,(17,)),(14,(18,))):xor(i,*js)
        for i in range(5):xor(i,i+5)
        for i in range(15,20):xor(i,i-15)
        for i in range(5,10):xor(i,i+5)
    def shift(reg,phase,inverse):
        width=(4,16,64)[phase]
        for group in range(1,4):
            dist=group*width//4
            if inverse:dist=width-dist
            mask=sum((((1<<width)-1)^((1<<dist)-1))<<i for i in range(0,64,width))
            for v in reg[group*5:group*5+5]:
                if width==64:
                    lines.append(f"ror x{v}, x{v}, #{64-dist}")
                else:
                    scratch=next(v for v in pool if v not in reg)
                    lines.extend([f"lsl x30, x{v}, #{dist}",
                                  f"and x30, x30, #{hex(mask)}",
                                  f"lsr x{scratch}, x{v}, #{width-dist}",
                                  f"and x{scratch}, x{scratch}, #{hex(((1<<64)-1)^mask)}",
                                  f"orr x{v}, x30, x{scratch}"])
    for phase in range(3):
        if phase:lines.append(f"{phase+1}:")
        reg=canonical[:]
        for _ in range(2):
            for start in range(0,20,5):
                reg[start:start+5]=box(reg[start:start+5],reg[:start]+reg[start+5:])
            if _==0:mds(reg)
        shift(reg,phase,False);mds(reg);shift(reg,phase,True)
        lines.append("ldr x30, [x3], #8");op("eor",reg[0],reg[0],30)
        pending={d:s for d,s in zip(canonical,reg) if d!=s}
        while pending:
            ready=next((d for d in pending if d not in pending.values()),None)
            if ready is not None:op("mov",ready,pending.pop(ready))
            else:
                dest=next(iter(pending));op("mov",30,dest)
                pending={d:(30 if s==dest else s) for d,s in pending.items()}
        lines += ["add w0, w0, #1","cmp w0, w1","b.ge 8f",
                  f"b {phase+2}f" if phase<2 else "b 1b"]
    lines.append("8:")
    for i,v in enumerate(canonical):lines.append(f"str x{v}, [x2, #{i*8}]")
    for i in range(19,31,2):lines.append(f"ldp x{i}, x{i+1}, [sp, #{(i-19)*8}]")
    lines += ["add sp, sp, #96","9:","ret"]
    return "\n".join(lines)+"\n"
