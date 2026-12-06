"""Complete small-hash API/KAT checks with explicit trial and integer oracle."""
import ctypes as CT
import json
import random
import sys
from next_pair import H, R, C, budget, run, save, sha
from next_guarded_region import EndRegion
sys.path.insert(0, str(H.parent/"breadth-r06"))
from parent_signature_api import checksum


def verify(trial, parameter, full_digest, width_bits, rate_bits, side="candidate", truncation=False):
    work = trial.lane/parameter
    libraries, functions = {}, {}
    for label in ("reference", "current", side):
        lib = CT.CDLL(str(trial.module(parameter, label)))
        fn = lib.CryptHash
        fn.argtypes, fn.restype = [CT.c_int, CT.c_void_p, CT.c_ulonglong, CT.c_void_p], CT.c_int
        libraries[label], functions[label] = lib, fn
    lengths = sorted(set(range(17)) | {n*rate_bits+d for n in (1, 2, 3, 4)
                    for d in (-9, -8, -7, -1, 0, 1, 7, 8, 9)} | {448, 8191, 8192, 65536})
    rng = random.Random(0x1080)
    records, overlap_checks = [], 0
    with budget.slot():
        for case, bits in enumerate(lengths):
            message = bytes(rng.getrandbits(8) for _ in range((bits+7)//8))
            full = full_digest(message, bits)
            assert len(full) == width_bits//8
            requests = ((range(1, width_bits+1) if bits in (0, 448, rate_bits-1, rate_bits, rate_bits+1)
                        else (1, 7, 8, width_bits-1, width_bits)) if truncation else (width_bits,))
            for requested in requests:
                expected = bytearray(full[:(requested+7)//8])
                if requested%8:
                    expected[-1] &= (255 << (8-requested%8)) & 255
                for label, fn in functions.items():
                    source, out = EndRegion(message), EndRegion(b"\xa5"*len(expected))
                    try:
                        assert fn(requested, source.pointer, bits, out.pointer) == 0
                        assert out.bytes() == expected and source.bytes() == message, (label, bits, requested)
                    finally:
                        source.close()
                        out.close()
                records.append({"bits": bits, "requested": requested, "output": expected.hex()})
            for delta in (-7, 0, 7):
                start = 32+max(0, -delta)
                out_start = start+delta
                end = max(start+len(message), out_start+len(full))
                for label, fn in functions.items():
                    buf = (CT.c_ubyte*(end+32))(*([0xa5]*(end+32)))
                    address = CT.addressof(buf)
                    CT.memmove(address+start, message, len(message))
                    expected = bytearray(bytes(buf))
                    expected[out_start:out_start+len(full)] = full
                    assert fn(width_bits, address+start, bits, address+out_start) == 0
                    assert bytes(buf) == expected
                    overlap_checks += 1
        # Status and output behavior are compared to the exact reference API.
        statuses = []
        for requested, null_input, bits, null_output in (
            (-1, False, 1, False), (0, False, 1, False),
            (width_bits+1, False, 1, False), (2048, False, 1, False),
            (width_bits, True, 0, False), (width_bits, True, 1, False),
            (width_bits, True, 0, True)):
            observed = []
            for label, fn in functions.items():
                source, out = EndRegion(b"\x80"), EndRegion(b"\xa5"*256)
                try:
                    rc = fn(requested, None if null_input else source.pointer, bits,
                            None if null_output else out.pointer)
                    observed.append((rc, out.bytes()))
                finally:
                    source.close()
                    out.close()
            assert observed[0] == observed[1] == observed[2]
            statuses.append({"requested": requested, "null_input": null_input,
                             "bits": bits, "null_output": null_output, "return": observed[0][0]})
        message, altered = bytes(range(56)), bytes([128])+bytes(range(1, 56))
        full = full_digest(message, 448)
        changed = full_digest(altered, 448)
        assert changed != full
        fingerprints = []
        for case in range(30):
            seed_bytes = bytes((j+(case >> ((j%8)*8))) & 255 for j in range(48))
            for label, lib in libraries.items():
                seed = (CT.c_ubyte*48).from_buffer_copy(seed_bytes)
                lib.ngcc_seed.argtypes, lib.ngcc_seed.restype = [CT.c_void_p, CT.c_size_t], CT.c_int
                assert lib.ngcc_seed(seed, 48) == 0
                context = (CT.c_ubyte*165).in_dll(lib, "drng_algorithm")
                before = bytes(context)
                for data, expected in ((message, full), (message, full), (altered, changed)):
                    source, out = EndRegion(data), EndRegion(b"\xa5"*len(expected))
                    try:
                        assert functions[label](width_bits, source.pointer, 448, out.pointer) == 0
                        assert out.bytes() == expected and source.bytes() == data
                        assert bytes(context) == before and bytes(seed) == seed_bytes
                    finally:
                        source.close()
                        out.close()
            fingerprints.append(checksum((altered, full)))
        abi = CT.CDLL(str(trial.lane/"abi.dylib")).pqf_check_abi
        abi.argtypes, abi.restype = [CT.c_void_p]*9, CT.c_int
        for label in ("current", side):
            source, out = EndRegion(message), EndRegion(b"\xa5"*len(full))
            try:
                assert abi(CT.cast(functions[label], CT.c_void_p), CT.c_void_p(width_bits), source.pointer,
                           CT.c_void_p(448), out.pointer, *([None]*4)) == 0
                assert out.bytes() == full and source.bytes() == message
            finally:
                source.close()
                out.close()
    save(work/("api-"+side+".json"), {
        "status": "PASS", "integer_records": records, "overlap_checks": overlap_checks,
        "status_records": statuses, "runner_fingerprints": fingerprints, "drng_records": 30,
        "libraries": {label: sha(trial.module(parameter, label)) for label in libraries},
        "api_abi_verified": ["current", side], "helper_sha256": sha(__file__),
        "scope": "Independent integer digests, exact end-page bounds, all-bit truncation, overlap, statuses, RNG165 and native runner replay."})
    print("HASH TAIL API PASS", parameter, side, len(records), overlap_checks, flush=True)
    return fingerprints


def prepare(trial):
    api = R/"vendor/ngcc/api"
    run(trial.lane, "kat-compile", ["clang", "-O2", "-std=gnu11", "-I"+str(api),
        api/"ngcc_kat.c", api/"drng.c", "-o", trial.lane/"ngcc_kat"])
    run(trial.lane, "abi-compile", ["clang", "-O2", "-dynamiclib", C/"abi8.S", "-o", trial.lane/"abi.dylib"])


def kat(trial, parameter, side):
    out = trial.lane/parameter/("kat-"+side)
    out.mkdir()
    run(trial.lane/parameter, "kat-"+side, [trial.lane/"ngcc_kat", "--out-dir", out,
        "--count", "100", "--timeout", "0", trial.module(parameter, side)], allowed=(0, 2))
    files = sorted(out.glob("KAT_*.txt"))
    assert len(files) == 2
    hashes = {p.name: sha(p) for p in files}
    receipt = trial.lane/parameter/"kat-reference-hashes.json"
    if side == "reference":
        save(receipt, hashes)
    else:
        assert hashes == json.loads(receipt.read_text())
    print("HASH TAIL COMPLETE KAT PASS", parameter, side, flush=True)
