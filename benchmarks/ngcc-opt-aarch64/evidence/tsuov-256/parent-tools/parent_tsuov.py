"""Parent direct signature checks and formal checksum/full-secret reconstruction."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import random
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "breadth-r03"))
from parent_kem_api import Guard, U8, U64, PTR, LP

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")


class Buffer(Guard):
    def __init__(self, size, content=None, offset=0):
        self.size, self.offset = size, 32 + offset
        self.storage = (U8 * (size + 96))(*([0xA5] * (size + 96)))
        self.pointer = C.cast(C.byref(self.storage, self.offset), PTR)
        if content is not None:
            assert len(content) == size
            C.memmove(self.pointer, content, size)

    def bytes(self):
        self.check()
        return C.string_at(self.pointer, self.size)

    def check(self):
        data = bytes(self.storage)
        assert data[:self.offset] == b"\xa5" * self.offset
        assert data[self.offset + self.size:] == b"\xa5" * (96 - self.offset)


class API:
    def __init__(self, path):
        self.path = path
        self.lib = C.CDLL(path, mode=C.RTLD_LOCAL)
        self.ctx = (U8 * 165).in_dll(self.lib, "drng_algorithm")
        for name, args in {
            "ngcc_seed": [PTR, U64], "ngcc_random": [PTR, U64],
            "sig_keygen": [PTR, LP, PTR, LP],
            "sig_sign": [PTR, U64, PTR, U64, PTR, LP],
            "sig_verify": [PTR, U64, PTR, U64, PTR, U64],
        }.items():
            fn = getattr(self.lib, name)
            fn.argtypes, fn.restype = args, C.c_int
        self.sizes = {}
        for key, suffix in (("pk", "pk"), ("sk", "sk"), ("sig", "sn")):
            fn = getattr(self.lib, f"sig_get_{suffix}_len_bytes")
            fn.argtypes, fn.restype = [], U64
            self.sizes[key] = fn()

    def seed(self, value):
        seed = Buffer(len(value), value)
        assert self.lib.ngcc_seed(seed.pointer, len(value)) == 0
        assert seed.bytes() == value

    def state(self):
        return bytes(self.ctx)

    def probe(self):
        fn = self.lib.get_random_number
        fn.argtypes, fn.restype = [C.c_void_p, PTR, U64], C.c_int
        clone = (U8 * 165).from_buffer_copy(self.state())
        output = Buffer(64)
        assert fn(clone, output.pointer, 512) == 0
        return output.bytes(), bytes(clone)

    def keygen(self, offset):
        pk, sk = [Buffer(self.sizes[k], offset=offset) for k in ("pk", "sk")]
        pl, sl = U64(999), U64(999)
        rc = self.lib.sig_keygen(pk.pointer, C.byref(pl), sk.pointer, C.byref(sl))
        assert rc == 0 and (pl.value, sl.value) == (pk.size, sk.size)
        return pk.bytes(), sk.bytes(), self.state(), self.probe()

    def sign(self, sk_bytes, message, offset, claim=None):
        sk = Buffer(len(sk_bytes), sk_bytes, offset)
        m = Buffer(len(message), message, offset)
        signature = Buffer(self.sizes["sig"], offset=offset)
        length = U64(999)
        rc = self.lib.sig_sign(sk.pointer, len(sk_bytes) if claim is None else claim,
                               m.pointer, len(message), signature.pointer, C.byref(length))
        assert sk.bytes() == sk_bytes and m.bytes() == message
        return rc, length.value, signature.bytes(), self.state(), self.probe()

    def verify(self, pk_bytes, signature, message, offset, pk_claim=None, sig_claim=None):
        pk, sn, m = [Buffer(len(data), data, offset) for data in (pk_bytes, signature, message)]
        before = self.state()
        rc = self.lib.sig_verify(pk.pointer, len(pk_bytes) if pk_claim is None else pk_claim,
                                 sn.pointer, len(signature) if sig_claim is None else sig_claim,
                                 m.pointer, len(message))
        assert pk.bytes() == pk_bytes and sn.bytes() == signature and m.bytes() == message
        assert self.state() == before
        return rc, self.state(), self.probe()


def checksum(buffers):
    value = 14695981039346656037
    for data in buffers:
        for byte in len(data).to_bytes(8, "little") + data:
            value = ((value ^ byte) * 1099511628211) & ((1 << 64) - 1)
    return f"{value:016x}"


def bit_oracle(libraries):
    q, r_inv = 7681, pow(65536, -1, 7681)
    source = (REPO / "vendor/ngcc/sign-02/Implementations/Reference_Implementation/BiT-128/ntt.c").read_text()
    tables = {name: list(map(int, re.findall(r"\d+", re.search(r"static const int16_t " + name + r"\[BIT_N\] = \{(.*?)\};", source, re.S).group(1)))) for name in ("M", "Mn")}

    def transform(values, inverse):
        a = list(values)
        if inverse:
            t, m = 1, 256
            while m > 1:
                h = m // 2
                for i in range(h):
                    s = tables["Mn"][h+i]
                    for j in range(2*i*t, (2*i+1)*t):
                        u, v = a[j], a[j+t]
                        a[j], a[j+t] = (u+v) % q, ((u-v)*s*r_inv) % q
                t, m = t*2, m//2
            return [x*256*r_inv % q for x in a]
        t, m = 256, 1
        while m < 256:
            t //= 2
            for i in range(m):
                s = tables["M"][m+i]
                for j in range(2*i*t, (2*i+1)*t):
                    u, v = a[j], a[j+t]*s*r_inv % q
                    a[j], a[j+t] = (u+v) % q, (u-v) % q
            m *= 2
        return a

    rng = random.Random(0x424954504152454E54)
    vectors = [[n] * 256 for n in (0, 1, q-1, q//2)]
    vectors += [[rng.randrange(q) for _ in range(256)] for _ in range(124)]
    checks = 0
    for api in libraries:
        for name in ("ntt_forward", "ntt_inverse"):
            getattr(api.lib, name).argtypes = [C.POINTER(C.c_int16)]
            getattr(api.lib, name).restype = None
        for vector in vectors:
            for inverse in (False, True):
                raw = (C.c_int16 * 288)(*([23130]*16+vector+[23130]*16))
                getattr(api.lib, "ntt_inverse" if inverse else "ntt_forward")(
                    C.cast(C.byref(raw, 32), C.POINTER(C.c_int16)))
                assert list(raw)[16:272] == transform(vector, inverse)
                assert list(raw)[:16] == list(raw)[272:] == [23130]*16
                checks += 1
    return checks


def tsuov_oracle(library):
    fn = library.lib.pqf_tsuov256_dot4
    fn.argtypes, fn.restype = [PTR, PTR, PTR, PTR, C.c_size_t, C.POINTER(C.c_uint32)], None
    rng = random.Random(0x5453554F56504152)
    checks = 0
    for size in (0, 1, 2, 7, 8, 15, 16, 17, 31, 32, 33, 63, 64, 65, 96, 128, 160, 256, 1024, 65537):
        for pattern in range(4):
            planes = [bytes([255 if pattern == 0 else 30]) * size for _ in range(4)] if pattern < 2 else [bytes(rng.randrange(256 if pattern == 2 else 31) for _ in range(size)) for _ in range(4)]
            for offset in (0, 1, 7, 15):
                inputs = [Buffer(size, data, offset) for data in planes]
                output = (C.c_uint32 * 8)(*([0xA5A5A5A5] * 8))
                fn(*(g.pointer for g in inputs), size, C.cast(C.byref(output, 8), C.POINTER(C.c_uint32)))
                expected = [sum(a*b for a, b in zip(planes[i], planes[j])) & 0xffffffff
                            for i, j in ((0, 2), (1, 3), (0, 3), (1, 2))]
                assert list(output)[2:6] == expected
                assert list(output)[:2] == list(output)[6:] == [0xA5A5A5A5]*2
                for data, guard in zip(planes, inputs):
                    assert guard.bytes() == data
                checks += 1
    return checks


def main():
    name = sys.argv[1]
    parent = json.loads((HERE / (name + "-parent-review.json")).read_text())
    if len(sys.argv) == 4:
        parent["libraries"]["candidate"] = {"path": sys.argv[2], "sha256": hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest()}
        destination = Path(sys.argv[3])
    else:
        destination = HERE / (name + "-parent-api.json")
    apis = [API(parent["libraries"][side]["path"]) for side in ("installed", "candidate")]
    assert apis[0].sizes == apis[1].sizes
    formal_records, checksums = [], []
    paired, cross, failures = 0, 0, 0
    for case in range(46):
        formal = case < 30
        seed = bytes((j + (case >> ((j % 8)*8))) & 255 for j in range(48)) if formal else bytes((j*7+case*19) & 255 for j in range(48))
        length = 56 if formal else (0, 1, 7, 15, 16, 31, 32, 55, 56, 63, 64, 127, 128, 255, 256, 1024)[case-30]
        message = bytes(range(56)) if formal else bytes((i*13+case) & 255 for i in range(length))
        keys, signatures = [], []
        for api in apis:
            api.seed(seed)
            keys.append(api.keygen(case % 16))
        assert keys[0] == keys[1]
        paired += 1
        for api, key in zip(apis, keys):
            signatures.append(api.sign(key[1], message, (case+3) % 16))
        assert signatures[0] == signatures[1] and signatures[0][0] == 0
        assert signatures[0][1] == apis[0].sizes["sig"]
        paired += 1
        verified = [api.verify(key[0], signature[2], message, case % 16)
                    for api, key, signature in zip(apis, keys, signatures)]
        assert verified[0] == verified[1] and verified[0][0] == 0
        paired += 1
        for side, api in enumerate(apis):
            assert api.verify(keys[1-side][0], signatures[1-side][2], message, 7) == verified[side]
            cross += 1
        if formal:
            changed = bytes([message[0] ^ 128]) + message[1:]
            rejected = [api.verify(key[0], signature[2], changed, 1)
                        for api, key, signature in zip(apis, keys, signatures)]
            assert rejected[0] == rejected[1] and rejected[0][0] != 0
            failures += 1
            checksums.append(checksum((keys[0][0], changed, signatures[0][2], b"")))
            formal_records.append({
                "pk": keys[0][0].hex(), "sk": keys[0][1].hex(), "message": message.hex(),
                "signature": signatures[0][2].hex(), "keygen_drng": keys[0][2].hex(),
                "sign_drng": signatures[0][3].hex(), "verify_drng": verified[0][1].hex(),
                "post_verify_probe": verified[0][2][0].hex(), "public_case_fnv1a64": checksums[-1]})
        else:
            for position in (0, len(signatures[0][2])//2, len(signatures[0][2])-1):
                changed = bytearray(signatures[0][2])
                changed[position] ^= 128
                observed = [api.verify(key[0], bytes(changed), message, 15) for api, key in zip(apis, keys)]
                assert observed[0] == observed[1] and observed[0][0] != 0
                failures += 1
            for pk_claim, sig_claim in ((0, apis[0].sizes["sig"]), (apis[0].sizes["pk"]-1, apis[0].sizes["sig"]),
                                        (apis[0].sizes["pk"], 0), (apis[0].sizes["pk"], apis[0].sizes["sig"]-1)):
                observed = [api.verify(key[0], signatures[0][2], message, 3, pk_claim, sig_claim)
                            for api, key in zip(apis, keys)]
                assert observed[0] == observed[1]
                paired += 1
    for path in parent["raw_sha256"]:
        assert json.loads(Path(path).read_text())["public_case_fnv1a64"] == checksums
    integer_checks = bit_oracle(apis) if name == "bit128" else tsuov_oracle(apis[1])
    output = {
        "status": "PASS", "paired_exact_checks": paired, "cross_verifications": cross,
        "actual_rejections": failures, "formal_full_records_per_side": 30,
        "independent_seed_cases": 16, "integer_checks": integer_checks, "all90_checksums_per_side_reconstructed": True, "sizes": apis[0].sizes,
        "libraries": parent["libraries"], "formal_full_records": formal_records,
        "full_checksum_binding": "All 90 raw checksums/side reconstructed from actual pk, altered message, signature and empty ct.",
        "scope": "Full exact secrets, signatures, public keys, length/return contracts, 165-byte DRNG states/probes, guards, offsets and immutable inputs.",
        "limitations": "Ordinary modules and Python; no sanitizer claim, no allocation failure or NULL injection.",
    }
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({k: v for k, v in output.items() if k not in ("formal_full_records", "libraries")}))


if __name__ == "__main__":
    main()
