"""Byte-complete replay of the frozen runner's continuous per-sample DRNG."""
import ctypes as C
import json
from correctness import API, OffsetGuard, parent
from driver import L, lib, save, sha

parent.Guard = OffsetGuard

def checksum(buffers):
    v = 14695981039346656037
    for b in buffers:
        for x in len(b).to_bytes(8, "little") + b:
            v = ((v ^ x) * 1099511628211) & ((1 << 64) - 1)
    return f"{v:016x}"

def replay(side):
    api = API(lib(side))
    records = []
    for sample in range(30):
        OffsetGuard.offset = (0, 1, 3, 7, 15)[sample % 5]
        seed = bytes((j + (sample >> ((j % 8) * 8))) & 255 for j in range(48))
        message = bytes(range(56))
        api.seed(seed)
        state = (parent.U8 * 165).in_dll(api.lib, "drng_algorithm")
        def rng():
            before = bytes(state)
            stream = api.random()
            assert stream[:165] == before
            C.memmove(C.addressof(state), before, len(before))
            return {"state": before.hex(), "next64": stream[165:229].hex(),
                    "state_after_next64": stream[229:].hex()}
        pk, sk, ct, ss, received = [OffsetGuard(api.sizes[k]) for k in ("pk", "sk", "ct", "ss", "ss")]
        pl, sl, cl, ssl, rsl = [parent.U64(0x12345678) for _ in range(5)]
        f = api.lib
        rc = f.kem_keygen(pk.pointer, C.byref(pl), sk.pointer, C.byref(sl))
        assert rc == 0 and (pl.value, sl.value) == (pk.size, sk.size)
        kg = {"status": rc, "pk_len": pl.value, "sk_len": sl.value,
              "pk": pk.bytes().hex(), "sk": sk.bytes().hex(), "drng": rng()}
        pk_before = pk.bytes()
        rc = f.kem_enc(pk.pointer, pl.value, ss.pointer, C.byref(ssl), ct.pointer, C.byref(cl))
        assert rc == 0 and (ssl.value, cl.value) == (ss.size, ct.size)
        assert pk.bytes() == pk_before
        enc = {"status": rc, "ct_len": cl.value, "ss_len": ssl.value,
               "ct": ct.bytes().hex(), "ss": ss.bytes().hex(), "drng": rng()}
        sk_before, ct_before = sk.bytes(), ct.bytes()
        rc = f.kem_dec(sk.pointer, sl.value, ct.pointer, cl.value, received.pointer, C.byref(rsl))
        assert rc == 0 and rsl.value == ss.size and received.bytes() == ss.bytes()
        assert sk.bytes() == sk_before and ct.bytes() == ct_before
        dec = {"status": rc, "ss_len": rsl.value, "ss": received.bytes().hex(), "drng": rng()}
        records.append({"sample": sample, "seed": seed.hex(), "message": message.hex(),
            "keygen": kg, "encaps": enc, "decaps": dec,
            "public_fnv1a64": checksum([pk.bytes(), message, b"", ct.bytes()])})
    save(L / f"complete-runner-records-{side}.json", {
        "physical_parameter": "yuanyang-1024", "reference_metadata_instance": "YuanYang-KEM",
        "library_sha256": sha(lib(side)), "records": records})
    for batch in range(3):
        data = json.loads((L / f"formal-{side}-{batch}.json").read_text())
        assert data["public_case_fnv1a64"] == [r["public_fnv1a64"] for r in records]
    return records

if __name__ == "__main__":
    a, b = replay("installed"), replay("candidate")
    assert a == b
    save(L / "complete-runner-parity.json", {"status": "PASS", "records_per_side": 30,
        "bound_formal_batches_per_side": 3, "reconstructed_checksums_per_side": 90,
        "full_pk_sk_ct_ss_status_lengths_drng_equal": True,
        "seed_schedule": "original-48-byte-sample-index-v1", "message_bytes": 56,
        "peeking": "post-operation state+next64+resulting state recorded; state restored before next API",
        "files": {s: sha(L / f"complete-runner-records-{s}.json") for s in ("installed", "candidate")}})
    print("complete runner records PASS: 30 per side; 90 checksums per side reconstructed")
