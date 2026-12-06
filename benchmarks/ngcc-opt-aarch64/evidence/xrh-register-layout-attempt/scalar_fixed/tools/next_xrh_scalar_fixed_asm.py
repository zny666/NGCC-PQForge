"""Liveness-scheduled scalar XRH with all twenty words in GPRs."""
import json
from next_pair import H


def fixed(first,last):
    ops=json.loads((H/"xrh-scalar-sbox-schedule.json").read_text())["operations"]
    outputs={"y"+str(i) for i in range(5)}
    pool=list(range(4,18))+list(range(19,30))
    canonical=pool[:20]
    lines=[f".p2align 4",f"fixed_{first}_{last}:","sub sp, sp, #96"]
    for i in range(19,31,2):lines.append(f"stp x{i}, x{i+1}, [sp, #{(i-19)*8}]")
    lines += [f"add x3, x3, #{first*8}"]
    for i,v in enumerate(canonical):lines.append(f"ldr x{v}, [x2, #{i*8}]")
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
    reg=canonical[:]
    for round_number in range(first,last):
        phase=round_number%3
        for _ in range(2):
            for start in range(0,20,5):
                reg[start:start+5]=box(reg[start:start+5],reg[:start]+reg[start+5:])
            if _==0:mds(reg)
        shift(reg,phase,False);mds(reg);shift(reg,phase,True)
        lines.append("ldr x30, [x3], #8");op("eor",reg[0],reg[0],30)
    for i,v in enumerate(reg):lines.append(f"str x{v}, [x2, #{i*8}]")
    for i in range(19,31,2):lines.append(f"ldp x{i}, x{i+1}, [sp, #{(i-19)*8}]")
    lines += ["add sp, sp, #96","ret"]
    return "\n".join(lines)+"\n"


def assembly():
    from next_xrh_scalar_asm import assembly as generic
    fallback=generic().replace("pqf_xrh_screen","pqf_xrh_generic")
    lines=["#ifdef __APPLE__","#define SCREEN _pqf_xrh_screen",
           "#define GENERIC _pqf_xrh_generic","#else",
           "#define SCREEN pqf_xrh_screen","#define GENERIC pqf_xrh_generic",
           "#endif",".text",".p2align 4",".globl SCREEN","SCREEN:"]
    for first,last in ((0,9),(9,18),(0,18),(0,24)):
        label=f"skip_{first}_{last}"
        lines += [f"cmp w0, #{first}",f"b.ne {label}",
                  f"cmp w1, #{last}",f"b.eq fixed_{first}_{last}",label+":"]
    lines += ["b GENERIC"]
    return fallback+"\n"+"\n".join(lines)+"\n"+"".join(
        fixed(first,last) for first,last in ((0,9),(9,18),(0,18),(0,24)))
