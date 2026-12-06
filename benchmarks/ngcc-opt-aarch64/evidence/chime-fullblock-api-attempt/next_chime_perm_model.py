"""Independent CHIME row/word permutation model from the frozen C."""
import struct

MASK=(1<<64)-1
RC=(0x409AC7567F4A7C15,0xE2C34D9DFE94F82B,0x040BD3C37DDF743D,
    0xA670580AFD29F057,0xC9B8DE707C746C6D,0x6BE164B7FBBEE87B,
    0x8D29EAFD7B096495,0x2F167324FA53E0AF,0x515EF96A799E5CB5,
    0xF0877FD1F8E8D8DB,0x12CF8417783354ED,0xB4340A5EF77DD0F7,
    0xD67C908476C84D1D,0x79A516CBF612C92B,0x9BED9F31755D4535,
    0x3DDA2578F4A7C15F,0x5F02ABBE73F23D75,0xC14B31E5F33CB96B,
    0x60B3B62B7287359D,0x82F83C92F1D1B1B7)


def rol(x,n):
    return ((x<<n)|(x>>(64-n)))&MASK


def shuffle(row,order):
    result=[]
    for i in (0,2):
        words=[row[i]&0xffffffff,row[i]>>32,row[i+1]&0xffffffff,row[i+1]>>32]
        words=[words[j] for j in order]
        result.extend((words[0]|words[1]<<32,words[2]|words[3]<<32))
    return result


def permutation(data,n):
    s=[list(struct.unpack("<4Q",data[i:i+32])) for i in range(0,192,32)]
    for r in range(n):
        a0,a1,b0,b1,c0,c1=s
        b1=[x^y for x,y in zip(b1,shuffle(c1,(1,2,3,0)))]
        b0=[x^y for x,y in zip(b0,a1)]
        c0=[x^rol(y,29) for x,y in zip(c0,a0)]
        b1=[x^rol(y,31) for x,y in zip(b1,a1)]
        c1=[x^rol(y,13) for x,y in zip(c1,a0)]
        c0=[x^y for x,y in zip(c0,b1)]
        a0=[a0[i] for i in (3,0,1,2)]
        t=shuffle(c0,(2,3,0,1))
        c1=[x^y for x,y in zip(c1,shuffle(b1,(1,2,3,0)))]
        a1=[a1[i] for i in (2,3,0,1)]
        a0=[x^y for x,y in zip(a0,t)]
        a1=[x^y for x,y in zip(a1,shuffle(b0,(1,2,3,0)))]
        b1=[x^((y<<7)&MASK) for x,y in zip(b1,a0)]
        c1=[x^(y>>5) for x,y in zip(c1,a1)]
        s=[[x^RC[r] for x in a0],a1,b0,b1,c0,c1]
        triples=((0,2,4),(1,3,5)) if r%2==0 else ((0,3,5),(1,2,4))
        for ai,bi,ci in triples:
            a,b,c=s[ai],s[bi],s[ci]
            s[ai]=[x^((~y&MASK)&z) for x,y,z in zip(a,b,c)]
            s[bi]=[y^((~z&MASK)&x) for x,y,z in zip(a,b,c)]
            s[ci]=[z^((~x&MASK)&y) for x,y,z in zip(a,b,c)]
        order=(5,0,1,2,3,4) if (r//3)%2==0 else (1,2,3,4,5,0)
        s=[s[i] for i in order]
    return b"".join(struct.pack("<4Q",*row) for row in s)
