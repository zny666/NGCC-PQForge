from pathlib import Path
import re
MASK32, MASK64 = (1 << 32)-1, (1 << 64)-1
SOURCE = Path('/Users/bytedance/dev/PQForge') / "vendor/ngcc/hash-27/Vedak/Implementations/Reference_Implementation/Vedak-1024/CryptHash_AlgorithmInstance.c"
text = SOURCE.read_text()
RC = [int(x, 16) for x in re.findall(r"0x([0-9a-fA-F]+)U", text.split("static const u32 RC[", 1)[1].split("};", 1)[0])]
SBOX = [int(x, 16) for x in re.findall(r"0x([0-9a-fA-F]+)", text.split("static const u8 S_BOX_8[", 1)[1].split("};", 1)[0])]
PI = list(map(int, re.findall(r"\d+", text.split("static const int PI[10][4] = {", 1)[1].split("};", 1)[0])))
ALPHA = list(map(int, re.findall(r"\d+", text.split("static const int ALPHA[10][4] = {", 1)[1].split("};", 1)[0])))
RHO = list(map(int, re.findall(r"\d+", text.split("static const int RHO[10] = {", 1)[1].split("};", 1)[0])))
assert len(RC) == 40 and len(SBOX) == 256 and len(PI) == len(ALPHA) == 40 and len(RHO) == 10
LINEAR = ((0,2,6,7,8),(2,4,5,8,9),(0,3,5,6,9),(1,4,5,6,7),(1,3,7,8,9),
    (0,1,2,5,7,9),(0,3,4,5,7,8),(2,3,4,6,7,9),(1,2,3,5,6,8),(0,1,4,6,8,9))

def rotate(x, bits):
    return ((x >> bits) | (x << ((32-bits) % 32))) & MASK32

def permute(state):
    for constant in RC:
        substituted = [sum(SBOX[(value >> (8*j)) & 255] << (8*j) for j in range(8)) for value in state]
        linear = [0]*40
        for column in range(4):
            for row, terms in enumerate(LINEAR):
                value = 0
                for term in terms:
                    value ^= substituted[4*term+column]
                linear[4*row+column] = value
        output = [0]*40
        for row in range(10):
            for column in range(4):
                value = linear[4*row+PI[4*row+column]]
                if ALPHA[4*row+column]:
                    value = ((value & MASK32) << 32) | (value >> 32)
                output[4*row+column] = (rotate(value >> 32, RHO[row]*4) << 32) | rotate(value & MASK32, RHO[row]*4)
        output[0] ^= constant << 32
        state = output
    return state

def digest(message, bits, outbits):
    rate = 2560-2*outbits
    padded_bits = ((bits+2+rate-1)//rate)*rate
    padded = bytearray(padded_bits//8)
    for index in range(bits):
        if message[index//8] & (128 >> (index % 8)):
            padded[index//8] |= 128 >> (index % 8)
    padded[bits//8] |= 128 >> (bits % 8)
    padded[-1] |= 1
    state = [0]*40
    for start in range(0, len(padded), rate//8):
        for word in range(rate//64):
            state[word] ^= int.from_bytes(padded[start+8*word:start+8*word+8], "big")
        state = permute(state)
    out = bytearray()
    while len(out) < outbits//8:
        for value in state[:rate//64]:
            out.extend(value.to_bytes(8, "big"))
        if len(out) < outbits//8:
            state = permute(state)
    return bytes(out[:outbits//8])
