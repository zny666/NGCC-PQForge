"""Parent arbitrary-precision Thunder768 permutation, padding and full output."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import random
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "breadth-r03"))
from parent_hash_api import API, Guard
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "breadth-r06"))
from parent_signature_api import checksum

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
ROOT = REPO / "vendor/ngcc/hash-33/Thunder/Implementations and Test_vector/Thunder-X86/Implementations/Reference_Implementation/Thunder-1024"
SOURCE = ROOT / "CryptHash_AlgorithmInstance.c"
HEADER = ROOT / "CryptHash_AlgorithmInstance.h"
TEXT = SOURCE.read_bytes().decode("latin1")
MASK = (1 << 64)-1

def array(text, name):
    body = re.search(r"\b" + name + r"\[[^\]]+\]\s*=\s*\{(.*?)\};", text, re.S)[1]
    body = re.sub(r"//[^\n]*|/\*.*?\*/", "", body, flags=re.S)
    return [int(n, 0) for n in re.findall(r"0x[0-9a-fA-F]+|\b\d+\b", body)]

ROT, PI, THETA, RC = [array(TEXT, name) for name in ("pho_rotc", "pi_piln", "theta_rotc", "RC")]
IV = array(HEADER.read_bytes().decode("latin1"), "IV")

def rotate(value, bits):
    bits %= 64
    return ((value >> bits) | (value << ((64-bits) % 64))) & MASK

def permutation(values):
    state = list(values)
    for constant in RC:
        state[0] ^= constant
        rotated = [rotate(value, bits) for value, bits in zip(state, ROT)]
        p, q = [], []
        for column in range(5):
            plain, weighted = 0, 0
            for row in range(5):
                plain ^= rotated[column + 5*row]
                weighted ^= rotate(rotated[column + 5*row], THETA[row])
            p.append(plain)
            q.append(weighted)
        linear = list(rotated)
        for column in range(5):
            e = rotate(p[column], 26) ^ rotate(p[(column+4) % 5], 27)
            f = q[(column+1) % 5] ^ rotate(q[(column+3) % 5], 36)
            for row in range(5):
                linear[column+5*row] ^= e ^ rotate(f, THETA[row]+26)
        shuffled = [linear[index] for index in PI]
        state = list(shuffled)
        for column in range(5):
            a, b, c, d, e = [shuffled[column+5*row] for row in range(5)]
            values = (d ^ (~b & c & ~e), e ^ (~c & d & ~a),
                a ^ (~d & e & ~b), b ^ (~e & a & ~c), c ^ (~a & b & ~d))
            for row, value in enumerate(values):
                state[column+5*row] = value & MASK
    return state

def digest(message, bits):
    state = list(reversed(IV)) + [0]*8

    def absorb(block, terminal):
        nonlocal state
        for word in range(8):
            state[24-word] ^= int.from_bytes(block[8*word:8*word+8], "big")
        state[0] ^= terminal
        retained = state[:17]
        state = permutation(state)
        for word in range(17):
            state[word] ^= retained[word]

    full, remainder = divmod(bits, 512)
    for block in range(full):
        absorb(message[64*block:64*block+64], 0)
    tail = message[64*full:]
    binary = ''.join(f"{byte:08b}" for byte in tail)[:remainder]
    padded = int(binary + "1" + "0"*(511-remainder), 2).to_bytes(64, "big")
    absorb(padded, int(remainder != 511))
    if remainder == 511:
        absorb(bytes(64), 1)
    return b"".join(word.to_bytes(8, "big") for word in reversed(state[:16]))

def main():
    assert len(ROT) == len(PI) == 25 and len(THETA) == 5 and len(RC) == 12 and len(IV) == 17
    parent = json.loads((HERE / "thunder1024-parent-review.json").read_bytes())
    libraries = dict(parent["libraries"])
    libraries["candidate"] = dict(path=sys.argv[1], sha256=hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest())
    apis = [API(libraries[side]["path"]) for side in ("installed", "candidate")]
    rng = random.Random(0x335768504152)
    permutation_records, checks = [], 0
    for case in range(80):
        state = [rng.getrandbits(64) for _ in range(25)]
        if case < 25:
            state = [0]*25
            state[case] = MASK
        expected_pho, expected_full = [rotate(v, n) for v, n in zip(state, ROT)], permutation(state)
        for api in apis:
            for function, expected in (("pho_step", expected_pho), ("permutation", expected_full)):
                fn = getattr(api.lib, function)
                fn.argtypes, fn.restype = [C.POINTER(C.c_uint64)], None
                raw = (C.c_uint64*29)(MASK, MASK, *state, MASK, MASK)
                fn(C.cast(C.byref(raw, 16), C.POINTER(C.c_uint64)))
                assert list(raw)[2:27] == expected and list(raw)[:2] == list(raw)[27:] == [MASK, MASK]
                checks += 1
        permutation_records.append(dict(input=state, pho=expected_pho, permutation=expected_full))
    lengths = sorted(set(range(17)) | {center+delta for center in (512,1024,1536,2048)
        for delta in (-8,-7,-2,-1,0,1,2,7,8)} | {448, 4096, 8191,8192,65536})
    digest_records = []
    for case, bits in enumerate(lengths):
        message = bytes((i*37+case*19+bits) & 255 for i in range(max(1,(bits+7)//8)))
        expected = digest(message, bits)
        for requested in (-2147483648, -1, 0, 512, 768, 1024, 2147483647):
            observed = [api.call(message, bits, requested, case % 16) for api in apis]
            assert observed[0] == observed[1]
            assert observed[0][0] == 0 and observed[0][1][:128] == expected
            assert observed[0][1][128:] == b"\xa5"*128
            digest_records.append(dict(message=message.hex(), bits=bits, requested=requested,
                digest=expected.hex(), offset=case % 16, post_random=observed[0][2].hex()))
            checks += 2
    formal = []
    message, altered = bytes(range(56)), bytes([128])+bytes(range(1,56))
    expected = digest(message, 448)
    for case in range(30):
        seed = bytes((j+(case >> ((j % 8)*8))) & 255 for j in range(48))
        outputs = []
        for api in apis:
            seeded, source, output = Guard(48,seed), Guard(56,message,case % 16), Guard(128,offset=case % 16)
            assert api.lib.ngcc_seed(seeded.pointer, 48) == 0
            ctx = (C.c_ubyte*165).in_dll(api.lib, "drng_algorithm")
            before = bytes(ctx)
            assert api.lib.CryptHash(1024,source.pointer,448,output.pointer) == 0
            assert bytes(ctx) == before and source.bytes() == message and seeded.bytes() == seed
            outputs.append((output.bytes(), before))
        assert outputs[0] == outputs[1] and outputs[0][0] == expected
        formal.append(dict(seed=seed.hex(), message=message.hex(), checksum_message=altered.hex(),
            digest=expected.hex(), drng=outputs[0][1].hex(), public_case_fnv1a64=checksum((altered,expected))))
    for raw in parent["raw_sha256"]:
        assert json.loads(Path(raw).read_bytes())["public_case_fnv1a64"] == [r["public_case_fnv1a64"] for r in formal]
    report = dict(status="PASS", libraries=libraries, paired_exact_checks=len(digest_records)+30,
        independent_integer_checks=checks, permutation_cases=80, digest_cases=len(digest_records),
        permutation_records=permutation_records, integer_records=digest_records, formal_full_records=formal,
        all90_checksums_per_side_reconstructed=True, source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        scope="Independent arbitrary-precision permutation/feed-forward and bit-string padding; fixed128 output, guards, offsets, full formal bytes and DRNG165 state.",
        limitations="Ordinary modules and Python; no sanitizer, allocation failure or NULL injection.")
    Path(sys.argv[2]).write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({k:v for k,v in report.items() if k not in ("libraries","permutation_records","integer_records","formal_full_records")}))

if __name__ == "__main__":
    main()
