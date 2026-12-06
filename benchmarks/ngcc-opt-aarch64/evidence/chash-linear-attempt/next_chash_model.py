"""Independent nibble recurrence, counter domains and complete C Hash model."""
SBOX=(1,4,0,12,3,2,5,11,10,8,6,15,7,9,13,14)
COL=(12,9,0,8,11,2)
RC=(0x243F6A88,0x85A308D3,0x13198A2E,0x03707344,0xA4093822,0x299F31D0,0x082EFA98,
    0xEC4E6C89,0x452821E6,0x38D01377,0xBE5466CF,0x34E90C6C,0xC0AC29B7,0xC97C50DD,
    0x3F84D5B5,0xB5470917,0x9216D5D9,0x8979FB1B,0xD1310BA6,0x98DFB5AC,0x2FFD72DB,
    0xD01ADFB7,0xB8E1AFED,0x6A267E96,0xBA7C9045,0xF12C7F99,0x24A19947,0xB3916CF7)


def xor(a,b):return bytes(x^y for x,y in zip(a,b))


def permute(data):
    assert len(data)==192
    rows=[[v for byte in data[i*32:(i+1)*32] for v in (byte>>4,byte&15)] for i in range(6)]
    for rc in RC:
        rows=[[SBOX[v] for v in row] for row in rows]
        for dst,src in ((3,2),(4,0),(5,1),(0,3),(1,4),(2,5),(3,1),(4,2),(5,0)):
            rows[dst]=[a^b for a,b in zip(rows[dst],rows[src])]
        rows=[[SBOX[v^c] for v in row] for row,c in zip(rows,COL)]
        for i,row in enumerate(rows):
            left,right=row[:32],row[32:]
            for n in (15,7,23,16):
                t=[a^b for a,b in zip(left,right)];t=t[n:]+t[:n]
                left=[a^b for a,b in zip(left,t)]
                right=[a^b for a,b in zip(right,t)];right=right[-1:]+right[:-1]
            rows[i]=left+right
        for k in range(8):rows[0][k]^=(rc>>(28-4*k))&15
    return bytes(row[k]*16+row[k+1] for row in rows for k in range(0,64,2))


def padded(message,bits,size):
    assert 0<=bits<=len(message)*8
    full,tail=divmod(bits,8);out=bytearray(size);out[:full]=message[:full]
    if tail:out[full]=message[full]&((255<<(8-tail))&255)
    out[full]|=128>>tail
    return bytes(out)


def apply(data,lane,index,feedforward):
    out=permute(data+bytes([lane])+(index&((1<<56)-1)).to_bytes(7,"big"))[:184]
    return xor(out,data) if feedforward else out


def digest(message,bits,width):
    assert width in (512,1024)
    if bits<1472:
        x=padded(message,bits,184);lane=3 if width==512 else 0x83
        return xor(apply(x,lane,1,False),apply(x,lane,2,False))[:width//8]
    iv=bytes(90)+width.to_bytes(2,"big")
    inject=1 if width==512 else 0x81;generate=2 if width==512 else 0x82
    feedforward=width==1024
    y=apply(iv+bytes(92),inject,0,feedforward);y=y[:92]+xor(y[92:],iv)
    blocks=padded(message,bits,((bits//736)+1)*92)
    for index,offset in enumerate(range(0,len(blocks),92),1):
        block=blocks[offset:offset+92]
        x=xor(y[:92],block)+y[92:];y=apply(x,inject,index,feedforward)
        y=y[:92]+xor(y[92:],block)
    return apply(y,generate,1,feedforward)[:width//8]


def xof(message,bits,width,size):
    assert width in (512,1024) and bits<1472 and size<(1<<24)
    x=padded(message,bits,184);lane=4 if width==512 else 0x84
    def value(index):
        ctr=bytes([lane])+size.to_bytes(3,"big")+b"\0"+index.to_bytes(3,"big")
        return permute(x+ctr)[:184]
    initial=value(0)
    return b"".join(xor(initial,value(i)) for i in range(1,(size+183)//184+1))[:size]
