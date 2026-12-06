"""Full KEM outputs and uninterrupted DRNG replay bound to all formal samples."""
import ctypes as CT
import json
import sys
from next_pair import H, R, C, PY, paths, libraries, run, save, sha
sys.path.insert(0, str(H.parent / "breadth-r03"))
from parent_kem_api import API as BaseAPI, U8, U64
sys.path.insert(0, str(H.parent / "breadth-r06"))
from parent_signature_api import Buffer, checksum


class API(BaseAPI):
    def __init__(self, path):
        super().__init__(path)
        self.ctx = (U8 * 165).in_dll(self.lib, "drng_algorithm")

    def state(self):
        return bytes(self.ctx)

    def probe(self):
        fn = self.lib.get_random_number
        fn.argtypes, fn.restype = [CT.c_void_p, CT.c_void_p, U64], CT.c_int
        clone = (U8 * 165).from_buffer_copy(self.state())
        out = Buffer(64)
        assert fn(clone, out.pointer, 512) == 0
        return out.bytes(), bytes(clone)

    def keygen(self, offset):
        pk, sk = [Buffer(self.sizes[k], offset=offset) for k in ("pk", "sk")]
        pl, sl = U64(999), U64(999)
        rc = self.lib.kem_keygen(pk.pointer, CT.byref(pl), sk.pointer, CT.byref(sl))
        assert rc == 0 and (pl.value, sl.value) == (pk.size, sk.size)
        return pk.bytes(), sk.bytes(), self.state(), self.probe()

    def enc(self, pk_bytes, offset, claim=None):
        pk = Buffer(len(pk_bytes), pk_bytes, offset)
        ss, ct = [Buffer(self.sizes[k], offset=offset) for k in ("ss", "ct")]
        sl, cl = U64(999), U64(999)
        rc = self.lib.kem_enc(pk.pointer, pk.size if claim is None else claim,
                             ss.pointer, CT.byref(sl), ct.pointer, CT.byref(cl))
        assert pk.bytes() == pk_bytes
        return rc, sl.value, cl.value, ss.bytes(), ct.bytes(), self.state(), self.probe()

    def dec(self, sk_bytes, ct_bytes, offset, sk_claim=None, ct_claim=None):
        sk, ct = [Buffer(len(data), data, offset) for data in (sk_bytes, ct_bytes)]
        ss, sl = Buffer(self.sizes["ss"], offset=offset), U64(999)
        rc = self.lib.kem_dec(sk.pointer, sk.size if sk_claim is None else sk_claim,
                             ct.pointer, ct.size if ct_claim is None else ct_claim,
                             ss.pointer, CT.byref(sl))
        assert sk.bytes() == sk_bytes and ct.bytes() == ct_bytes
        return rc, sl.value, ss.bytes(), self.state(), self.probe()


def target(name, side):
    identity, parameter, lane = paths(name)
    return libraries(name)[1] if side == "candidate" else (
        lane / side / "build/modules" / identity / "lib" / f"lib{parameter}.so")


def verify(name, side, bound):
    assert name in ("pike2", "pike3")
    _, _, lane = paths(name)
    apis = [API(p) for p in (libraries(name)[0], target(name, side))]
    assert apis[0].sizes == apis[1].sizes
    formal, checksums, paired, cross, mutation_checks = [], [], 0, 0, 0
    for case in range(36):
        seed = (bytes((j + (case >> ((j % 8) * 8))) & 255 for j in range(48))
                if case < 30 else bytes((j * 7 + case * 19) & 255 for j in range(48)))
        for api in apis:
            api.seed(seed)
        keys = [api.keygen(case % 16) for api in apis]
        assert keys[0] == keys[1]
        enc = [api.enc(key[0], (case + 3) % 16) for api, key in zip(apis, keys)]
        assert enc[0] == enc[1]
        assert enc[0][0] == 0 and enc[0][1:3] == (apis[0].sizes["ss"], apis[0].sizes["ct"])
        dec = [api.dec(key[1], output[4], (case + 7) % 16)
               for api, key, output in zip(apis, keys, enc)]
        assert dec[0] == dec[1] and dec[0][0] == 0
        assert dec[0][1] == apis[0].sizes["ss"] and dec[0][2] == enc[0][3]
        paired += 3
        if case < 30:
            fingerprint = checksum((keys[0][0], bytes(range(56)), b"", enc[0][4]))
            checksums.append(fingerprint)
            formal.append(dict(seed=seed.hex(), pk=keys[0][0].hex(), sk=keys[0][1].hex(),
                ct=enc[0][4].hex(), ss=enc[0][3].hex(),
                keygen_drng=keys[0][2].hex(), encaps_drng=enc[0][5].hex(),
                decaps_drng=dec[0][3].hex(), post_decaps_probe=dec[0][4][0].hex(),
                public_case_fnv1a64=fingerprint))
        else:
            # Reset to the actual pre-decapsulation state so crossing consumes
            # the other side's key/ciphertext with exactly the same DRNG stream.
            before = enc[0][5]
            for i, api in enumerate(apis):
                CT.memmove(api.ctx, before, 165)
                assert api.dec(keys[1-i][1], enc[1-i][4], 15) == dec[i]
                cross += 1
            for position in sorted({0, len(enc[0][4]) // 2, len(enc[0][4]) - 1}):
                corrupt = bytearray(enc[0][4])
                corrupt[position] ^= 128
                observed = []
                for api in apis:
                    CT.memmove(api.ctx, before, 165)
                    observed.append(api.dec(keys[0][1], bytes(corrupt), 1))
                assert observed[0] == observed[1]
                paired += 1
                mutation_checks += 1
            for kind, claim in (("pk", 0), ("pk", len(keys[0][0])-1),
                                ("sk", 0), ("sk", len(keys[0][1])-1),
                                ("ct", 0), ("ct", len(enc[0][4])-1)):
                observed = []
                for api in apis:
                    CT.memmove(api.ctx, keys[0][2] if kind == "pk" else before, 165)
                    observed.append(api.enc(keys[0][0], 7, claim) if kind == "pk" else
                        api.dec(keys[0][1], enc[0][4], 7,
                                sk_claim=claim if kind == "sk" else None,
                                ct_claim=claim if kind == "ct" else None))
                assert observed[0] == observed[1]
                paired += 1
    raw = {}
    if bound:
        for side_name in ("installed", "candidate", "current"):
            for batch in range(3):
                filename = (f"incremental-current-{batch}.json" if side_name == "current"
                            else f"formal-{side_name}-{batch}.json")
                path = lane / filename
                data = json.loads(path.read_text())
                assert data["samples"] == 30 and data["public_case_fnv1a64"] == checksums
                raw[str(path)] = sha(path)
        assert len(raw) == 9
    component = json.loads((lane / ("component-" + side + ".json")).read_text())
    assert component["status"] == "PASS" and component["integer_checks"] == 632
    assert component["library"]["sha256"] == sha(target(name, side))
    save(lane / ("api-" + side + ("-bound" if bound else "") + ".json"), dict(
        status="PASS", paired_exact_checks=paired, cross_decapsulations=cross,
        ciphertext_mutation_parity_checks=mutation_checks, formal_full_records_per_side=30,
        independent_seed_cases=6, integer_checks=component["integer_checks"],
        formal_full_records=formal, all90_checksums_per_side_reconstructed=bound,
        raw_sha256=raw, sizes=apis[0].sizes,
        libraries=[dict(path=str(api.path), sha256=sha(api.path)) for api in apis],
        scope="Exact pk/sk/ct/ss, lengths/returns, uninterrupted DRNG165 and cloned probes; offsets, sentinels, immutable inputs, cross-decapsulation, malformed-claim and mutated-ciphertext parity; actual full-module integer field and ABI checks.",
        limitations="Bounded native/Python checks; no sanitizer or official-vector claim; no physically short allocation or NULL/failure injection."))
    print(json.dumps(dict(name=name, side=side, status="PASS", paired=paired,
                          cross=cross, integer=632)), flush=True)


def check(name, side="candidate", bound=True):
    _, _, lane = paths(name)
    if not (lane / ("abi-" + side + ".exit.json")).exists():
        run(lane, "abi-" + side, [PY, "-B", H.parent / "run_four_native.py",
            PY, "-B", H / "next_pike_components.py", name, side])
    run(lane, "api-" + side + ("-bound" if bound else ""),
        [PY, "-B", H.parent / "run_four_native.py", PY, "-B",
         __file__, "verify", name, side, str(int(bound))])


def prepare(name):
    _, _, lane = paths(name)
    run(lane, "abi-compile", ["clang", "-O2", "-dynamiclib", C / "abi8.S",
                            "-o", lane / "abi.dylib"])
    api = R / "vendor/ngcc/api"
    run(lane, "kat-compile", ["clang", "-O2", "-std=gnu11", "-I" + str(api),
                            api / "ngcc_kat.c", api / "drng.c", "-o", lane / "ngcc_kat"])
    for side, lib in zip(("installed", "candidate"), libraries(name)):
        folder = lane / ("kat-" + side)
        folder.mkdir()
        run(lane, "kat-" + side, [lane / "ngcc_kat", "--out-dir", folder,
                                "--count", "100", "--timeout", "0", lib], allowed=(0, 2))
    a, b = [list((lane / ("kat-" + side)).glob("KAT_*.txt"))
            for side in ("installed", "candidate")]
    assert len(a) == len(b) == 1 and a[0].name == b[0].name
    assert a[0].read_bytes() == b[0].read_bytes() and a[0].read_text().count("Count = ") == 100
    save(lane / "kat-parity.json", dict(status="PASS", records_per_side=100,
        full_file_equal=True, sha256=sha(a[0]), official_vectors_checked=False))
    check(name, bound=False)


if __name__ == "__main__":
    action, name, *rest = sys.argv[1:]
    if action == "verify":
        verify(name, rest[0], bool(int(rest[1])))
    elif action == "prepare":
        prepare(name)
    elif action == "bound":
        check(name, rest[0] if rest else "candidate")
    else:
        raise ValueError(action)
