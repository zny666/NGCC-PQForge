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
IV = (0xE1F7C9010E8EC178, 0x676B3791EBA6281C, 0xA7A16EAC10689E8C,
      0x9CCCEF7ACDC19758, 0x900E93CA9A4A9953, 0x55FBD3148A3A352A,
      0xDCFA816272A35C8C, 0xB9839A4AF0CAE3D5, 0xDB34E00BB8122876,
      0xCC3FA3279D6371F6, 0x1E6D7FF8F050881C, 0x9C67610B0EF5484C,
      0x1EE2C8609716E1FD)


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
    state = list(reversed(IV)) + [0]*12
    def absorb(block, final):
        nonlocal state
        for i in range(12):
            state[24-i] ^= int.from_bytes(block[8*i:8*i+8], "big")
        state[0] ^= final
        old = state[:13]
        state = perm(state)
        for i in range(13):
            state[i] ^= old[i]
    offset = 0
    while bits >= 768:
        absorb(message[offset:offset+96], 0)
        bits -= 768
        offset += 96
    # Build padding as a bit-string independently of the C byte masking.
    remaining = ''.join(f"{byte:08b}" for byte in message[offset:])[:bits]
    padded = remaining + "1" + "0"*(767-bits)
    absorb(int(padded,2).to_bytes(96,"big"), int(bits != 767))
    if bits == 767:
        absorb(bytes(96),1)
    return b"".join(value.to_bytes(8,"big") for value in reversed(state[:12]))


paths = [LANE / "installed/prefix/lib/pqforge/modules/hash-33/lib/libThunder-768.so",
         LANE / "candidate/build/modules/hash-33/lib/libThunder-768.so"]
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
    records.append({"trial":trial, "input_u64":state, "expected_pho_u64":expected_pho,
                    "expected_permutation_u64":expected_perm, "pho_and_permutation_equal":True})
lengths = sorted(set(range(17)) | {center+delta for center in (768,1536,2304,3072,3840,4608)
                 for delta in (-9,-8,-7,-2,-1,0,1,2,7,8,9)} | {8191,8192,8193})
for bits in lengths:
    message = bytes(rng.getrandbits(8) for _ in range(max(1,(bits+7)//8)))
    expected = digest(message,bits)
    for lib in libs:
        source = (C.c_ubyte * len(message)).from_buffer_copy(message)
        output = (C.c_ubyte * 96)()
        assert lib.CryptHash(768,source,bits,output) == 0
        assert bytes(output) == expected, bits
    records.append({"message_bits":bits,"message_hex":message.hex(),"digest_hex":expected.hex(),"equal":True})
result = {"status":"PASS","independent_pho_and_permutation_cases":300,
          "independent_complete_hash_cases":len(lengths),"records":records,
          "libraries":[{"path":str(p),"sha256":hashlib.sha256(p.read_bytes()).hexdigest()} for p in paths]}
(LANE / "arithmetic-oracle.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:v for k,v in result.items() if k not in ("records","libraries")}))
