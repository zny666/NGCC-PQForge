"""Independent word-level QILIN round and public sponge model."""
MASK = (1 << 64)-1
RC = (0x1027fd7, 0x1027fd6, 0x1027fd5, 0x1027fd3, 0x1027fc6, 0x1027f95,
      0x1027f53, 0x1027ec6, 0x1027d95, 0x1027b53, 0x10276c6, 0x1026d95,
      0x1025b53, 0x10236c6, 0x1006d95, 0x25b52)
LEFT = (5,2,4,1,6,3,0,7,10,11,14,8,16,12,9,13,11,8,18,19,20,24,22,25,23,21,26,27)
RIGHT = (2,4,1,6,3,0,7,5,12,9,13,15,17,18,19,20,21,22,23,24,24,22,25,23,21,26,27,20)
ROT = (0,0,0,0,0,0,1,39,23,18,46,54,5,15,26,33,46,44,9,30,0,0,0,0,0,0,1,39)


def rotate(x, n):
    return x if n == 0 else ((x << n) | (x >> (64-n))) & MASK


def permute(data, rounds):
    assert len(data) == 392 and 0 <= rounds <= 16
    words = [int.from_bytes(data[i:i+8], "little") for i in range(0, 392, 8)]
    cur = [words[i*7:(i+1)*7] for i in range(7)]
    for r in range(rounds):
        expanded = [v[:] for v in cur]
        for a, b, n in zip(LEFT, RIGHT, ROT):
            expanded.append([x ^ rotate(y, n) for x, y in zip(expanded[a], expanded[b])])
        linear = [[expanded[i+28][(j-i)%7] for j in range(7)] for i in range(7)]
        out = [[0]*7 for _ in range(7)]
        for i, y in enumerate(linear):
            t = ((y[1]&y[2])^y[0], (y[2]|y[3])^y[1], (y[3]&y[4])^y[2],
                 (y[4]|y[5])^y[3], (y[5]&y[6])^y[4], ((~y[6])&y[0])^y[5],
                 (y[0]|y[1])^y[6])
            values = ((t[0]&t[5])^t[2], (t[5]|t[3])^t[0], (t[3]&t[1])^t[5],
                      (t[1]|t[6])^t[3], (t[6]&t[4])^t[1], ((~t[4])&t[2])^t[6],
                      (t[2]|t[0])^t[4])
            for j, value in enumerate(values):
                out[(i+j)%7][j] = value & MASK
        out[0][0] ^= RC[r]
        cur = out
    return b"".join(v.to_bytes(8, "little") for row in cur for v in row)


def digest(msg, bits, width):
    assert width in (512,768,1024) and len(msg) == (bits+7)//8
    rate = 3136-2*width
    rounds = {512:12,768:14,1024:16}[width]
    state = bytes(392)
    def absorb(block):
        nonlocal state
        words = [int.from_bytes(state[i:i+8], "little") for i in range(0,392,8)]
        for j in range(rate//64):
            words[(j%7)*7+j//7] ^= int.from_bytes(block[j*8:j*8+8], "little")
        state = permute(b"".join(v.to_bytes(8, "little") for v in words), rounds)
    offset = 0
    while offset+rate <= bits:
        absorb(msg[offset//8:(offset+rate)//8])
        offset += rate
    rest = bits-offset
    block = bytearray(rate//8)
    block[:(rest+7)//8] = msg[offset//8:]
    if rest%8:
        block[rest//8] &= (0xff << (8-rest%8)) & 255
    block[rest//8] |= 1 << (7-rest%8)
    if rest+1 == rate:
        absorb(block)
        block = bytearray(rate//8)
    block[-1] |= 1
    absorb(block)
    return b"".join(state[((j%7)*7+j//7)*8:((j%7)*7+j//7+1)*8] for j in range(width//64))
