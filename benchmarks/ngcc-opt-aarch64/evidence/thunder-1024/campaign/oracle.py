"""Independent integer permutation/padding and complete sample replay."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import random
from parent_hash_api import API, Guard

L = Path(__file__).resolve().parent
MASK = (1 << 64) - 1
ROT = (45,33,13,1,27,40,52,19,47,9,34,5,0,2,37,48,30,61,8,38,6,18,49,17,43)
PI = (4,5,11,17,23,2,8,14,15,21,0,6,12,18,24,3,9,10,16,22,1,7,13,19,20)
THETA = (41,50,6,10,27)
RC = (1,3,10,0x88,0x8081,0x8002,9,0x83,0x800a,0x89,0x8083,0x800b)
IV = (0x24503F60BF3CA4C8,0x2C44DD200F6D93DE,0x948CDBECC8BAE9D8,
      0xF8935180A66B22D6,0x1E74332499E4122A,0x717EF7874FDF8324,
      0xF201204809F567F0,0x9F76C65C5E81FEAD,0x95D75D8EE27A1149,
      0x6AF2AB07A720737F,0x92814BCC238CCEBA,0xCC6BB54C5AB31102,
      0x0E88F98C2AFD6C77,0x9DE9EBB8E116C786,0xDE0AF08D84B563FD,
      0x6CA062C126D8F82F,0xF40BA520BF2176AF)

def rotate(v, n):
    n %= 64
    return ((v >> n) | (v << ((64-n) % 64))) & MASK

def permutation(values):
    state = list(values)
    for constant in RC:
        state[0] ^= constant
        rotated = [rotate(v,n) for v,n in zip(state,ROT)]
        p, q = [], []
        for x in range(5):
            plain = weighted = 0
            for y in range(5):
                plain ^= rotated[x+5*y]
                weighted ^= rotate(rotated[x+5*y], THETA[y])
            p.append(plain)
            q.append(weighted)
        linear = list(rotated)
        for x in range(5):
            e = rotate(p[x],26) ^ rotate(p[(x+4)%5],27)
            f = q[(x+1)%5] ^ rotate(q[(x+3)%5],36)
            for y in range(5):
                linear[x+5*y] ^= e ^ rotate(f,THETA[y]+26)
        shuffled = [linear[i] for i in PI]
        state = list(shuffled)
        for x in range(5):
            a,b,c,d,e = (shuffled[x+5*y] for y in range(5))
            out = (d^(~b&c&~e), e^(~c&d&~a), a^(~d&e&~b),
                   b^(~e&a&~c), c^(~a&b&~d))
            for y,v in enumerate(out):
                state[x+5*y] = v & MASK
    return state

def digest(message, bits):
    state = list(reversed(IV)) + [0]*8
    def absorb(block, terminal):
        nonlocal state
        for i in range(8):
            state[24-i] ^= int.from_bytes(block[i*8:i*8+8],"big")
        state[0] ^= terminal
        retained = state[:17]
        state = permutation(state)
        for i in range(17):
            state[i] ^= retained[i]
    full, remainder = divmod(bits,512)
    for i in range(full):
        absorb(message[i*64:i*64+64],0)
    tail = ''.join(f"{b:08b}" for b in message[full*64:])[:remainder]
    absorb(int(tail+"1"+"0"*(511-remainder),2).to_bytes(64,"big"),int(remainder != 511))
    if remainder == 511:
        absorb(bytes(64),1)
    return b"".join(v.to_bytes(8,"big") for v in reversed(state[:16]))

def checksum(buffers):
    value = 14695981039346656037
    for buf in buffers:
        for b in len(buf).to_bytes(8,"little")+buf:
            value = ((value ^ b)*1099511628211) & MASK
    return f"{value:016x}"

def main():
    paths = [L / "installed/prefix/lib/pqforge/modules/hash-33/lib/libThunder-1024.so",
             L / "candidate/build/modules/hash-33/lib/libThunder-1024.so"]
    apis = [API(p) for p in paths]
    rng = random.Random(0x3351024)
    records = []
    for case in range(300):
        state = [rng.getrandbits(64) for _ in range(25)]
        if case < 25:
            state = [0]*25
            state[case] = MASK
        if case == 25:
            state = [MASK]*25
        if case == 26:
            state = [1 << (i % 64) for i in range(25)]
        pho, perm = [rotate(v,n) for v,n in zip(state,ROT)], permutation(state)
        for api in apis:
            for name, expected in (("pho_step",pho),("permutation",perm)):
                fn = getattr(api.lib,name)
                fn.argtypes, fn.restype = [C.POINTER(C.c_uint64)], None
                for offset in (0,1,3,7):
                    raw = Guard(200,b"".join(v.to_bytes(8,"little") for v in state),offset)
                    fn(C.cast(raw.pointer,C.POINTER(C.c_uint64)))
                    observed = [int.from_bytes(raw.bytes()[i*8:i*8+8],"little") for i in range(25)]
                    assert observed == expected
        records.append(dict(input=state,pho=pho,permutation=perm))
    lengths = sorted(set(range(17)) | {center+d for center in (512,1024,1536,2048,2560,3072)
                      for d in (-9,-8,-7,-2,-1,0,1,2,7,8,9)} | {448,8191,8192,8193,65536})
    hashes = []
    for case,bits in enumerate(lengths):
        msg = bytes(rng.getrandbits(8) for _ in range(max(1,(bits+7)//8)))
        expected = digest(msg,bits)
        for request in (-2147483648,-1,0,512,768,1024,2147483647):
            observed = [a.call(msg,bits,request,case%16) for a in apis]
            assert observed[0] == observed[1]
            status, allocation, random_bytes, drng = observed[0]
            assert status == 0 and allocation[:128] == expected
            assert allocation[128:] == bytes([0xa5])*128
            hashes.append(dict(message=msg.hex(),bits=bits,request=request,digest=expected.hex(),
                               allocation=allocation.hex(),offset=case%16,drng=drng.hex(),
                               post_random=random_bytes.hex()))
    replay = []
    message = bytes(range(56))
    altered = bytes([128])+message[1:]
    expected = digest(message,448)
    for case in range(30):
        seed = bytes((j+(case >> ((j%8)*8))) & 255 for j in range(48))
        outputs = []
        for api in apis:
            seeded = Guard(48,seed)
            assert api.lib.ngcc_seed(seeded.pointer,48) == 0
            ctx = (C.c_ubyte*165).in_dll(api.lib,"drng_algorithm")
            before = bytes(ctx)
            # Reconstruct the full timed batch, not just its final checksum.
            for repetition in range(256):
                src, out = Guard(56,message,case%16), Guard(128,offset=case%16)
                assert api.lib.CryptHash(1024,src.pointer,448,out.pointer) == 0
                assert out.bytes() == expected and src.bytes() == message
                assert bytes(ctx) == before
            outputs.append((expected,before))
        assert outputs[0] == outputs[1]
        replay.append(dict(seed=seed.hex(),message=message.hex(),checksum_message=altered.hex(),
                           digest=expected.hex(),drng=before.hex(),repetitions=256,
                           public_case_fnv1a64=checksum((altered,expected))))
    raw_binding = {}
    for side in ("installed","candidate"):
        for batch in range(3):
            p = L / f"formal-{side}-{batch}.json"
            if p.exists():
                raw = json.loads(p.read_text())
                assert raw["public_case_fnv1a64"] == [r["public_case_fnv1a64"] for r in replay]
                assert raw["hash_repetitions"] == 256
                raw_binding[p.name] = hashlib.sha256(p.read_bytes()).hexdigest()
    report = dict(status="PASS", independent_pho_and_permutation_cases=300,
                  independent_complete_hash_cases=len(lengths),integer_api_records=hashes,
                  permutation_records=records,formal_full_records=replay,raw_binding=raw_binding,
                  all90_checksums_per_side_reconstructed=len(raw_binding)==6,
                  libraries=[dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in paths])
    (L / "arithmetic-oracle.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({k:v for k,v in report.items() if k not in (
        "integer_api_records","permutation_records","formal_full_records","libraries","raw_binding")}))

if __name__ == "__main__":
    main()
