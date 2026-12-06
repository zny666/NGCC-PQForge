"""Independent bit-level CHIME sponge and capacity-only feedforward model."""
from next_chime_perm_model import permutation
import struct


def digest(msg, bits, width):
    assert width in (512, 1024) and bits >= 0 and len(msg) >= (bits+7)//8
    rate = 512 if width == 512 else 448
    rounds = 15 if width == 512 else 20
    length = ((bits+2+rate-1)//rate)*rate
    padded = bytearray(length//8)
    padded[:bits//8] = msg[:bits//8]
    if bits % 8:
        padded[bits//8] = msg[bits//8] & (0xff << (8-bits%8))
    padded[bits//8] |= 0x80 >> (bits%8)
    padded[-1] |= 1
    state = [0]*24
    words = rate//64
    for base in range(0, len(padded), rate//8):
        last = base+rate//8 == len(padded)
        if width == 1024 and last:
            state[20] ^= 1
        old = state[:]
        for j, word in enumerate(struct.unpack("<"+"Q"*words, padded[base:base+rate//8])):
            state[j if width == 512 or j < 4 else j+1] ^= word
        state = list(struct.unpack("<24Q", permutation(struct.pack("<24Q", *state), rounds)))
        if width == 1024:
            for j in (4, *range(8,24)):
                state[j] ^= old[j]
    out = state[:8] if width == 512 else state[8:]
    return struct.pack("<"+"Q"*len(out), *out)
