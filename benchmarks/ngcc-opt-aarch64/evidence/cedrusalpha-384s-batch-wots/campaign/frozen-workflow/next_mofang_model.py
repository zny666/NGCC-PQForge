"""Integer DM/MDP oracle directly transcribed from the reference definition."""
MASK = (1 << 64) - 1
RC = (0x24,0x3f,0x6a,0x88,0x85,0xa3,0x08,0xd3,0x13,0x19,0x8a,0x2e,0x03,0x70,0x73,0x44)
def rot(x,n): return ((x << n) | (x >> ((64-n)%64))) & MASK
def sbox(row):
    a,b,c=row
    a ^= b & c
    b ^= a & c
    c ^= a | b
    return [a,b,c]
def dm(state,keys):
    original=state[:]
    a,b=[keys[j:j+9] for j in (0,9)]
    state=[s^x^y for s,x,y in zip(state,a,b)]
    for r,rc in enumerate(RC):
        a[:3]=sbox(a[:3])
        b[:3]=sbox(b[:3])
        # Coordinates preserve the reference's two distinct permutations.
        a=[rot(a[j*3+(j+2*i)%3],n) for (i,j),n in zip(
            ((i,j) for i in range(3) for j in range(3)),(1,5,11,17,0,31,41,47,59))]
        b=[rot(b[((i+2*j)%3)*3+i],n) for (i,j),n in zip(
            ((i,j) for i in range(3) for j in range(3)),(3,7,19,43,53,61,0,29,37))]
        b[0]^=rc
        state=sum((sbox(state[i:i+3]) for i in (0,3,6)),[])
        t=[state[j]^state[j+3]^state[j+6] for j in range(3)]
        t=[t[2],t[2]^t[0],t[1]]
        state=[x^t[i%3] for i,x in enumerate(state)]
        shifts=(0,24,48,8,32,56,16,40,7) if r%2 else (0,3,6,9,12,15,18,21,24)
        state=[rot(x,n)^u^v for x,n,u,v in zip(state,shifts,a,b)]
    return [s^o for s,o in zip(state,original)]
def digest(message,bits,parameter,requested):
    length=((bits+1152)//1152)*144
    padded=bytearray(length)
    whole,tail=divmod(bits,8)
    padded[:whole]=message[:whole]
    padded[whole]=(message[whole] & (255 << (8-tail)) if tail else 0) | (128 >> tail)
    state=[0]*9
    state[8]={"MoFang-256":5,"MoFang-512":6,"MoFang-256-XOF":7}[parameter]
    for start in range(0,length,144):
        if start+144==length: state[8]^=1
        keys=[int.from_bytes(padded[i:i+8],"little") for i in range(start,start+144,8)]
        state=dm(state,keys)
    if parameter != "MoFang-256-XOF":
        return b"".join(x.to_bytes(8,"little") for x in state)[:32 if parameter=="MoFang-256" else 64]
    result=b""
    for i in range((requested+255)//256):
        if i: state[8]^=1; state=dm(state,keys)
        result+=b"".join(x.to_bytes(8,"little") for x in state[:4])
    result=bytearray(result[:(requested+7)//8])
    if result and requested%8: result[-1]&=255 << (8-requested%8)
    return bytes(result)
