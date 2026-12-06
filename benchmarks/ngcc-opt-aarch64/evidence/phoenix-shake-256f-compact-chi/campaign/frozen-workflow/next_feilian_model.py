"""Independent integer FEILIAN rounds, feedforward, length counter and output."""
MASK=(1<<64)-1
RC=(0x6a09e667f3bcc908,0xbb67ae8584caa73b,0x3c6ef372fe94f82b,0xa54ff53a5f1d36f1)
IV=(0x243f6a8885a308d3,0x13198a2e03707344,0xa4093822299f31d0,0x082efa98ec4e6c89,
    0x452821e638d01377,0xbe5466cf34e90c6c,0xc0ac29b7c97c50dd,0x3f84d5b5b5470917,
    0x9216d5d98979fb1b,0xd1310ba698dfb5ac,0x2ffd72dbd01adfb7,0xb8e1afed6a267e96,
    0xba7c9045f12c7f99,0x24a19947b3916cf7,0x0801f2e2858efc16,0x636920d871574e69)
def rotate(x,n):
    return ((x>>n)|(x<<(64-n)))&MASK
def layer(state):
    rows=[state[i:i+4] for i in range(0,16,4)]
    for c in range(4):
        a,b,v,d=[row[c] for row in rows]
        a=(a+b)&MASK; v=(v+d)&MASK
        d=rotate(d^a,8)
        v=(v+(d^rotate(d,5)^rotate(d,48)))&MASK
        b=rotate(b^v,63)
        a=(a+(b^rotate(b,11)^rotate(b,40)))&MASK
        for row,value in zip(rows,(a,b,v,d)): row[c]=value
    for r in range(1,4): rows[r]=rows[r][r:]+rows[r][:r]
    return [x for row in rows for x in row]
def permutation(state,message,flags,constants=None):
    if constants is None: constants=[RC[r:]+RC[:r] for r in range(4)]
    state=list(state)
    for group in (0,1,2,3,0):
        for round_index in range(4):
            for half in range(2):
                if round_index==0:
                    for c in range(4):
                        state[c]^=message[half*8+c]
                        state[8+c]^=message[half*8+4+c]
                state=layer(state)
            for c in range(4):
                state[4+c]^=constants[group][c]
                state[12+c]^=flags[c]
    return state
def digest(message,bits,strength):
    data=message[:(bits+7)//8]
    block_count=max(1,(bits+1023)//1024)
    data=data+b"\0"*(block_count*128-len(data))
    state=list(IV)
    for block in range(block_count):
        words=[int.from_bytes(data[block*128+i*8:block*128+(i+1)*8],"little") for i in range(16)]
        count=min((block+1)*1024,bits)
        flags=(strength,MASK if block==block_count-1 else 0,count>>64,count&MASK)
        transformed=permutation(state,words,flags)
        state=[a^b for a,b in zip(state,transformed)]
    return b"".join(x.to_bytes(8,"little") for x in state)[:strength//8]
