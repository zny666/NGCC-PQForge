import ctypes as C
import json
import sys
import shutil
import hashlib
from pathlib import Path
from driver import L, PY, run, lib, ref, save, sha
sys.path.insert(0, str(L / "parent-tools"))
import parent_kem_api as parent


class OffsetGuard(parent.Guard):
    offset = 0
    def __init__(self, size, content=None):
        self.size = size
        self.start = 32 + type(self).offset
        self.storage = (parent.U8 * (size + self.start + 32))(*([0xA5] * (size+self.start+32)))
        self.pointer = C.cast(C.byref(self.storage, self.start), parent.PTR)
        if content is not None:
            assert len(content) == size
            C.memmove(self.pointer, content, size)
    def bytes(self):
        self.check()
        return bytes(self.storage)[self.start:self.start+self.size]
    def check(self):
        data = bytes(self.storage)
        assert data[:self.start] == b"\xA5"*self.start and data[-32:] == b"\xA5"*32


class API(parent.API):
    def random(self):
        state = bytes((parent.U8 * 165).in_dll(self.lib, "drng_algorithm"))
        out = OffsetGuard(64)
        assert self.lib.ngcc_random(out.pointer, 64 * 8) == 0
        tail = out.bytes()
        after = bytes((parent.U8 * 165).in_dll(self.lib, "drng_algorithm"))
        return state + tail + after


def api_check():
    parent.Guard = OffsetGuard
    apis = [API(lib(s)) for s in ("installed", "candidate")]
    assert apis[0].sizes == apis[1].sizes
    records, exact, cross, failures, rejections = [], 0, 0, 0, 0
    def equal(label, values):
        nonlocal exact
        assert values[0] == values[1], label
        exact += 1
        records.append({"case": label, "exact_equal": True, "observed": parent.record(values[0]),
                        "complete": [v.hex() if isinstance(v, bytes) else v for v in values[0]]})
        return values[0]
    for offset in (0, 1, 3, 7, 15):
        OffsetGuard.offset = offset
        for case in range(6):
            label = f"offset{offset}/seed{case}"
            seed = bytes((17*case+i) % 256 for i in range(48))
            es = bytes((29*case+3*i+1) % 256 for i in range(48))
            ds = bytes((31*case+7*i+2) % 256 for i in range(48))
            kg = [a.keygen(seed) for a in apis]
            _, _, _, pk, sk, _ = equal(label+"/keygen", kg)
            enc = [a.enc(es, pk) for a in apis]
            status, sl, cl, secret, ct, _ = equal(label+"/encaps", enc)
            assert status == 0 and sl == len(secret) and cl == len(ct)
            dec = equal(label+"/decaps", [a.dec(ds, sk, ct) for a in apis])
            assert dec[:3] == (0, len(secret), secret)
            for consumer in range(2):
                other = 1-consumer
                value = apis[consumer].dec(ds, kg[other][4], enc[other][4])
                assert value == dec
                records.append({"case": label+f"/cross{consumer}", "observed": parent.record(value),
                                "complete": [v.hex() if isinstance(v, bytes) else v for v in value]})
                cross += 1
            for pos in (0, len(ct)//2, len(ct)-1):
                bad = bytearray(ct); bad[pos] ^= 0x80
                out = equal(label+f"/corrupt{pos}", [a.dec(ds, sk, bytes(bad)) for a in apis])
                assert out[0] == 0 and out[1] == len(secret) and out[2] != secret
                # Independently derive the implicit rejection secret H(K' || ct || 43).
                h = apis[0].lib.pseudohash
                h.argtypes = [C.c_int, parent.PTR, parent.U64, parent.PTR]
                msg = sk[3*1024//2+32:3*1024//2+64] + bytes(bad) + b"\x2b"
                inp, result = OffsetGuard(len(msg), msg), OffsetGuard(64)
                h(512, inp.pointer, len(msg)*8, result.pointer)
                assert out[2] == result.bytes()[:32] and inp.bytes() == msg
                rejections += 1
            for claim in (0, len(pk)-1, len(pk)+1):
                # Allocate the extra hashed byte inside the physical buffer, not a guard.
                physical = pk + b"\x00"
                equal(label+f"/pkclaim{claim}", [a.enc(es, physical, claim) for a in apis])
            for field, size in (("sk", len(sk)), ("ct", len(ct))):
                for claim in (0, size-1, size+1):
                    kwargs = {field+"_claimed": claim}
                    out = equal(label+f"/{field}claim{claim}", [a.dec(ds, sk, ct, **kwargs) for a in apis])
                    assert out[0] == -1 and out[1] == 0x12345678 and out[2] == b"\xA5"*len(secret)
                    for a in apis:
                        a.seed(ds)
                        assert a.random() == out[-1]
                    failures += 1
    save(L/"direct-api.json", {
        "status": "PASS", "sizes": apis[0].sizes, "paired_exact_checks": exact,
        "cross_decapsulations": cross, "length_failures": failures,
        "independently_checked_implicit_rejections": rejections, "offsets": [0,1,3,7,15],
        "drng": "165-byte actual state before + 64 next bytes + 165-byte state after, all exact",
        "guards": "at least 32 bytes both boundaries; all inputs immutable",
        "libraries": [{"path": str(a.path), "sha256": sha(a.path)} for a in apis],
        "limitations": "No NULL or physically short buffers; ordinary libraries, no API sanitizer claim",
        "records": records})
    print("direct API PASS", exact, cross, failures, rejections)


def main():
    action = sys.argv[1]
    if action == "build":
        run(["clang", "-O2", "-g", "-std=gnu11", "-fsanitize=address,undefined",
             "-fno-sanitize-recover=all", "-I"+str(ref("candidate")),
             L/"oracle.c", L/"forward.S", "-o", L/"oracle"], "build-oracle")
        api = L/"candidate/work/api"
        run(["clang", "-O2", "-I"+str(api), api/"ngcc_kat.c", api/"drng.c",
             "-o", L/"kat-runner"], "build-kat")
        for side in ("installed", "candidate"):
            (L/("kat-"+side)).mkdir()
            run([L/"kat-runner", "--count", "100", "--out-dir", L/("kat-"+side),
                 "--kat-dir", ref("installed").parent.parent.parent/"KAT",
                 lib(side)], "kat-"+side, accepted=(0,2))
    if action in ("build", "kat-verify"):
        a = list((L/"kat-installed").glob("*"))
        b = list((L/"kat-candidate").glob("*"))
        assert len(a) == len(b) == 1 and a[0].name == b[0].name
        assert a[0].read_bytes() == b[0].read_bytes()
        data = a[0].read_text()
        count = sum(line.startswith("Count =") for line in data.splitlines())
        assert count == 100
        canonical = "".join(line.rstrip("\r \t")+"\n" for line in data.split("\n") if line.rstrip("\r \t"))
        digest = hashlib.sha256(canonical.encode()).hexdigest()
        manifest = ref("installed").parent.parent.parent/"kat.sha256"
        lines = [line.split() for line in manifest.read_text().splitlines()]
        official = [line for line in lines if line[2] == "yuanyang-1024/KAT_KEM_yuanyang-1024.txt"]
        assert len(official) == 1 and official[0][1] == "strict"
        prefixes = {}
        for records in (10, 100):
            text = data.split(f"Count = {records}\n")[0]
            canon = "".join(line.rstrip("\r \t")+"\n" for line in text.split("\n") if line.rstrip("\r \t"))
            prefixes[str(records)] = hashlib.sha256(canon.encode()).hexdigest()
        match = [int(n) for n, value in prefixes.items() if value == official[0][0]]
        save(L/"kat-parity.json", {"status": "PASS", "records_per_side": count,
             "complete_file_exact_equal": True, "sha256": sha(a[0]),
             "official_status": "PASS" if match else "MISMATCH of installed reference and candidate equally; no official-vector PASS claim",
             "official_matched_records": match, "official_expected_sha256": official[0][0],
             "prefix_sha256": prefixes,
             "official_manifest": str(manifest), "canonical_sha256": digest,
             "metadata_alias": "YuanYang-KEM", "physical_parameter": "yuanyang-1024"})
    elif action == "api":
        api_check()
    elif action not in ("build", "kat-verify"):
        raise ValueError(action)


if __name__ == "__main__":
    main()
