"""Independent integer ARX, permutation-map, padding and capacity oracle."""
MASK = (1 << 64)-1
CYCLES = ((0,22,17,16,6,1),(2,29,28,18,13,12),(3,19),
          (4,26,21,20,10,5),(7,23),(8,30,25,24,14,9),(11,27),(15,31))
RATES = {256:216,384:200,512:184,768:152,1024:120}

def digest(message,bits,width,constants):
    rate = RATES[width]
    rate_words = rate//8
    s = [0]*32
    def rot(x,n):
        return ((x << n)|(x >> (64-n))) & MASK
    def sigma(state):
        previous = state[:]
        for cycle in CYCLES:
            for a,b in zip(cycle, cycle[1:]+cycle[:1]):
                state[a] = previous[b]
    def block(data,last):
        cap = s[rate_words:]
        for i in range(rate_words):
            s[i] ^= int.from_bytes(data[8*i:8*i+8],"little")
        if last:
            s[31] ^= 1 << 63
        for rc0,rc1 in zip(constants["rc0"],constants["rc1"]):
            for i in range(0,32,4):
                r0,r1,r2,r3,r4,r5 = (36,54,45,44,18,9) if i < 16 else (56,46,54,34,19,51)
                a,b,c,d = s[i:i+4]
                a = (a+b)&MASK
                d = rot(d^a,r0)
                a = rot(a,r4) ^ (rc0 if i < 16 else rc1)
                c = (c+d)&MASK
                b = rot(b^c,r1)
                c = rot(c,r5)
                a = (a+b)&MASK
                d = rot(d^a,r2)
                c = (c+d)&MASK
                b = rot(b^c,r3)
                s[i:i+4] = a,b,c,d
            sigma(s)
            for i in range(0,32,4):
                total = s[i]^s[i+1]^s[i+2]^s[i+3]
                for j in range(i,i+4):
                    s[j] ^= total
            sigma(s)
        for i,x in enumerate(cap,rate_words):
            s[i] ^= x
    whole,tail = divmod(bits,8)
    offset = 0
    while whole-offset >= rate:
        block(message[offset:offset+rate],False)
        offset += rate
    final = bytearray(message[offset:whole])
    final.append(((message[whole] & ((255 << (8-tail))&255)) | (128 >> tail)) if tail else 1)
    final.extend(b"\0"*(rate-len(final)))
    block(final,True)
    return b"".join(x.to_bytes(8,"little") for x in s[32-width//64:])
