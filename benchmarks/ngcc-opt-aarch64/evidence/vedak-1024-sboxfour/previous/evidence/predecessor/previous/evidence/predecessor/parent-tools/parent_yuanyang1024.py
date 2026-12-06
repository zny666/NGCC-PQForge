"""Parent full KEM secrets/checksums and independent integer partial NTT."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import random
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "breadth-r06"))
from parent_polarlac import API as OriginalAPI
from parent_signature_api import Buffer, U64, checksum

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")



class API(OriginalAPI):
    def probe(self):
        clone = (C.c_uint8 * 165).from_buffer_copy(self.state())
        output = Buffer(64)
        fn = self.lib.get_random_number
        fn.argtypes, fn.restype = [C.c_void_p, C.c_void_p, U64], C.c_int
        assert fn(clone, output.pointer, 512) == 0
        return output.bytes().hex(), bytes(clone).hex()

def integer_checks(apis):
    q, psi, radix = 2147352577, 1606082042, 1 << 32
    assert pow(psi, 1024, q) == q-1 and pow(psi, 2048, q) == 1
    roots = [0] + [pow(psi, int(f"{j:010b}"[::-1], 2), q) for j in range(1, 1024)]
    text = (REPO / "vendor/ngcc/kem-40/Implementations/Reference_Implementation/yuanyang-1024/ntttable.h").read_text()
    stored = list(map(int, re.findall(r"(\d+)u", re.search(r"qntt_GMb\[YUANYANG_D\] = \{(.*?)\};", text, re.S).group(1))))
    assert stored == [x*radix % q for x in roots]
    rng = random.Random(0x5959504152454E54)
    checks = 0
    for api in apis:
        fn = api.lib.qntt_forward_partial
        fn.argtypes, fn.restype = [C.POINTER(C.c_uint32), C.c_int], None
        for logn in range(1, 11):
            n = 1 << logn
            vectors = [[v]*n for v in (0, 1, q//2, q-1)]
            vectors += [[rng.randrange(q) for _ in range(n)] for _ in range(12)]
            for vector in vectors:
                expected, m = list(vector), 1
                while m < n:
                    half = n//(2*m)
                    for i in range(m):
                        for j in range(2*i*half, (2*i+1)*half):
                            a, b = expected[j], expected[j+half]*roots[m+i] % q
                            expected[j], expected[j+half] = (a+b) % q, (a-b) % q
                    m *= 2
                raw = (C.c_uint32 * (n+32))(*([0xA5A5A5A5]*16+vector+[0xA5A5A5A5]*16))
                fn(C.cast(C.byref(raw, 64), C.POINTER(C.c_uint32)), logn)
                assert list(raw)[16:16+n] == expected
                assert list(raw)[:16] == list(raw)[16+n:] == [0xA5A5A5A5]*16
                checks += 1
    return checks


def main():
    parent = json.loads((HERE / "yuanyang1024-parent-review.json").read_text())
    destination = HERE / "yuanyang1024-parent-api.json"
    if len(sys.argv) == 3:
        parent["libraries"]["candidate"] = {"path": sys.argv[1], "sha256": hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()}
        destination = Path(sys.argv[2])
    apis = [API(parent["libraries"][side]["path"]) for side in ("installed", "candidate")]
    assert apis[0].sizes == apis[1].sizes
    sizes = apis[0].sizes
    records, formal_checksums, paired, crosses, rejections = [], [], 0, 0, 0
    for case in range(40):
        formal = case < 30
        seed = bytes((j+(case >> ((j % 8)*8))) & 255 for j in range(48)) if formal else bytes((j*5+case*29) & 255 for j in range(48))
        observed = []
        for api in apis:
            api.seed(seed)
            pk, sk, ct, ss, received = [Buffer(sizes[key], offset=case % 16)
                                      for key in ("pk", "sk", "ct", "ss", "ss")]
            pl, sl, cl, ssl, rl = [U64(999) for _ in range(5)]
            assert api.lib.kem_keygen(pk.pointer, C.byref(pl), sk.pointer, C.byref(sl)) == 0
            assert (pl.value, sl.value) == (sizes["pk"], sizes["sk"])
            kgstate = api.state()
            kgprobe = api.probe()
            assert api.lib.kem_enc(pk.pointer, sizes["pk"], ss.pointer, C.byref(ssl), ct.pointer, C.byref(cl)) == 0
            assert (ssl.value, cl.value) == (sizes["ss"], sizes["ct"])
            encstate = api.state()
            encprobe = api.probe()
            record = {key: value.bytes().hex() for key, value in (("pk", pk), ("sk", sk), ("ct", ct), ("ss", ss))}
            record.update(seed=seed.hex(), keygen_drng=kgstate.hex(), encaps_drng=encstate.hex(),
                keygen_probe=kgprobe, encaps_probe=encprobe)
            assert api.lib.kem_dec(sk.pointer, sizes["sk"], ct.pointer, sizes["ct"], received.pointer, C.byref(rl)) == 0
            assert rl.value == sizes["ss"] and received.bytes() == ss.bytes()
            record["decaps_drng"] = api.state().hex()
            record["decaps_probe"] = api.probe()
            assert api.state() == encstate
            for key, value in (("pk", pk), ("sk", sk), ("ct", ct)):
                assert record[key] == value.bytes().hex()
            observed.append(record)
        assert observed[0] == observed[1]
        paired += 3
        record = observed[0]
        sk_bytes, ct_bytes = bytes.fromhex(record["sk"]), bytes.fromhex(record["ct"])
        for api in apis:
            sk, ct, out = Buffer(sizes["sk"], sk_bytes, 1), Buffer(sizes["ct"], ct_bytes, 7), Buffer(sizes["ss"], offset=15)
            length, before = U64(999), api.state()
            assert api.lib.kem_dec(sk.pointer, sk.size, ct.pointer, ct.size, out.pointer, C.byref(length)) == 0
            assert out.bytes().hex() == record["ss"] and length.value == sizes["ss"]
            assert api.state() == before and sk.bytes() == sk_bytes and ct.bytes() == ct_bytes
            crosses += 1
        if formal:
            value = checksum((bytes.fromhex(record["pk"]), bytes(range(56)), b"", ct_bytes))
            formal_checksums.append(value)
            record["public_case_fnv1a64"] = value
            records.append(record)
        else:
            dseed = bytes((case*31+7*j+2) & 255 for j in range(48))
            for position in (0, len(ct_bytes)//2, len(ct_bytes)-1):
                corrupted = bytearray(ct_bytes)
                corrupted[position] ^= 128
                results = [api.dec(dseed, sk_bytes, bytes(corrupted)) for api in apis]
                assert results[0] == results[1] and results[0][0] == 0
                assert results[0][1] == sizes["ss"] and results[0][2].hex() != record["ss"]
                rejections += 1
            for sk_claim, ct_claim in ((0, sizes["ct"]), (sizes["sk"]-1, sizes["ct"]),
                                       (sizes["sk"]+1, sizes["ct"]), (sizes["sk"], 0),
                                       (sizes["sk"], sizes["ct"]-1), (sizes["sk"], sizes["ct"]+1)):
                results = [api.dec(dseed, sk_bytes, ct_bytes, sk_claim, ct_claim) for api in apis]
                assert results[0] == results[1] and results[0][0] == -1
                assert results[0][1] == 0x12345678 and results[0][2] == b"\xa5"*sizes["ss"]
                for api in apis:
                    api.seed(dseed)
                    assert api.random() == results[0][-1]
                paired += 1
    for path in parent["raw_sha256"]:
        assert json.loads(Path(path).read_text())["public_case_fnv1a64"] == formal_checksums
    checks = integer_checks(apis)
    output = {
        "status": "PASS", "paired_exact_checks": paired, "cross_decapsulations": crosses,
        "actual_implicit_rejections": rejections, "formal_seed_full_records_per_side": 30,
        "independent_seed_cases": 10, "integer_checks": checks, "all90_checksums_per_side_reconstructed": True, "sizes": sizes,
        "libraries": parent["libraries"], "formal_full_records": records,
        "full_checksum_binding": "Actual public pk/message/empty sig/ct reconstruct all90 raw checksums per side; complete sk/ss/165-byte DRNG states exact.",
        "integer_oracle": "Python arbitrary precision mod QNTT; psi roots generated by bitreverse10 and verified against frozen tables; logn1..10 partial outputs.",
        "limitations": "Ordinary libraries/Python; no NULL, short physical buffers, sanitizer or allocation failure claims.",
    }
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({k: v for k, v in output.items() if k not in ("formal_full_records", "libraries")}))


if __name__ == "__main__":
    main()
