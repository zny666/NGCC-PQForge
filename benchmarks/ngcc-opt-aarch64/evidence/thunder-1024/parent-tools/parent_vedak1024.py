"""Parent arbitrary-precision Vedak oracle and actual formal checksum binding."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "breadth-r03"))
from parent_hash_api import API, Guard

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
MASK32, MASK64 = (1 << 32)-1, (1 << 64)-1
SOURCE = REPO / "vendor/ngcc/hash-27/Vedak/Implementations/Reference_Implementation/Vedak-1024/CryptHash_AlgorithmInstance.c"
text = SOURCE.read_text()
RC = [int(x, 16) for x in re.findall(r"0x([0-9a-fA-F]+)U", text.split("static const u32 RC[", 1)[1].split("};", 1)[0])]
SBOX = [int(x, 16) for x in re.findall(r"0x([0-9a-fA-F]+)", text.split("static const u8 S_BOX_8[", 1)[1].split("};", 1)[0])]
PI = list(map(int, re.findall(r"\d+", text.split("static const int PI[10][4] = {", 1)[1].split("};", 1)[0])))
ALPHA = list(map(int, re.findall(r"\d+", text.split("static const int ALPHA[10][4] = {", 1)[1].split("};", 1)[0])))
RHO = list(map(int, re.findall(r"\d+", text.split("static const int RHO[10] = {", 1)[1].split("};", 1)[0])))
assert len(RC) == 40 and len(SBOX) == 256 and len(PI) == len(ALPHA) == 40 and len(RHO) == 10
LINEAR = ((0,2,6,7,8),(2,4,5,8,9),(0,3,5,6,9),(1,4,5,6,7),(1,3,7,8,9),
    (0,1,2,5,7,9),(0,3,4,5,7,8),(2,3,4,6,7,9),(1,2,3,5,6,8),(0,1,4,6,8,9))

def rotate(x, bits):
    return ((x >> bits) | (x << ((32-bits) % 32))) & MASK32

def permute(state):
    for constant in RC:
        substituted = [sum(SBOX[(value >> (8*j)) & 255] << (8*j) for j in range(8)) for value in state]
        linear = [0]*40
        for column in range(4):
            for row, terms in enumerate(LINEAR):
                value = 0
                for term in terms:
                    value ^= substituted[4*term+column]
                linear[4*row+column] = value
        output = [0]*40
        for row in range(10):
            for column in range(4):
                value = linear[4*row+PI[4*row+column]]
                if ALPHA[4*row+column]:
                    value = ((value & MASK32) << 32) | (value >> 32)
                output[4*row+column] = (rotate(value >> 32, RHO[row]*4) << 32) | rotate(value & MASK32, RHO[row]*4)
        output[0] ^= constant << 32
        state = output
    return state

def digest(message, bits, outbits):
    rate = 2560-2*outbits
    padded_bits = ((bits+2+rate-1)//rate)*rate
    padded = bytearray(padded_bits//8)
    for index in range(bits):
        if message[index//8] & (128 >> (index % 8)):
            padded[index//8] |= 128 >> (index % 8)
    padded[bits//8] |= 128 >> (bits % 8)
    padded[-1] |= 1
    state = [0]*40
    for start in range(0, len(padded), rate//8):
        for word in range(rate//64):
            state[word] ^= int.from_bytes(padded[start+8*word:start+8*word+8], "big")
        state = permute(state)
    out = bytearray()
    while len(out) < outbits//8:
        for value in state[:rate//64]:
            out.extend(value.to_bytes(8, "big"))
        if len(out) < outbits//8:
            state = permute(state)
    return bytes(out[:outbits//8])

def checksum(buffers):
    value = 14695981039346656037
    for data in buffers:
        for byte in len(data).to_bytes(8, "little") + data:
            value = ((value ^ byte) * 1099511628211) & MASK64
    return f"{value:016x}"

def main():
    parent = json.loads((HERE / "vedak1024-parent-review.json").read_text())
    destination = HERE / "vedak1024-parent-api.json"
    if len(sys.argv) == 3:
        parent["libraries"]["candidate"] = dict(path=sys.argv[1],
            sha256=hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest())
        destination = Path(sys.argv[2])
    apis = [API(parent["libraries"][side]["path"]) for side in ("installed", "candidate")]
    records, checks = [], 0
    lengths = (0,1,7,8,31,63,64,447,448,449,510,511,512,513,1022,1023,1024,
        1025,1534,1535,1536,1537,2047,2048,3072,4096,8191,8192,65536)
    for case, bits in enumerate(lengths):
        message = bytes((i*37+bits+case*11) & 255 for i in range(max(1,(bits+7)//8)))
        for outbits in (512,768,1024):
            expected = digest(message, bits, outbits)
            observed = [api.call(message, bits, outbits, case % 16) for api in apis]
            assert observed[0] == observed[1]
            assert observed[0][0] == 0 and observed[0][1][:outbits//8] == expected
            assert observed[0][1][outbits//8:] == b"\xa5"*(256-outbits//8)
            records.append(dict(message=message.hex(), bits=bits, outbits=outbits,
                digest=expected.hex(), offset=case % 16, post_drng=observed[0][2].hex()))
            checks += 2
    formal = []
    message = bytes(range(56))
    expected = digest(message, 448, 1024)
    for case in range(30):
        seed = bytes((j+(case >> ((j % 8)*8))) & 255 for j in range(48))
        observed = []
        for api in apis:
            seeded, source, output = Guard(48,seed), Guard(56,message,case % 16), Guard(128,offset=case % 16)
            assert api.lib.ngcc_seed(seeded.pointer, 48) == 0
            state = (C.c_ubyte*165).in_dll(api.lib, "drng_algorithm")
            before = bytes(state)
            assert api.lib.CryptHash(1024,source.pointer,448,output.pointer) == 0
            assert bytes(state) == before and source.bytes() == message
            observed.append((output.bytes(), before))
        assert observed[0] == observed[1] and observed[0][0] == expected
        altered_message = bytes([message[0] ^ 128]) + message[1:]
        formal.append(dict(seed=seed.hex(), message=message.hex(), checksum_message=altered_message.hex(),
            digest=observed[0][0].hex(), drng=observed[0][1].hex(),
            public_case_fnv1a64=checksum((altered_message,observed[0][0]))))
    for filename in parent["raw_sha256"]:
        assert json.loads(Path(filename).read_text())["public_case_fnv1a64"] == [r["public_case_fnv1a64"] for r in formal]
    report = dict(status="PASS", paired_exact_checks=87+30, independent_integer_checks=checks,
        independent_integer_digest_cases=87, formal_records=30, libraries=parent["libraries"],
        actual_formal_records=formal, integer_records=records,
        source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        full_checksum_binding="Runner checksums its altered56byte message+original96byte digest; actual bytes reconstruct all90 raw checksums/side.",
        scope="Independent arbitrary-precision sponge/permutation, output bytes, input/seed immutability, guards, byte offsets, exact DRNG165 bytes.",
        limitations="Ordinary libraries/Python; no sanitizer, NULL or allocation-failure claim in this parent run.")
    destination.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({k:v for k,v in report.items() if k not in ("libraries","actual_formal_records","integer_records")}))

if __name__ == "__main__":
    main()
