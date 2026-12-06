"""Integer LLH oracle; constants are frozen from the submitted parameter sets."""
import json

FAMILIES = ((4,9,18,23),(8,1,22,15),(12,17,6,3),
            (20,5,10,19),(0,21,14,11),(16,13,2,7))

def digest(message, bits, width, constants):
    mask = (1 << width) - 1
    state = [0]*23 + [bits]
    whole, tail = divmod(bits, 8)
    data = bytearray(message[:whole])
    if tail:
        value = message[whole] >> (8-tail)
        data.append(sum(((value >> i)&1) << (tail-1-i) for i in range(tail))
                    | ((255 << tail)&255))
    if len(data) % width:
        data.extend(b"\xff" * (width-len(data)%width))
    def permute(s):
        for rc in constants["rc"]:
            t = []
            for j in range(24):
                g, k = divmod(j, 4)
                x = s[j] ^ s[((g+2)%6)*4+k] ^ (
                    s[((g+1)%6)*4+k] & s[((g+3)%6)*4+k])
                t.append(x ^ mask if g in (0,1,3,4) else x)
            s = []
            for family in FAMILIES:
                total = 0
                for i in family:
                    total ^= t[i]
                s.extend(total ^ t[i] for i in family)
            s = [((x << n) | (x >> (width-n))) & mask
                 for x,n in zip(s, constants["sigma"])]
            s[23] ^= rc
        return s
    word_bytes = width//8
    for offset in range(0, len(data), width):
        prev = state[:]
        state = permute(state)
        for i in range(8,24):
            state[i] ^= prev[i]
        for i in range(8):
            begin = offset+i*word_bytes
            state[i] ^= int.from_bytes(data[begin:begin+word_bytes], "little")
    return b"".join(x.to_bytes(word_bytes, "little") for x in permute(state)[:8])
