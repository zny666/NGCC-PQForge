#!/usr/bin/env python3
"""Generate qsh.S: QuantaSylva G_along (ChaCha-style ARX quarter-round over 16
quadruples) + apply_plane (vrgather). w=64 (e64 m4) and w=32 (e32 m2).
G_along axis0: a=s[0..15],b=s[16..31],c=s[32..47],d=s[48..63] (contiguous).
axis1: strided (stride 4 words), word k offset k. Quarter-round constants:
s1=1,s2=w/2-1,s3=0,s4=w/4; t1=w/2,t2=w/2-4,t3=w/4,t4=w/4-1.
rotl(x,r,w)=vror by (w-r)%w. Run: python3 gen_qsh.py > qsh.S"""
L=[]
def e(s): L.append("    "+s)

def quarter(sew, lmul, a,b,c,d,tmp,mask, w):
    s1,s2,s3,s4=1,w//2-1,0,w//4
    t1,t2,t3,t4=w//2,w//2-4,w//4,w//4-1
    if w==64:
        def ror(dst,src,r):
            rr=(w-r)%w
            if rr==0:
                if dst!=src: e(f"vmv.v.v v{dst}, v{src}")
            else:
                e(f"vror.vi v{dst}, v{src}, {rr}")
        def addm(dst,x,y):
            e(f"vadd.vv v{dst}, v{x}, v{y}")
    else:
        # w=32: values are 32-bit in uint64 words; rotl32 via shifts + mask.
        # rot_tmp = v4 (m4). mask = v28.
        def ror(dst,src,r):
            rr=r%w
            if rr==0:
                if dst!=src: e(f"vmv.v.v v{dst}, v{src}")
                e(f"vand.vv v{dst}, v{dst}, v{mask}")
            else:
                e(f"vsll.vi v4, v{src}, {rr}")
                e(f"vsrl.vi v{dst}, v{src}, {w-rr}")
                e(f"vor.vv v{dst}, v{dst}, v4")
                e(f"vand.vv v{dst}, v{dst}, v{mask}")
        def addm(dst,x,y):
            e(f"vadd.vv v{dst}, v{x}, v{y}")
            e(f"vand.vv v{dst}, v{dst}, v{mask}")
    ror(tmp,b,s1); addm(a,a,tmp)
    e(f"vxor.vv v{d}, v{d}, v{a}"); ror(d,d,t1)
    ror(tmp,d,s2); addm(c,c,tmp)
    e(f"vxor.vv v{b}, v{b}, v{c}"); ror(b,b,t2)
    ror(tmp,b,s3); addm(a,a,tmp)
    e(f"vxor.vv v{d}, v{d}, v{a}"); ror(d,d,t3)
    ror(tmp,d,s4); addm(c,c,tmp)
    e(f"vxor.vv v{b}, v{b}, v{c}"); ror(b,b,t4)

def galong(w):
    sew,lmul,vl=("e64","m4",16)
    vw="64"
    suf="64" if w==64 else "32"
    L.append(f".globl pqf_qsh_galong{suf}\n.type pqf_qsh_galong{suf}, @function\npqf_qsh_galong{suf}:")
    e(f"vsetivli zero, {vl}, {sew}, {lmul}, ta, ma")
    # a=v8,b=v12,c=v16,d=v20,tmp=v24,mask=v28
    e("beqz a1, .Lax0_"+suf)
    # axis1: strided loads, stride 4 words
    ws=8
    e(f"li t0, {4*ws}")
    for k,base in ((0,8),(1,12),(2,16),(3,20)):
        e(f"addi t1, a0, {k*ws}")
        e(f"vlse{vw}.v v{base}, (t1), t0")
    if w==32:
        e("li t2, 0xffffffff"); e("vmv.v.x v28, t2")
        quarter(sew,lmul,8,12,16,20,24,28,w)
    else:
        quarter(sew,lmul,8,12,16,20,24,None,w)
    for k,base in ((0,8),(1,12),(2,16),(3,20)):
        e(f"addi t1, a0, {k*ws}")
        e(f"vsse{vw}.v v{base}, (t1), t0")
    e("ret")
    e(".Lax0_"+suf+":")
    # axis0: contiguous blocks of 16 words
    blk=16*ws
    for k,base in ((0,8),(1,12),(2,16),(3,20)):
        e(f"addi t1, a0, {k*blk}")
        e(f"vle{vw}.v v{base}, (t1)")
    if w==32:
        e("li t2, 0xffffffff"); e("vmv.v.x v28, t2")
        quarter(sew,lmul,8,12,16,20,24,28,w)
    else:
        quarter(sew,lmul,8,12,16,20,24,None,w)
    for k,base in ((0,8),(1,12),(2,16),(3,20)):
        e(f"addi t1, a0, {k*blk}")
        e(f"vse{vw}.v v{base}, (t1)")
    e("ret")
    L.append(f".size pqf_qsh_galong{suf}, .-pqf_qsh_galong{suf}")

def plane():
    L.append(".globl pqf_qsh_plane\n.type pqf_qsh_plane, @function\npqf_qsh_plane:")
    e("/* a0=s, a1=dir, a2=plane, a3=index table (uint64[64]) */")
    e("/* e64 m8 VLMAX=32 at VLEN=256; the plane permutation preserves the")
    e(" * low/high 32-word halves, so gather each half separately. */")
    e("li t0, 32"); e("vsetvli zero, t0, e64, m8, ta, ma")
    e("vle64.v v16, (a0)")
    e("vle64.v v24, (a3)")
    e("vrgather.vv v8, v16, v24")
    e("vse64.v v8, (a0)")
    e("addi t1, a0, 256")
    e("addi t2, a3, 256")
    e("vle64.v v16, (t1)")
    e("vle64.v v24, (t2)")
    e("li t3, 32")
    e("vsub.vx v24, v24, t3")
    e("vrgather.vv v8, v16, v24")
    e("vse64.v v8, (t1)")
    e("ret")
    L.append(".size pqf_qsh_plane, .-pqf_qsh_plane")

L.append("/* QuantaSylva RVV kernels (generated). ARX quarter-round + plane vrgather. */")
L.append(".text\n.balign 4")
galong(64); galong(32); plane()
L.append('.section .note.GNU-stack,"",@progbits')
print("\n".join(L))
