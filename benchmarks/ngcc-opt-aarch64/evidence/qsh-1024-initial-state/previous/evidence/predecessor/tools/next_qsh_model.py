MASK64 = (1 << 64)-1

def rot(x, n, width=64):
    n %= width
    mask = (1 << width) - 1
    return ((x << n) | (x >> ((width - n) % width))) & mask

def qsh_model(words, width, rounds):
    mask = (1 << width)-1
    cur = words[:]
    def idx(a,b,c): return 16*a+4*c+b
    def g(indices):
        a,b,c,d = [cur[i] for i in indices]
        a=(a+rot(b,1,width))&mask; d=rot(d^a,width//2,width)
        c=(c+rot(d,width//2-1,width))&mask; b=rot(b^c,width//2-4,width)
        a=(a+b)&mask; d=rot(d^a,width//4,width)
        c=(c+rot(d,width//4,width))&mask; b=rot(b^c,width//4-1,width)
        for i,x in zip(indices,(a,b,c,d)): cur[i]=x
    def along(kind):
        for a in range(4):
            for b in range(4):
                if kind==0: indices=[idx(k,a,b) for k in range(4)]
                elif kind==1: indices=[idx(k,(a+k)%4,b) for k in range(4)]
                else: indices=[idx(a,k,(b+k)%4) for k in range(4)]
                g(indices)
    for _ in range(rounds):
        for kind in (0,1,2): along(kind)
    along(0)
    return cur


def permute(data, rounds):
    assert len(data) == 512 and rounds >= 0
    words = [int.from_bytes(data[i:i+8], "little") for i in range(0,512,8)]
    return b"".join(x.to_bytes(8,"little") for x in qsh_model(words,64,rounds))


def digest(msg, bits, width):
    assert width in (512,768,1024) and bits >= 0 and len(msg)*8 >= bits
    w, rounds, iv = {512:(32,9,17),768:(64,18,1),1024:(64,18,7)}[width]
    mask, blockbits, wb = (1 << w)-1, 32*w, w//8
    def compress(h, m, flag):
        s = h[:32]+[(x+y)&mask for x,y in zip(h[32:],m)]
        s[0] ^= flag
        s = qsh_model(s,w,rounds)
        return [(x+y)&mask for x,y in zip(s[:32],m)]+s[32:]
    initial = [iv]+[0]*63
    h0 = compress(initial,[0]*32,0)
    total = bits+2*blockbits-bits%blockbits
    padded = bytearray(total//8)
    padded[:bits//8] = msg[:bits//8]
    if bits%8:
        padded[bits//8] = msg[bits//8] & ((255 << (8-bits%8))&255)
    padded[bits//8] |= 128 >> (bits%8)
    padded[-16:] = bits.to_bytes(16,"little")
    blocks = [[int.from_bytes(padded[j:j+wb],"little") for j in range(i,i+blockbits//8,wb)]
              for i in range(0,len(padded),blockbits//8)]
    chunks = [blocks[i:i+16] for i in range(0,len(blocks),16)]
    cvs = []
    for chunk in chunks:
        h = h0[:]
        for j, block in enumerate(chunk):
            flag = (1 if j == 0 else 0) | (2 if j == len(chunk)-1 else 0)
            if j == len(chunk)-1 and len(chunks) == 1:
                flag |= 8
            h = compress(h,block,flag)
        cvs.append(h[:16])
    def tree(vals, root=False):
        if len(vals) == 1:
            return vals[0]
        split = 1
        while split*2 < len(vals):
            split *= 2
        left, right = tree(vals[:split]), tree(vals[split:])
        return compress(h0,left+right,4|(8 if root else 0))[:16]
    return b"".join(x.to_bytes(wb,"little") for x in tree(cvs,True))[:width//8]
