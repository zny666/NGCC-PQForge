"""LLH one-shot direct padding, with unchanged incremental and bit-tail paths."""
import ctypes as CT
import json
from pathlib import Path
import random
import sys
from next_pair import H, R, C, budget, run, save, sha
from next_small_hash_trial import HashTrial
from next_guarded_region import EndRegion
from next_llh_model import digest
sys.path.insert(0, str(H.parent/"breadth-r06"))
from parent_signature_api import checksum

PARAMETERS = ("LLH-256", "LLH-512")
TRIAL = HashTrial("hash-16", PARAMETERS, C/"llh-direct-tail-r79", C/"llh256-breadth-r20", __file__)


def transform(text, width):
    marker = "void hash(const uint8_t *msg, size_t msg_len, uint8_t *out)\n"
    start = text.index(marker)
    original = text[start:]
    assert original == """void hash(const uint8_t *msg, size_t msg_len, uint8_t *out)
{
    HashCtx ctx;

    hash_init(&ctx, (uint64_t)msg_len * 8ULL);
    hash_absorb(&ctx, msg, msg_len);
    hash_final(&ctx, out);
}
"""
    init = ("""    ctx.state.row[22] = (uint32_t)(msg_len_bits & 0xFFFFFFFFu);
    ctx.state.row[23] = (uint32_t)(msg_len_bits >> 32);""" if width == 32 else
            "    ctx.state.row[23] = msg_len_bits;")
    replacement = """void hash(const uint8_t *msg, size_t msg_len, uint8_t *out)
{
    /* One-shot calls need the state but not the incremental input buffer. */
    HashCtx ctx;
    const uint64_t msg_len_bits = (uint64_t)msg_len * 8ULL;
    memset(&ctx.state, 0, sizeof(ctx.state));
""" + init + """
    while (msg_len >= RATE_BYTES) {
        hash_process_block(&ctx, msg);
        msg += RATE_BYTES;
        msg_len -= RATE_BYTES;
    }
    if (msg_len != 0) {
        uint8_t final_block[RATE_BYTES];
        memcpy(final_block, msg, msg_len);
        memset(final_block + msg_len, 0xFF, RATE_BYTES - msg_len);
        hash_process_block(&ctx, final_block);
    }
    permutation(&ctx.state);
    squeeze_rate(&ctx.state, out);
}
"""
    return text[:start] + replacement


def setup():
    changes = {}
    for parameter in PARAMETERS:
        relative = "vendor/ngcc-opt-aarch64/hash-16/"+parameter+"/llh_core.c"
        original = (R/relative).read_text()
        candidate = transform(original, int(parameter.split("-")[1])//8)
        changes[relative] = (original, candidate)
    TRIAL.stage(changes)


def api(parameter, side="candidate"):
    width = int(parameter.split("-")[1])//8
    bits_out = width*8
    work = TRIAL.lane/parameter
    libs, functions = {}, {}
    for label in ("reference", "current", side):
        lib = CT.CDLL(str(TRIAL.module(parameter, label)))
        fn = lib.CryptHash
        fn.argtypes, fn.restype = [CT.c_int, CT.c_void_p, CT.c_ulonglong, CT.c_void_p], CT.c_int
        libs[label], functions[label] = lib, fn
    lengths = sorted(set(range(17)) | {c+d for c in (width*8, width*16, width*24, width*32, 32768)
                                      for d in (-9, -8, -7, -1, 0, 1, 7, 8, 9)} | {448, 65536})
    checks, overlap_checks = [], 0
    rng = random.Random(0x1679)
    with budget.slot():
        for case, bits in enumerate(lengths):
            message = bytes(rng.getrandbits(8) for _ in range((bits+7)//8))
            expected = digest(message, bits, width)
            for label, fn in functions.items():
                source, output = EndRegion(message), EndRegion(b"\xa5"*width)
                try:
                    assert fn(bits_out, source.pointer, bits, output.pointer) == 0
                    assert output.bytes() == expected and source.bytes() == message
                finally:
                    source.close()
                    output.close()
                for delta in (-7, 0, 7):
                    start = 32 + max(0, -delta)
                    output_start = start + delta
                    end = max(start+len(message), output_start+width)
                    buf = (CT.c_ubyte*(end+32))(*([0xa5]*(end+32)))
                    base = CT.addressof(buf)
                    CT.memmove(base+start, message, len(message))
                    wanted = bytearray(bytes(buf))
                    wanted[output_start:output_start+width] = expected
                    assert fn(bits_out, base+start, bits, base+output_start) == 0
                    assert bytes(buf) == bytes(wanted), (parameter, label, bits, delta)
                    overlap_checks += 1
            checks.append({"bits": bits, "expected": expected.hex()})
        # Keep API argument/status behavior intact, including valid NULL-empty input.
        for label, fn in functions.items():
            output = (CT.c_ubyte*width)(*([0xa5]*width))
            source = (CT.c_ubyte*1)(0x80)
            for requested in (0, 1, 7, bits_out-1, bits_out+1, bits_out*2):
                assert fn(requested, source, 1, output) == -1
                assert bytes(output) == b"\xa5"*width
            assert fn(bits_out, None, 1, output) == -2
            assert fn(bits_out, source, 1, None) == -2
            assert bytes(output) == b"\xa5"*width
            assert fn(bits_out, None, 0, output) == 0
            assert bytes(output) == digest(b"", 0, width)
        message, altered = bytes(range(56)), bytes([128])+bytes(range(1, 56))
        fingerprints = []
        for case in range(30):
            seed_bytes = bytes((j+(case >> ((j%8)*8)))&255 for j in range(48))
            expected = digest(message, 448, width)
            for label, lib in libs.items():
                seed = (CT.c_ubyte*48).from_buffer_copy(seed_bytes)
                lib.ngcc_seed.argtypes, lib.ngcc_seed.restype = [CT.c_void_p, CT.c_size_t], CT.c_int
                assert lib.ngcc_seed(seed, 48) == 0
                ctx = (CT.c_ubyte*165).in_dll(lib, "drng_algorithm")
                before = bytes(ctx)
                for data in (message, message, altered):
                    source, output = EndRegion(data), EndRegion(b"\xa5"*width)
                    try:
                        assert functions[label](bits_out, source.pointer, 448, output.pointer) == 0
                        assert output.bytes() == digest(data, 448, width)
                        assert source.bytes() == data and bytes(ctx) == before
                        assert bytes(seed) == seed_bytes
                    finally:
                        source.close()
                        output.close()
            fingerprints.append(checksum((altered, expected)))
    save(work/("api-"+side+".json"), {
        "status": "PASS", "integer_records": checks, "overlap_checks": overlap_checks,
        "runner_fingerprints": fingerprints, "drng_records": 30, "api_status_checks": 9,
        "libraries": {label: sha(TRIAL.module(parameter, label)) for label in libs},
        "scope": "Integer full hash, bit tails, exact end-page bounds, overlapping output, NULL/error behavior and full runner/RNG replay."})
    print("LLH DIRECT TAIL API PASS", parameter, side, len(checks), flush=True)
    return fingerprints


def kat(parameter, side):
    out = TRIAL.lane/parameter/("kat-"+side)
    out.mkdir()
    run(TRIAL.lane/parameter, "kat-"+side, [TRIAL.lane/"ngcc_kat", "--out-dir", out,
        "--count", "100", "--timeout", "0", TRIAL.module(parameter, side)], allowed=(0, 2))
    files = sorted(out.glob("KAT_*.txt"))
    assert len(files) == 2
    values = {p.name: sha(p) for p in files}
    if side == "reference":
        save(TRIAL.lane/parameter/"kat-reference-hashes.json", values)
    else:
        assert values == json.loads((TRIAL.lane/parameter/"kat-reference-hashes.json").read_text())
    print("LLH DIRECT TAIL KAT PASS", parameter, side, flush=True)


def cohort():
    TRIAL.frozen()
    api_root = R/"vendor/ngcc/api"
    run(TRIAL.lane, "kat-compile", ["clang", "-O2", "-std=gnu11", "-I"+str(api_root),
        api_root/"ngcc_kat.c", api_root/"drng.c", "-o", TRIAL.lane/"ngcc_kat"])
    for parameter in PARAMETERS:
        (TRIAL.lane/parameter).mkdir()
        TRIAL.build(parameter, "current")
        TRIAL.build(parameter, "candidate")
        fingerprints = api(parameter)
        for side in ("reference", "current", "candidate"):
            kat(parameter, side)
        if TRIAL.timing(parameter, fingerprints):
            TRIAL.build(parameter, "parent")
            assert api(parameter, "parent") == fingerprints
            kat(parameter, "parent")
    TRIAL.frozen()
    save(TRIAL.lane/"cohort-completed.json", {
        "status": "PASS", "parameters": PARAMETERS,
        "decisions": {p: json.loads((TRIAL.lane/p/"timing-review.json").read_text())["decision"]
                      for p in PARAMETERS}, "publication_pending": True})
    print("LLH DIRECT TAIL COHORT FINISHED", flush=True)


if __name__ == "__main__":
    action = sys.argv[1]
    if action == "setup":
        setup()
    elif action == "cohort":
        cohort()
    else:
        raise ValueError(action)
