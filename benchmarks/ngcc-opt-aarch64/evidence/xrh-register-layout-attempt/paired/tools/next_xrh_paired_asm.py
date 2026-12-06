"""Pair rows 0/2 and 1/3 throughout XRH; caller-saved SIMD only."""


def assembly():
    lines=["#ifdef __APPLE__","#define F _pqf_xrh_screen","#else",
           "#define F pqf_xrh_screen","#endif",".text",".p2align 4",
           ".globl F","F:","cmp w0, w1","b.ge 9f"]
    pool=list(range(8))+list(range(16,32))
    A=[0,1,2,3,4]; B=[16,17,18,19,20]
    for group,regs in ((0,A),(1,B)):
        for i,v in enumerate(regs):
            lines += [f"ldr d{v}, [x2, #{(group*5+i)*8}]",
                      f"ldr x6, [x2, #{((group+2)*5+i)*8}]",
                      f"ins v{v}.d[1], x6"]
    lines += ["mov w4, #3","udiv w5, w0, w4","msub w5, w5, w4, w0",
              "add x3, x3, x0, lsl #3","b 4f"]
    def op(name,d,*args):
        lines.append(name+" "+", ".join(f"v{r}.16b" for r in (d,*args)))
    def temp(a,b,count):
        return [v for v in pool if v not in a+b][:count]
    def box(reg,other):
        a,b,c,d,e=reg
        t=temp(reg,other,12)
        t0,t1,t2,t4,t5,ae,dt1,ct4,dt5,y3,y4,y2=t
        op("eor",t0,a,b);op("mvn",t0,t0)
        op("eor",t1,c,e);op("orr",t2,a,c)
        op("eor",t4,d,t0);op("and",t5,b,e);op("eor",t5,t5,t1)
        op("eor",ae,a,e);op("and",dt1,d,t1);op("and",ct4,c,t4)
        op("eor",dt5,d,t5)
        op("eor3",y3,b,t2,dt1);op("eor",y4,dt5,ct4)
        op("orr",y2,ae,t4);op("eor3",y2,c,dt1,y2)
        op("and",t5,a,e);op("eor",t2,t2,t5)
        op("orr",t5,b,dt5);op("eor",t2,t2,t5)
        op("and",ae,ae,t0);op("and",t1,e,t1)
        op("eor3",t0,ae,t1,ct4)
        return [t0,t2,y2,y3,y4]
    def ext(d,s): lines.append(f"ext v{d}.16b, v{s}.16b, v{s}.16b, #8")
    def ins(d,l,s,sl): lines.append(f"ins v{d}.d[{l}], v{s}.d[{sl}]")
    def mds(a,b):
        for i in range(5): op("eor",a[i],a[i],b[i])
        t=temp(a,b,6); scratch=t[5]
        # (A_hi, x*A_lo): GF(32) multiply is a plane permutation plus XOR.
        mul=[4,0,1,2,3]
        for i in range(5):
            ext(t[i],a[i]);ins(t[i],1,a[mul[i]],0)
        op("eor",scratch,a[1],a[4]);ins(t[2],1,scratch,0)
        for i in range(5): op("eor",b[i],b[i],t[i])
        # Multiply only B's low lane; all original B planes remain live.
        for i in range(5):
            op("mov",t[i],b[i]);ins(t[i],0,b[mul[i]],0)
        op("eor",scratch,b[1],b[4]);ins(t[2],0,scratch,0)
        b=t[:5]
        t=temp(a,b,6);scratch=t[5]
        # (B_lo, x*B_hi) combines the next two submitted XOR stages.
        for i in range(5):
            op("mov",t[i],b[i]);ins(t[i],1,b[mul[i]],1)
        op("eor",scratch,b[1],b[4]);ins(t[2],1,scratch,1)
        for i in range(5): op("eor",a[i],a[i],t[i])
        for i in range(5):
            ext(scratch,a[i]);op("eor",b[i],b[i],scratch)
        return a,b
    def const(v,lo,hi):
        nonlocal lines
        for gpr,value in ((6,lo),(7,hi)):
            value &= (1<<64)-1
            lines.append(f"mov x{gpr}, #{value&65535}")
            for part in range(1,4):
                lines.append(f"movk x{gpr}, #{(value>>(16*part))&65535}, lsl #{16*part}")
        lines += [f"dup v{v}.2d, x6",f"ins v{v}.d[1], x7"]
    def shift(a,b,phase,inverse):
        nonlocal lines
        width=(4,16,64)[phase]
        scratch=temp(a,b,5)
        left,right,mask,u,v=scratch
        for regs,groups in ((a,(0,2)),(b,(1,3))):
            ds=[g*width//4 for g in groups]
            if inverse: ds=[width-d if d else 0 for d in ds]
            const(left,*ds);const(right,*(d-width if d else -width for d in ds))
            masks=[sum((((1<<width)-1)^((1<<d)-1))<<i for i in range(0,64,width)) for d in ds]
            const(mask,*masks)
            for reg in regs:
                lines += [f"ushl v{u}.2d, v{reg}.2d, v{left}.2d",
                          f"ushl v{v}.2d, v{reg}.2d, v{right}.2d"]
                op("and",u,u,mask);op("bic",v,v,mask);op("orr",reg,u,v)
    # Canonical mapping at each phase boundary avoids entry-state ambiguity.
    canonicalA=A[:];canonicalB=B[:]
    lines += ["4:","cmp w5, #1","b.eq 2f","cmp w5, #2","b.eq 3f","1:"]
    for phase in range(3):
        if phase: lines.append(f"{phase+1}:")
        a=canonicalA[:];b=canonicalB[:]
        a=box(a,b);b=box(b,a)
        a,b=mds(a,b)
        a=box(a,b);b=box(b,a)
        shift(a,b,phase,False);a,b=mds(a,b);shift(a,b,phase,True)
        scratch=temp(a,b,1)[0]
        lines += ["ldr x6, [x3], #8",f"movi v{scratch}.2d, #0",f"ins v{scratch}.d[0], x6"]
        op("eor",a[0],a[0],scratch)
        pending={d:s for d,s in zip(canonicalA+canonicalB,a+b) if d!=s}
        while pending:
            ready=next((d for d in pending if d not in pending.values()),None)
            if ready is not None:
                op("mov",ready,pending.pop(ready))
            else:
                dest=next(iter(pending))
                scratch=next(v for v in pool if v not in pending and v not in pending.values())
                op("mov",scratch,dest)
                pending={d:(scratch if s==dest else s) for d,s in pending.items()}
        lines += ["add w0, w0, #1","cmp w0, w1","b.ge 8f",
                  f"b {phase+2}f" if phase<2 else "b 1b"]
    lines += ["8:"]
    for group,regs in ((0,canonicalA),(1,canonicalB)):
        for i,v in enumerate(regs):
            lines += [f"str d{v}, [x2, #{(group*5+i)*8}]",
                      f"umov x6, v{v}.d[1]",f"str x6, [x2, #{((group+2)*5+i)*8}]"]
    lines += ["9:","ret"]
    return "\n".join(lines)+"\n"
