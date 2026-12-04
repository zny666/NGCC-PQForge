"""Independent Mozi GF(16) matrix model over 128-bit bit planes."""
import ctypes as C
import hashlib
import random

MASK = (1 << 128) - 1
RHO = ((0,14,20,22),(0,13,68,91),(0,27,42,106),(0,32,48,80))
RCON = (0x24,0x3f,0x6a,0x88,0x85,0xa3,0x08,0xd3,0x13,0x19,0x8a,0x2e,
        0x03,0x70,0x73,0x44,0xa4,0x09,0x38,0x22,0x29,0x9f,0x31,0xd0)
MDS = ((4,6,1,1),(1,3,5,7),(1,1,4,6),(5,7,1,3))


def field_product(planes, coefficient):
    result = [0]*4
    power = list(planes)
    while coefficient:
        if coefficient & 1:
            result = [a^b for a,b in zip(result,power)]
        coefficient >>= 1
        carry = power[3]
        power = [carry,power[0]^carry,power[1],power[2]]
    return result


def oracle(data, rounds, constants):
    words = [int.from_bytes(data[i:i+16],"little") for i in range(0,256,16)]
    for r in range(rounds):
        columns = []
        for y in range(4):
            a,b,c,d = (words[4*x+y] for x in range(4))
            t = (d&c)^b
            u = (c|b)^a
            columns.append([(t&a)^d,u,(u&d)^c,t])
        mixed = []
        for row in MDS:
            result = [0]*4
            for coefficient,column in zip(row,columns):
                result = [a^b for a,b in zip(result,field_product(column,coefficient))]
            mixed.append(result)
        words = []
        for x in range(4):
            for y in range(4):
                n = RHO[r%4][y]
                v = mixed[y][x]
                words.append(((v>>n)|(v<<(128-n)))&MASK)
        words[15] ^= constants[r]
    return b"".join(v.to_bytes(16,"little") for v in words)


def validate(module, trials=12):
    lib = C.CDLL(str(module))
    fn = lib.pqf_mozi
    fn.argtypes = [C.c_void_p,C.c_int,C.c_void_p]
    fn.restype = None
    rng = random.Random(0x4d4f5a495232)
    checks = 0
    transcript = hashlib.sha256()

    def check(data,rounds,offset,values):
        nonlocal checks
        constants = (C.c_uint64*24)(*values)
        old_constants = bytes(constants)
        expected = oracle(data,rounds,values)
        prefix = 32+offset
        raw = bytearray(b"\xa5"*prefix+data+b"\xa5"*32)
        buf = (C.c_ubyte*len(raw)).from_buffer(raw)
        fn(C.addressof(buf)+prefix,rounds,constants)
        assert raw[:prefix] == b"\xa5"*prefix
        assert raw[prefix+256:] == b"\xa5"*32
        assert bytes(raw[prefix:prefix+256]) == expected,(rounds,offset,checks)
        assert bytes(constants) == old_constants
        transcript.update(expected)
        checks += 1

    for offset in range(16):
        for rounds in range(25):
            for trial in range(trials):
                data = rng.randbytes(256)
                values = RCON if trial%2 == 0 else tuple(rng.getrandbits(64) for _ in range(24))
                check(data,rounds,offset,values)
    for data in (bytes(256),b"\xff"*256):
        for rounds in range(25):
            check(data,rounds,rounds%16,RCON)
    for bit in range(2048):
        data = (1<<bit).to_bytes(256,"little")
        for rounds in range(1,5):
            check(data,rounds,bit%16,RCON)
    return {"status":"pass","checks":checks,"rounds":list(range(25)),
            "offsets":list(range(16)),"state_bytes":256,
            "transcript_sha256":transcript.hexdigest(),
            "module_sha256":hashlib.sha256(module.read_bytes()).hexdigest()}
