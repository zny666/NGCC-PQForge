"""Independent bitwise round oracle and defined byte/alias behavior parity."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import random
from lane import lib

L = Path(__file__).resolve().parent
MASK = (1 << 64) - 1
U = C.c_uint64
P = C.POINTER(U)
B = C.c_ubyte
BP = C.POINTER(B)
libs = [C.CDLL(str(lib(side)), mode=C.RTLD_LOCAL) for side in ("installed", "candidate")]
fn = libs[1].wchain_v1_round_aarch64
fn.argtypes, fn.restype = [P,P,P], None
# The oracle uses the submitted permutation followed by indexed mixing.
perm = [0,4,8,3,7,2,6,1,5]
indices = [[i,(i+1)%9,(i+2)%9,(i+3)%9,(i+7)%9] for i in range(9)]
rotations = [[5,22,3,28,27],[39,59,45,3,9],[54,6,20,8,48],
             [0,57,55,46,28],[61,38,0,44,52],[29,10,37,19,7],
             [56,5,50,27,13],[40,10,11,54,14],[3,38,36,17,13]]


def oracle(x, inj, rc):
    a = [v ^ w ^ c for v,w,c in zip(x,inj,rc)]
    bits = []
    for i in range(9):
        value = 0
        for bit in range(64):
            ai, bi, ci = [(a[j] >> bit) & 1 for j in (i,(i+1)%9,(i+2)%9)]
            value |= (ai ^ (bi | (ci ^ 1))) << bit
        bits.append(value)
    p = [bits[i] for i in perm]
    result = []
    for row, shifts in zip(indices, rotations):
        v = 0
        for index, shift in zip(row, shifts):
            word = p[index]
            v ^= ((word << shift) | (word >> ((64-shift)%64))) & MASK
        result.append(v)
    return result


rng = random.Random(0x34)
records = []
for case in range(600):
    data = [[rng.getrandbits(64) for _ in range(9)] for _ in range(3)]
    mode = case % 3
    x, inj, rc = [(U * 9)(*row) for row in data]
    if mode == 1:
        inj = x
    elif mode == 2:
        rc = x
    before = [list(arr) for arr in (x,inj,rc)]
    expected = oracle(*before)
    fn(x,inj,rc)
    assert list(x) == expected, case
    records.append({"case": case, "alias": ("none","x=inject","x=constants")[mode],
                    "inputs": before, "output": list(x)})
for dll in libs:
    dll.CryptHash.argtypes, dll.CryptHash.restype = [C.c_int,BP,C.c_ulonglong,BP], C.c_int
    dll.wchain_v1_compress_c.argtypes = [P,P,BP]
    dll.wchain_v1_compress_c.restype = None
aliases = []
for case in range(120):
    bits = (0,1,7,8,447,448,1151,1152,1153,2304)[case%10]
    message = bytes(rng.randrange(256) for _ in range(max(64,(bits+7)//8)))
    outputs = []
    for dll in libs:
        buf = (B * (len(message)+64))(*message)
        original = bytes(buf)
        assert dll.CryptHash(512,buf,bits,buf) == 0
        assert bytes(buf)[64:] == original[64:]
        outputs.append(bytes(buf))
    assert outputs[0] == outputs[1]
    aliases.append({"message_bits":bits,"alias":"digest=msg","output_hex":outputs[0].hex()})
for case in range(120):
    v = [rng.getrandbits(64) for _ in range(9)]
    block = bytes(rng.randrange(256) for _ in range(144))
    outputs = []
    for dll in libs:
        state = (U*9)(*v)
        raw = (B*160)(*([0xA5]*160))
        offset = (0,1,3,7)[case%4]
        C.memmove(C.byref(raw,offset),block,144)
        before = bytes(raw)
        dll.wchain_v1_compress_c(state,state,C.cast(C.byref(raw,offset),BP))
        assert bytes(raw) == before
        outputs.append(bytes(state))
    assert outputs[0] == outputs[1]
    aliases.append({"alias":"compress out=v","block_byte_offset":offset,"output_hex":outputs[0].hex()})
full = {}
for side,dll in zip(("installed","candidate"),libs):
    msg = (B*56)(*range(56))
    out = (B*64)()
    assert dll.CryptHash(512,msg,448,out) == 0
    digest = bytes(out)
    mutated = bytes([128]) + bytes(range(1,56))
    value = 14695981039346656037
    for data in (mutated,digest):
        for byte in len(data).to_bytes(8,"little")+data:
            value = ((value ^ byte)*1099511628211) & MASK
    full[side] = {"message_hex":bytes(msg).hex(),"digest_hex":digest.hex(),
                  "digest_sha256":hashlib.sha256(digest).hexdigest(),"public_case_fnv1a64":f"{value:016x}"}
assert full["installed"] == full["candidate"]
result = {"schema":1,"status":"PASS","independent_bitwise_round_cases":len(records),
          "alias_parity_cases":len(aliases),"round_records":records,"alias_records":aliases,
          "formal_full_outputs":full}
(L/"arithmetic-oracle.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:result[k] for k in ("status","independent_bitwise_round_cases","alias_parity_cases")}))
