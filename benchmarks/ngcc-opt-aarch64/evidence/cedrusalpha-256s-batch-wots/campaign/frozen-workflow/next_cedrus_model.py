"""Independent integer SM3 and raw-byte CEDRUS-256 WOTS leaf model."""
MASK=(1<<32)-1
IV=(0x7380166f,0x4914b2b9,0x172442d7,0xda8a0600,
    0xa96f30bc,0x163138aa,0xe38dee4d,0xb0fb0e4e)

def rol(x,n):
    n%=32
    return ((x<<n)|(x>>(32-n)))&MASK

def compress(state,block):
    w=[int.from_bytes(block[i:i+4],"big") for i in range(0,64,4)]
    for j in range(16,68):
        x=w[j-16]^w[j-9]^rol(w[j-3],15)
        w.append((x^rol(x,15)^rol(x,23)^rol(w[j-13],7)^w[j-6])&MASK)
    a,b,c,d,e,f,g,h=state
    for j in range(64):
        ss1=rol((rol(a,12)+e+rol(0x79cc4519 if j<16 else 0x7a879d8a,j))&MASK,7)
        ss2=ss1^rol(a,12)
        ff=(a^b^c) if j<16 else ((a&b)|(a&c)|(b&c))
        gg=(e^f^g) if j<16 else ((e&f)|((~e)&g))
        tt1=(ff+d+ss2+(w[j]^w[j+4]))&MASK
        tt2=(gg+h+ss1+w[j])&MASK
        a,b,c,d=tt1,a,rol(b,9),c
        e,f,g,h=tt2^rol(tt2,9)^rol(tt2,17),e,rol(f,19),g
    return [x^y for x,y in zip(state,(a,b,c,d,e,f,g,h))]

def digest(message):
    bits=len(message)*8
    padded=message+b"\x80"
    padded+=b"\0"*((56-len(padded))%64)+bits.to_bytes(8,"big")
    state=list(IV)
    for offset in range(0,len(padded),64): state=compress(state,padded[offset:offset+64])
    return b"".join(x.to_bytes(4,"big") for x in state)

def leaf(pub,secret,index,sign_leaf,steps,leaf_addr,pk_addr,signature,limits=None):
    n=len(pub)
    assert n in (20,32) and len(secret)==n
    chains=len(limits) if limits is not None else 40 if n==20 else 64
    assert len(steps)==chains and len(signature)==chains*n
    address=bytearray(leaf_addr)
    pk_address=bytearray(pk_addr)
    address[23]=pk_address[23]=index&255
    endpoints=[]
    result=bytearray(signature)
    limits=[7,7]+[15]*(chains-2) if limits is None else limits
    for chain,top in enumerate(limits):
        address[27],address[31],address[19]=chain,0,5
        value=digest(pub+address+secret)[:n]
        address[19]=0
        for k in range(top+1):
            if index==sign_leaf and k==steps[chain]:
                result[chain*n:(chain+1)*n]=value
            if k==top: break
            address[31]=k
            value=digest(pub+address+value)[:n]
        endpoints.append(value)
    pk=b"".join(endpoints)
    return digest(pub+pk_address+pk)[:n],bytes(result),bytes(address),bytes(pk_address),pk

if __name__=="__main__":
    assert digest(b"abc").hex()=="66c7f0f462eeedd9d1f2d46bdc10e4e24167c4875cf2f7a2297da02b8f4ba8e0"
    assert digest(b"abcd"*16).hex()=="debe9ff92275b8a138604889c18e5a4d6fdb70e5387e5765293dcba39c0c5732"
    print("SM3 known answers PASS")
