"""Independent polynomial long division and exhaustive inverse search."""
import ctypes
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "breadth-r06"))
from parent_signature_api import API, Buffer, U64, checksum

class ChinithAPI(API):
    def keygen(self, offset):
        pk, sk = [Buffer(self.sizes[k], offset=offset) for k in ("pk", "sk")]
        pl, sl = U64(pk.size), U64(sk.size)
        assert self.lib.sig_keygen(pk.pointer, ctypes.byref(pl), sk.pointer, ctypes.byref(sl)) == 0
        assert (pl.value, sl.value) == (pk.size, sk.size)
        return pk.bytes(), sk.bytes(), self.state(), self.probe()

    def sign(self, sk_bytes, message, offset):
        sk = Buffer(len(sk_bytes), sk_bytes, offset)
        source = Buffer(len(message), message, offset)
        signature = Buffer(self.sizes["sig"], offset=offset)
        length = U64(signature.size)
        rc = self.lib.sig_sign(sk.pointer, sk.size, source.pointer, source.size,
            signature.pointer, ctypes.byref(length))
        assert sk.bytes() == sk_bytes and source.bytes() == message
        return rc, length.value, signature.bytes(), self.state(), self.probe()

def product(a, b):
    value = 0
    for bit in range(8):
        if (b >> bit) & 1:
            value ^= a << bit
    for bit in range(14, 7, -1):
        if (value >> bit) & 1:
            value ^= 0x1f5 << (bit - 8)
    return value

def main():
    parent = json.loads((HERE / "chinith128f-parent-review.json").read_bytes())
    libraries = dict(parent["libraries"])
    libraries["candidate"] = dict(path=sys.argv[1],
        sha256=hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest())
    apis = [ctypes.CDLL(libraries[side]["path"], mode=ctypes.RTLD_LOCAL) for side in ("installed", "candidate")]
    for api in apis:
        api.bf8_inv_sm4.argtypes = [ctypes.c_uint8]
        api.bf8_inv_sm4.restype = ctypes.c_uint8
    records = []
    for a in range(256):
        expected = 0 if a == 0 else next(b for b in range(1, 256) if product(a, b) == 1)
        observed = [api.bf8_inv_sm4(a) for api in apis]
        assert observed == [expected, expected]
        records.append(dict(input=a, inverse=expected, observed=observed))
    full = [ChinithAPI(libraries[side]["path"]) for side in ("installed", "candidate")]
    assert full[0].sizes == full[1].sizes
    formal, checksums = [], []
    message = bytes(range(56))
    altered = bytes([message[0] ^ 128]) + message[1:]
    for case in range(30):
        seed = bytes((j + (case >> ((j % 8) * 8))) & 255 for j in range(48))
        keys, signatures = [], []
        for api in full:
            api.seed(seed)
            keys.append(api.keygen(case % 16))
        assert keys[0] == keys[1]
        for api, key in zip(full, keys):
            signatures.append(api.sign(key[1], message, case % 16))
        assert signatures[0] == signatures[1]
        assert signatures[0][0] == 0 and signatures[0][1] == full[0].sizes["sig"]
        verified = [api.verify(key[0], signature[2], message, case % 16)
            for api, key, signature in zip(full, keys, signatures)]
        assert verified[0] == verified[1] and verified[0][0] == 0
        rejected = [api.verify(key[0], signature[2], altered, case % 16)
            for api, key, signature in zip(full, keys, signatures)]
        assert rejected[0] == rejected[1] and rejected[0][0] == -1
        checksums.append(checksum((keys[0][0], altered, signatures[0][2], b"")))
        formal.append(dict(seed=seed.hex(), message=message.hex(), checksum_message=altered.hex(),
            pk=keys[0][0].hex(), sk=keys[0][1].hex(), signature=signatures[0][2].hex(),
            keygen_drng=keys[0][2].hex(), sign_drng=signatures[0][3].hex(),
            verify_drng=verified[0][1].hex(), post_verify_probe=verified[0][2][0].hex(),
            public_case_fnv1a64=checksums[-1]))
    for raw in parent["raw_sha256"]:
        assert json.loads(Path(raw).read_bytes())["public_case_fnv1a64"] == checksums
    report = dict(status="PASS", libraries=libraries, paired_exact_checks=256 + 90,
        independent_integer_checks=512, records=records, formal_full_records=formal,
        formal_full_records_per_side=30, all90_checksums_per_side_reconstructed=True,
        scope="All 256 byte inputs including zero; independent full polynomial product and long division modulo0x1f5, inverse enumeration.",
        limitations="Ordinary compiled modules; no sanitizer or dynamic register sentinel claim.")
    Path(sys.argv[2]).write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(dict(status="PASS", paired_exact_checks=256, independent_integer_checks=512)))

if __name__ == "__main__":
    main()
