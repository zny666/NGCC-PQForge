"""Independent arbitrary-precision CHAMP matrix product and element inverses."""


def digest(msg, bits, width):
    assert width in (512, 1024) and bits >= 0 and len(msg) >= (bits+7)//8
    field_bits = width//4
    p = (1 << field_bits) - (15449 if width == 512 else 36113)
    a, b = (p-2, 4, 1, p-3), (p-5, p-6, 2, 2)
    state = (1, 0, 0, 1)
    for bit in range(bits):
        y = b if (msg[bit//8] >> (7-bit%8)) & 1 else a
        x = state
        state = ((x[0]*y[0]+x[2]*y[1]) % p,
                 (x[1]*y[0]+x[3]*y[1]) % p,
                 (x[0]*y[2]+x[2]*y[3]) % p,
                 (x[1]*y[2]+x[3]*y[3]) % p)
    return b"".join(pow(value, p-2, p).to_bytes(field_bits//8, "little") for value in state)
