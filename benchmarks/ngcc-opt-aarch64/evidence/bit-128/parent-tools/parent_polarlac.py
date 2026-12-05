"""Parent integer NTT and guarded complete KEM checks on actual sealed modules."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import random
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "breadth-r03"))
from parent_kem_api import API as KEM, Guard, U8, U64, PTR

HERE = Path(__file__).resolve().parent
LANE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/polarlaclight-breadth-r06")
REPO = Path("/Users/bytedance/dev/PQForge")


class API(KEM):
    def __init__(self, path):
        super().__init__(path)
        self.ctx = (U8 * 165).in_dll(self.lib, "drng_algorithm")

    def state(self):
        return bytes(self.ctx)

    def random(self):
        out = Guard(37)
        before = self.state()
        assert self.lib.ngcc_random(out.pointer, 37 * 8) == 0
        return before, out.bytes(), self.state()


def signed(value):
    return ((value + 32768) % 65536) - 32768


def multiply(a, b):
    product = a * b
    radix = signed(product * -255)
    return signed((product - radix * 257) // 65536)


def transform(values, table, inverse=False):
    values = list(values)
    lengths = (2, 4, 8, 16, 32, 64, 128) if inverse else (128, 64, 32, 16, 8, 4, 2)
    k = 0 if inverse else 1
    for length in lengths:
        for start in range(0, 256, 2 * length):
            zeta = table[k]
            k += 1
            for j in range(start, start + length):
                a, b = values[j], values[j + length]
                if inverse:
                    values[j], values[j + length] = signed(a + b), multiply(zeta, signed(a - b))
                else:
                    t = multiply(zeta, b)
                    values[j], values[j + length] = signed(a + t), signed(a - t)
    if inverse:
        values = [multiply(a, table[127]) for a in values]
    return values


def main():
    result = json.loads((LANE / "result.json").read_text())
    apis = [API(result["libraries"][side]["path"]) for side in ("installed", "candidate")]
    assert apis[0].sizes == apis[1].sizes == {"pk": 530, "sk": 1570, "ct": 608, "ss": 16}
    expected = json.loads((LANE / "api-full-records.json").read_text())
    full = []
    for case in range(30):
        seed = bytes((j + (case >> ((j % 8) * 8))) & 255 for j in range(48))
        outputs = []
        for api in apis:
            api.seed(seed)
            pk, sk, ct, ss, received = [Guard(n) for n in (530, 1570, 608, 16, 16)]
            pl, sl, cl, ssl, rl = [U64(0x123456) for _ in range(5)]
            assert api.lib.kem_keygen(pk.pointer, C.byref(pl), sk.pointer, C.byref(sl)) == 0
            assert (pl.value, sl.value) == (530, 1570)
            kgstate = api.state()
            assert api.lib.kem_enc(pk.pointer, 530, ss.pointer, C.byref(ssl), ct.pointer, C.byref(cl)) == 0
            assert (ssl.value, cl.value) == (16, 608)
            encstate = api.state()
            record = {"pk": pk.bytes().hex(), "sk": sk.bytes().hex(), "ct": ct.bytes().hex(),
                      "ss": ss.bytes().hex(), "keygen_drng": kgstate.hex(), "encaps_drng": encstate.hex()}
            assert api.lib.kem_dec(sk.pointer, 1570, ct.pointer, 608, received.pointer, C.byref(rl)) == 0
            assert rl.value == 16 and received.bytes() == ss.bytes()
            record["decaps_drng"] = api.state().hex()
            assert record["decaps_drng"] == record["encaps_drng"]
            for key, guard in (("pk", pk), ("sk", sk), ("ct", ct)):
                assert guard.bytes().hex() == record[key]
            assert record == expected[case]
            outputs.append(record)
        assert outputs[0] == outputs[1]
        full.append(hashlib.sha256(json.dumps(outputs[0], sort_keys=True).encode()).hexdigest())
    # Use an independent seed schedule for fresh full key, ciphertext and failure checks.
    pairs, crosses, mutations = 0, 0, 0
    for case in range(10):
        kgseed = bytes((19 * case + i * 3 + 1) & 255 for i in range(48))
        eseed = bytes((37 * case + i * 5 + 2) & 255 for i in range(48))
        dseed = bytes((41 * case + i * 7 + 3) & 255 for i in range(48))
        keys = [api.keygen(kgseed) for api in apis]
        assert keys[0] == keys[1]
        pairs += 1
        pk, sk = keys[0][3:5]
        encaps = [api.enc(eseed, pk) for api in apis]
        assert encaps[0] == encaps[1]
        pairs += 1
        secret, ciphertext = encaps[0][3:5]
        decaps = [api.dec(dseed, sk, ciphertext) for api in apis]
        assert decaps[0] == decaps[1] and decaps[0][2] == secret
        pairs += 1
        for index, api in enumerate(apis):
            assert api.dec(dseed, keys[1-index][4], encaps[1-index][4]) == decaps[0]
            crosses += 1
        for position in (0, 1, 303, 607):
            changed = bytearray(ciphertext)
            changed[position] ^= 128
            observed = [api.dec(dseed, sk, bytes(changed)) for api in apis]
            assert observed[0] == observed[1] and observed[0][0] == 0 and observed[0][2] != secret
            mutations += 1
        for claim in (0, 529, 531, (1 << 64) - 1):
            observed = [api.enc(eseed, pk, claim) for api in apis]
            assert observed[0] == observed[1] and observed[0][0] == -2
            pairs += 1
        for sk_claim, ct_claim in ((0, 608), (1569, 608), (1571, 608),
                                   (1570, 0), (1570, 607), (1570, 609)):
            observed = [api.dec(dseed, sk, ciphertext, sk_claim, ct_claim) for api in apis]
            assert observed[0] == observed[1] and observed[0][0] == -3
            pairs += 1
    ntt_source = (REPO / "vendor/ngcc/kem-30/Implementations/Reference_Implementation/x86/POLARLAC-Light/ntt.c").read_text()
    tables = {name: list(map(int, re.search(r"static const int16_t " + name + r"\[128\] = \{(.*?)\};", ntt_source, re.S).group(1).replace("\n", "").split(","))) for name in ("f", "fn")}
    rng = random.Random(0x504152454E54)
    vectors = [[v] * 256 for v in (-32768, -32767, -258, -257, -1, 0, 1, 256, 257, 32766, 32767)]
    vectors += [[signed(j * 257)] * 256 for j in range(3)]
    vectors += [[rng.randrange(-32768, 32768) for _ in range(256)] for _ in range(242)]
    oracle_checks = 0
    for api in apis:
        for name in ("mq_poly_ntt", "mq_poly_intt"):
            fn = getattr(api.lib, name)
            fn.argtypes, fn.restype = [C.POINTER(C.c_int16)], None
        for vector in vectors:
            for inverse, table in ((False, tables["f"]), (True, tables["fn"])):
                raw = (C.c_int16 * 288)(*([23130] * 16 + vector + [23130] * 16))
                pointer = C.cast(C.byref(raw, 32), C.POINTER(C.c_int16))
                getattr(api.lib, "mq_poly_intt" if inverse else "mq_poly_ntt")(pointer)
                assert list(raw)[16:272] == transform(vector, table, inverse)
                assert list(raw)[:16] == list(raw)[272:] == [23130] * 16
                oracle_checks += 1
    output = {
        "status": "PASS", "formal_seed_full_records_per_side": 30,
        "formal_full_record_sha256": full, "independent_seed_cases": 10,
        "paired_full_api_checks": pairs, "cross_decapsulations": crosses,
        "mutated_ciphertext_checks": mutations, "integer_ntt_checks": oracle_checks,
        "integer_oracle": "Python arbitrary precision signed-int16 wrapping Montgomery/NTT, original f/fn constants",
        "libraries": result["libraries"],
        "limitations": "Ordinary modules and Python guards; no sanitizer or allocation failure claims.",
    }
    (HERE / "polarlaclight-parent-api.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({key: value for key, value in output.items() if key not in ("formal_full_record_sha256", "libraries")}))


if __name__ == "__main__":
    main()
