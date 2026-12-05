"""Independent integer PHO, complete permutation and bit-padding oracle."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import random

LANE = Path(__file__).resolve().parent
MASK = (1 << 64) - 1
ROT = (45,33,13,1,27,40,52,19,47,9,34,5,0,2,37,48,30,61,8,38,6,18,49,17,43)
PI = (4,5,11,17,23,2,8,14,15,21,0,6,12,18,24,3,9,10,16,22,1,7,13,19,20)
T = (41,50,6,10,27)
RC = (1,3,10,0x88,0x8081,0x8002,9,0x83,0x800a,0x89,0x8083,0x800b)
IV = (0x385EC0E6C2C9262C,0x9B04C99DC477B767,0x694AD1341F066571,
      0x41E818D4F5A362FC,0xDD524527A77295D2,0xBC2F395FD06923B4,
      0x246B722CBB56513A,0x8E265B9343C855BE,0xBF6F0F35E3B4B690)


def rotr(value, count):
    count %= 64
    return ((value >> count) | (value << ((64 - count) % 64))) & MASK


def perm(state):
    state = list(state)
    for constant in RC:
        state[0] ^= constant
        state = [rotr(value, count) for value, count in zip(state, ROT)]
        p = [state[x] ^ state[x+5] ^ state[x+10] ^ state[x+15] ^ state[x+20] for x in range(5)]
        q = [rotr(state[x],41) ^ rotr(state[x+5],50) ^ rotr(state[x+10],6) ^
             rotr(state[x+15],10) ^ rotr(state[x+20],27) for x in range(5)]
        for x in range(5):
            e = rotr(p[x],26) ^ rotr(p[(x+4)%5],27)
            f = q[(x+1)%5] ^ rotr(q[(x+3)%5],36)
            for y in range(5):
                state[x+5*y] ^= e ^ rotr(f,T[y]+26)
        state = [state[index] for index in PI]
        for x in range(5):
            a,b,c,d,e = [state[x+5*y] for y in range(5)]
            state[x] = d ^ (~b & c & ~e) & MASK
            state[x+5] = e ^ (~c & d & ~a) & MASK
            state[x+10] = a ^ (~d & e & ~b) & MASK
            state[x+15] = b ^ (~e & a & ~c) & MASK
            state[x+20] = c ^ (~a & b & ~d) & MASK
    return state


def digest(message, bits):
    state = list(reversed(IV)) + [0]*16
    def absorb(block, final):
        nonlocal state
        for i in range(16):
            state[24-i] ^= int.from_bytes(block[8*i:8*i+8], "big")
        state[0] ^= final
        old = state[:9]
        state = perm(state)
        for i in range(9):
            state[i] ^= old[i]
    offset = 0
    while bits >= 1024:
        absorb(message[offset:offset+128], 0)
        bits -= 1024
        offset += 128
    # Build padding as a bit-string independently of the C byte masking.
    remaining = ''.join(f"{byte:08b}" for byte in message[offset:])[:bits]
    padded = remaining + "1" + "0"*(1023-bits)
    absorb(int(padded,2).to_bytes(128,"big"), int(bits != 1023))
    if bits == 1023:
        absorb(bytes(128),1)
    return b"".join(value.to_bytes(8,"big") for value in reversed(state[:8]))


paths = [LANE / "installed/prefix/lib/pqforge/modules/hash-33/lib/libThunder-512.so",
         LANE / "candidate/build/modules/hash-33/lib/libThunder-512.so"]
libs = [C.CDLL(str(path), mode=C.RTLD_LOCAL) for path in paths]
ptr = C.POINTER(C.c_ubyte)
for lib in libs:
    lib.pho_step.argtypes = [C.POINTER(C.c_uint64)]
    lib.permutation.argtypes = [C.POINTER(C.c_uint64)]
    lib.CryptHash.argtypes = [C.c_int, ptr, C.c_ulonglong, ptr]
    lib.CryptHash.restype = C.c_int
rng = random.Random(0x33512)
records = []
for trial in range(300):
    state = [rng.getrandbits(64) for _ in range(25)]
    if trial < 25:
        state = [0]*25
        state[trial] = MASK
    expected_pho = [rotr(v,n) for v,n in zip(state,ROT)]
    expected_perm = perm(state)
    for lib in libs:
        guarded = (C.c_uint64 * 29)(MASK,MASK,*state,MASK,MASK)
        address = C.cast(C.byref(guarded,16), C.POINTER(C.c_uint64))
        lib.pho_step(address)
        assert list(guarded)[2:27] == expected_pho
        assert list(guarded)[:2] + list(guarded)[27:] == [MASK]*4
        value = (C.c_uint64 * 25)(*state)
        lib.permutation(value)
        assert list(value) == expected_perm
    records.append({"trial":trial,"pho_and_permutation_equal":True})
lengths = sorted(set(range(17)) | {center+delta for center in (1024,2048,3072,4096)
                 for delta in (-9,-8,-7,-2,-1,0,1,2,7,8,9)} | {8191,8192,8193})
for bits in lengths:
    message = bytes(rng.getrandbits(8) for _ in range(max(1,(bits+7)//8)))
    expected = digest(message,bits)
    for lib in libs:
        source = (C.c_ubyte * len(message)).from_buffer_copy(message)
        output = (C.c_ubyte * 64)()
        assert lib.CryptHash(512,source,bits,output) == 0
        assert bytes(output) == expected, bits
    records.append({"message_bits":bits,"digest_hex":expected.hex(),"equal":True})
result = {"status":"PASS","independent_pho_and_permutation_cases":300,
          "independent_complete_hash_cases":len(lengths),"records":records,
          "libraries":[{"path":str(p),"sha256":hashlib.sha256(p.read_bytes()).hexdigest()} for p in paths]}
(LANE / "arithmetic-oracle.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:v for k,v in result.items() if k not in ("records","libraries")}))
