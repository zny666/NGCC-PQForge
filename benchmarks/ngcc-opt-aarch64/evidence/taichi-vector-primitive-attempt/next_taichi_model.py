from next_pair import budget
MASK64 = (1 << 64)-1

def rot(x, n, width=64):
    n %= width
    mask = (1 << width) - 1
    return ((x << n) | (x >> ((width - n) % width))) & mask

def taichi_model(words, b):
    state = [1,0,0,0,0,0,0]
    rc = []
    for _ in range(120):
        rc.append(sum(x<<n for x,n in zip(state,(0,2,3,6,13,28,59))))
        state = [state[6],state[0]^state[6],*state[1:6]]
    n1 = (0,1,2,4,3,5,6,7,13,14,15,16,15,18,11,20)
    n2 = (1,2,4,3,5,6,0,11,8,9,10,12,17,14,19,13)
    rotations = (8,0,0,0,0,0,23,62,35,14,48,1,57,63,58,22)
    cur = words[:]
    for r in range(12):
        linear = [0]*30
        for col in range(5):
            y = [cur[i*5+col] for i in range(6)]
            for a,c,n in zip(n1,n2,rotations):
                y.append(y[a] ^ rot(y[c],n))
            for row,n in enumerate((0,15,48,63,6,33)):
                linear[row*5+col] = rot(y[16+row],n)
        nxt = [0]*30
        for row in range(6):
            a0,a1,a2,a3,a4 = linear[row*5:row*5+5]
            t = (a1^(a0&a1)^a2^(a1&a2)^a3^(a3&a4),
                 MASK64^a1^(a0&a3)^(a1&a3)^a4^(a2&a4),
                 (a1&a2)^a3^(a2&a3)^a4^(a0&a4),
                 (a0&a2)^(a1&a3)^(a2&a3)^a4,
                 a0^(a2&a3)^(a1&a4))
            for col,value in enumerate(t):
                nxt[10*(row*5+col+1)%31-1] = value
        for j in range(5):
            nxt[j] ^= rc[(b-1)*60+5*r+j]
        cur = nxt
    return cur


def permute(data, b):
    assert len(data) == 240 and b in (1, 2)
    words = [int.from_bytes(data[i:i+8], "little") for i in range(0, 240, 8)]
    return b"".join(x.to_bytes(8, "little") for x in taichi_model(words, b))


def digest(msg, bits, width):
    assert width in (512, 768, 1024) and bits >= 0 and len(msg)*8 >= bits
    rate = 1920- width
    rw, cw = rate//64, width//64
    s, l, r = [0]*rw, [0]*cw, [0]*cw
    def step(block, domain):
        nonlocal s, l, r
        m = [int.from_bytes(block[i:i+8], "little") for i in range(0, rate//8, 8)]
        state = [x^y for x,y in zip(s, m)] + l[:]
        state[-1] ^= domain
        a = taichi_model(state, 1)
        b = a[rw:]
        state = a[:rw] + [x^y for x,y in zip(r, b)]
        state = taichi_model(state, 2)
        s, l = state[:rw], state[rw:]
        r = [x^y for x,y in zip(b, l)]
    full, rem = divmod(bits, rate)
    for i in range(full):
        step(msg[i*(rate//8):(i+1)*(rate//8)], 1)
    tail = bytearray(rate//8)
    chunk = msg[full*(rate//8):]
    tail[:rem//8] = chunk[:rem//8]
    if rem%8:
        tail[rem//8] = chunk[rem//8] & ((255 << (8-rem%8)) & 255)
    tail[rem//8] |= 128 >> (rem%8)
    if rem == rate-1:
        step(tail, 1)
        tail = bytearray(rate//8)
    tail[-1] |= 1
    step(tail, 2)
    output = b"".join(x.to_bytes(8, "little") for x in s)
    if width == 1024:
        step(bytes(rate//8), 3)
        output += b"".join(x.to_bytes(8, "little") for x in s)
    return output[:width//8]
