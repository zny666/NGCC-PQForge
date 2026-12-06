"""Independent integer oracle for LLH32 permutation and bit-tail encoding."""
MASK=(1<<32)-1
SIGMA=(3,16,13,26,8,29,2,23,21,18,31,28,10,15,4,9,7,20,17,30,12,1,6,27)
RC=(0xB7E15162,0x8AED2A6A,0xBF715880,0x9CF4F3C7,0x62E7160F,0x38B4DA56,0xA784D904,0x5190CFEF,
    0x324E7738,0x926CFBE5,0xF4BF8D8D,0x8C31D763,0xDA06C80A,0xBB1185EB,0x4F7C7B57,0x57F59584)
FAMILIES=((4,9,18,23),(8,1,22,15),(12,17,6,3),(20,5,10,19),(0,21,14,11),(16,13,2,7))
SIGMA64=(2,25,20,51,15,40,37,6,36,63,62,33,1,30,31,4,38,5,8,47,19,52,57,34)
RC64=tuple(int(x,16) for x in (
    "B7E151628AED2A6A","BF7158809CF4F3C7","62E7160F38B4DA56","A784D9045190CFEF",
    "324E7738926CFBE5","F4BF8D8D8C31D763","DA06C80ABB1185EB","4F7C7B5757F59584",
    "90CFD47D7C19BB42","158D9554F7B46BCE","D55C4D79FD5F24D6","613C31C3839A2DDF",
    "8A9A276BCFBFA1C8","77C56284DAB79CD4","C2B3293D20E9E5EA","F02AC60ACC93ED87",
    "4422A52ECB238FEE","E5AB6ADD835FD1A0","753D0A8F78E537D2","B95BB79D8DCAEC64",
    "2C1E9F23B829B5C2","780BF38737DF8BB3","00D01334A0D0BD86","45CBFA73A6160FFE"))
def permutation(state,rounds=None,width=32):
    mask=(1<<width)-1
    sigma,constants=(SIGMA,RC) if width==32 else (SIGMA64,RC64)
    if rounds is None: rounds=len(constants)
    state=state[:]
    for rc in constants[:rounds]:
        t=[]
        for j in range(24):
            group,offset=divmod(j,4)
            x=state[j]^state[((group+2)%6)*4+offset]^(state[((group+1)%6)*4+offset]&state[((group+3)%6)*4+offset])
            t.append(x^mask if group in (0,1,3,4) else x)
        state=[]
        for family in FAMILIES:
            allxor=0
            for i in family: allxor^=t[i]
            state.extend(allxor^t[i] for i in family)
        state=[((x<<n)|(x>>(width-n)))&mask for x,n in zip(state,sigma)]
        state[23]^=rc
    return state
def digest(message,bits,width=32):
    whole,tail=divmod(bits,8)
    data=bytearray(message[:whole])
    if tail:
        value=message[whole]>>(8-tail)
        reversed_bits=sum(((value>>i)&1)<<(tail-1-i) for i in range(tail))
        data.append(reversed_bits|((255<<tail)&255))
    state=[0]*24
    if width==32: state[22]=bits&MASK; state[23]=(bits>>32)&MASK
    else: state[23]=bits
    if len(data)%width: data.extend(b"\xff"*(width-len(data)%width))
    word_bytes=width//8
    for start in range(0,len(data),width):
        previous=state[:]
        state=permutation(state,width=width)
        for i in range(8,24): state[i]^=previous[i]
        for i in range(8): state[i]^=int.from_bytes(data[start+i*word_bytes:start+(i+1)*word_bytes],"little")
    return b"".join(x.to_bytes(word_bytes,"little") for x in permutation(state,width=width)[:8])
