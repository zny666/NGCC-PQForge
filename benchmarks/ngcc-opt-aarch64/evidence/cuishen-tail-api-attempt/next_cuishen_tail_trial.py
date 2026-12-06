"""Shared Cuishen XAR trial; valid public API only, frozen three-way controls."""
from next_pair import H, R, C, budget, save, sha
from next_small_hash_trial import HashTrial
from next_hash_trial_verify import prepare, kat, checksum
from next_cuishen_model import digest
from next_cuishen_tail import source
from next_guarded_region import EndRegion
import ctypes as CT
import json
import random
import shutil
import sys

PARAMETERS = ("Cuishen-512", "Cuishen-768", "Cuishen-1024")
TRIAL = HashTrial("hash-06", PARAMETERS, C/"cuishen-tail-r117",
                  C/"feilian512-breadth-r23", __file__)


def setup():
    changes = {}
    for width in (512,768,1024):
        rel = f"vendor/ngcc-opt-aarch64/hash-06/glue/Cuishen-{width}.c"
        changes[rel] = ((R/rel).read_text(), source(width))
    TRIAL.stage(changes)
    helpers = [H/"next_cuishen_tail.py", H/"next_cuishen_model.py",
               H/"next_cuishen_oracle.py",
               *[H/f"next_cuishen_constants_{w}.c" for w in (512,768,1024)], H/"next_hash_trial_verify.py"]
    record = json.loads((TRIAL.lane/"frozen-inputs.json").read_text())
    record["helpers"].update({str(p):sha(p) for p in helpers})
    save(TRIAL.lane/"frozen-inputs.json", record)
    for p in helpers:
        shutil.copy2(p, TRIAL.lane/p.name)
    for name in ("pair4.S", "pair8.S", "pair_core.inc"):
        asm = "vendor/ngcc-opt-aarch64/hash-06/asm/"+name
        assert sha(TRIAL.lane/"current/project"/asm) == sha(TRIAL.lane/"candidate/project"/asm)


def full(t, p, side="candidate"):
    width = int(p.split("-")[-1])
    rate = 1024
    tail_limit = 768 if width == 512 else 512
    work = t.lane/p
    rng = random.Random(0x515348103)
    sizes = sorted(set(range(17)) | {rate*n+d for n in (1,2,3,4)
                    for d in (-9,-8,-7,-1,0,1,7,8,9)} | {448,8191,8192,65536} | {tail_limit+d for d in (-9,-8,-7,-1,0,1,7,8,9)} | {rate*n+d for n in (16,17,32) for d in (-1,0,1)})
    sizes = sorted(set(sizes) | {n*64+d for n in range(1,13) for d in (-1,0,1)})
    fns, libs = {}, {}
    records = []
    overlaps = abis = 0
    with budget.slot():
        for label in ("reference", "current", side):
            lib = CT.CDLL(str(t.module(p, label)))
            fn = lib.CryptHash
            fn.argtypes = [CT.c_int, CT.c_void_p, CT.c_uint64, CT.c_void_p]
            fn.restype = CT.c_int
            libs[label], fns[label] = lib, fn
        abi = CT.CDLL(str(t.lane/"abi.dylib")).pqf_check_abi
        abi.argtypes = [CT.c_void_p]*9
        abi.restype = CT.c_int
        for bits in sizes:
            msg = rng.randbytes((bits+7)//8)
            expected = digest(msg, bits, width)
            for label, fn in fns.items():
                src, out = EndRegion(msg), EndRegion(b"\xa5"*len(expected))
                try:
                    assert fn(width, src.pointer, bits, out.pointer) == 0
                    assert out.bytes() == expected and src.bytes() == msg, (p, label, bits)
                    if label != "reference":
                        assert abi(CT.cast(fn, CT.c_void_p), CT.c_void_p(width), src.pointer,
                            CT.c_void_p(bits), out.pointer, None, None, None, None) == 0
                        assert out.bytes() == expected and src.bytes() == msg
                        abis += 1
                finally:
                    src.close()
                    out.close()
            records.append(dict(bits=bits, output=expected.hex()))
            for delta in (-17,-1,0,1,17):
                start, dst = 64, 64+delta
                for label, fn in fns.items():
                    buf = (CT.c_ubyte*(max(start+len(msg),dst+len(expected))+32))()
                    CT.memset(buf, 0xa5, len(buf))
                    base = CT.addressof(buf)
                    CT.memmove(base+start, msg, len(msg))
                    want = bytearray(bytes(buf))
                    want[dst:dst+len(expected)] = expected
                    assert fn(width, base+start, bits, base+dst) == 0
                    assert bytes(buf) == want, (p, label, bits, delta)
                    overlaps += 1
        for label, fn in fns.items():
            out = (CT.c_ubyte*(width//8))(*([0xa5]*(width//8)))
            assert fn(width, None, 0, out) == 0 and bytes(out) == digest(b"", 0, width)
            CT.memset(out, 0xa5, width//8)
            assert fn(width, None, 1, out) == -1
            assert fn(width-1, None, 0, out) == -1
            assert fn(width, None, 0, None) == -1
            assert bytes(out) == b"\xa5"*(width//8)
        message = bytes(range(56))
        altered = bytes([128])+message[1:]
        original, changed = digest(message, 448, width), digest(altered, 448, width)
        assert original != changed
        fingerprints = []
        for case in range(30):
            seedbytes = bytes((j+(case >> ((j%8)*8))) & 255 for j in range(48))
            for label, lib in libs.items():
                seed = (CT.c_ubyte*48).from_buffer_copy(seedbytes)
                lib.ngcc_seed.argtypes = [CT.c_void_p, CT.c_size_t]
                lib.ngcc_seed.restype = CT.c_int
                assert lib.ngcc_seed(seed, 48) == 0
                ctx = (CT.c_ubyte*165).in_dll(lib, "drng_algorithm")
                before = bytes(ctx)
                for data, expected in ((message, original), (message, original), (altered, changed)):
                    src, out = EndRegion(data), EndRegion(b"\xa5"*len(expected))
                    try:
                        assert fns[label](width, src.pointer, 448, out.pointer) == 0
                        assert out.bytes() == expected and src.bytes() == data
                        assert bytes(ctx) == before and bytes(seed) == seedbytes
                    finally:
                        src.close()
                        out.close()
            fingerprints.append(checksum((altered, original)))
    save(work/("api-"+side+".json"), dict(status="PASS", integer_records=records,
        overlap_checks=overlaps, abi_checks=abis, drng_records=30, runner_fingerprints=fingerprints,
        libraries={s:sha(t.module(p,s)) for s in libs}, model_sha256=sha(H/"next_cuishen_model.py"),
        scope="Valid Cuishen digest widths; independent OCTARX integer digest, page ends, overlap, ABI, RNG."))
    print("Cuishen FULL API PASS", p, side, len(records), overlaps, flush=True)
    return fingerprints


def cohort():
    t = TRIAL
    t.frozen()
    prepare(t)
    decisions, fingerprints = {}, {}
    for p in PARAMETERS:
        (t.lane/p).mkdir()
        t.build(p, "current")
        t.build(p, "candidate")
        fingerprints[p] = full(t, p)
        for side in ("reference", "current", "candidate"):
            kat(t, p, side)
        decisions[p] = "PROMOTE" if t.timing(p, fingerprints[p]) else "HOLD"
        save(t.lane/p/"parameter-completed.json", dict(status="PASS", decision=decisions[p],
                                                     publication_pending=True))
    shared = all(v == "PROMOTE" for v in decisions.values())
    if shared:
        for p in PARAMETERS:
            t.build(p, "parent")
            assert full(t, p, "parent") == fingerprints[p]
            kat(t, p, "parent")
    t.frozen()
    save(t.lane/"cohort-completed.json", dict(status="PASS", decisions=decisions,
        shared_decision="PROMOTE" if shared else "HOLD", publication_pending=True))
    print("Cuishen DIRECT TAIL WORDS COHORT FINISHED", json.dumps(decisions), "SHARED", shared, flush=True)


if __name__ == "__main__":
    {"setup": setup, "cohort": cohort}[sys.argv[1]]()
