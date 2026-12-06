"""Prove N48 s-profile batching and captured endpoints against integer SM3."""
import ctypes as CT
import json
import os
import random
import sys
from next_pair import H, R, run, save, sha
from next_cedrus_partial_model import EndPage
from next_cedrus_components import LeafInfo
from next_n48_s_model import xof, leaf
sys.path.insert(0, str(H.parent / "breadth-r06"))
from parent_signature_api import Buffer

name = sys.argv[1]
assert name in ("cedrus384s", "alpha384s")
alpha = name.startswith("alpha")
identity = "sign-04" if alpha else "sign-03"
parameter = ("CEDRUSALPHA-" if alpha else "CEDRUSC-") + "384s"
headers = R / "vendor/ngcc" / identity / "Implementations/Reference_Implementation" / parameter
suffix = sys.argv[2] if len(sys.argv) > 2 else "draft"
assert suffix in ("draft", "prefix-draft", "partial-prefix-draft")
dest = H / (name + "-" + suffix)
stem = "alpha384s_batch" if alpha else "cedrusc_batch"
prefix = "alpha384s" if alpha else "cedrusc"
constants = H / ("alpha_draft_constants.c" if alpha else "cedrus384_constants.c")
origin = json.loads((dest / "draft-origin.json").read_text())
assert origin["kernel_sha256"] == sha(dest / (stem + ".c"))
assert origin["parameter_header_sha256"] == sha(origin["parameter_header"])
limits = [v - 1 for v in origin["effective_chain_lengths"]]
chains, n = len(limits), 48
link_tag = os.environ.get("PQF_N48_DRAFT_LINK_TAG", "draft-model-link")
assert link_tag.startswith("draft-model-link") and "/" not in link_tag
model_sha256 = sha(H / "next_n48_s_model.py")
run(dest, link_tag, ["clang", "-O2", "-std=gnu11", "-dynamiclib",
    "-DALPHA384_TEST_HOOKS" if alpha else "-DCEDRUSC_TEST_HOOKS",
    "-I" + str(headers), "-I" + str(dest), dest / (stem + ".c"), constants,
    *(headers / f for f in ("address.c", "utils.c", "auxfunc.c", "hash_sm3.c",
                           "thash_sm3_simple.c")),
    R / "vendor/ngcc-opt-aarch64" / identity / "asm/sm3.S",
    "-o", dest / "draft-model.dylib"])
lib = CT.CDLL(str(dest / "draft-model.dylib"))
rng = random.Random(0x38450045 + alpha)
records = []
for op in ("prf", "thash"):
    fn = getattr(lib, prefix + "_" + op + "_batch")
    fn.argtypes = [CT.c_void_p] * (3 if op == "prf" else 4) + [CT.c_uint]
    fn.restype = None
    for count in range(5):
        for repeat in range(8):
            pub, secret = rng.randbytes(n), rng.randbytes(n)
            addr, value = rng.randbytes(32 * count), rng.randbytes(n * count)
            seed = secret if alpha and op == "prf" else pub if alpha else pub + secret
            buffers = [EndPage(seed), EndPage(addr), EndPage(value),
                       EndPage(b"\xa5" * (n * count))]
            key, addresses, source, output = buffers
            try:
                args = [output.pointer, key.pointer, addresses.pointer, count] if op == "prf" else [
                    output.pointer, source.pointer, key.pointer, addresses.pointer, count]
                fn(*args)
                expected = b"".join(xof(
                    secret + addr[j * 32:(j + 1) * 32] if alpha and op == "prf" else
                    pub + addr[j * 32:(j + 1) * 32] + (
                        secret if op == "prf" else value[j * n:(j + 1) * n]))
                    for j in range(count))
                assert output.bytes() == expected
                assert key.bytes() == seed and addresses.bytes() == addr and source.bytes() == value
                records.append(dict(op=op, count=count, repeat=repeat, output=expected.hex()))
            finally:
                for buffer in buffers:
                    buffer.close()
    for count in range(5):
        for alias in ("in_place", "cross_lane"):
            for offset in (0, 1, 7, 15):
                pub, secret = rng.randbytes(n), rng.randbytes(n)
                addr, value = rng.randbytes(128), rng.randbytes(5 * n)
                seed = secret if alpha and op == "prf" else pub if alpha else pub + secret
                key, addresses, source = Buffer(len(seed), seed, offset), Buffer(128, addr, offset), Buffer(5 * n, value, offset)
                start = n if alias == "cross_lane" else 0
                output = CT.c_void_p(CT.cast(source.pointer, CT.c_void_p).value + start)
                args = [output, key.pointer, addresses.pointer, count] if op == "prf" else [
                    output, source.pointer, key.pointer, addresses.pointer, count]
                fn(*args)
                expected = b"".join(xof(
                    secret + addr[j * 32:(j + 1) * 32] if alpha and op == "prf" else
                    pub + addr[j * 32:(j + 1) * 32] + (
                        secret if op == "prf" else value[j * n:(j + 1) * n]))
                    for j in range(count))
                assert source.bytes() == value[:start] + expected + value[start + n * count:]
                assert key.bytes() == seed and addresses.bytes() == addr
                records.append(dict(op=op, count=count, alias=alias, offset=offset, output=expected.hex()))
captures = []
fn = getattr(lib, "alpha384s_leaf_capture" if alpha else "cedrusc_wots_leaf_capture")
fn.argtypes = ([CT.c_void_p] * (3 if alpha else 2) +
               [CT.c_uint32, CT.c_void_p, CT.c_void_p])
fn.restype = None
for case, index in enumerate((0, 1, 255, 256, 511, 0x12345678, 0xffffffff, 7)):
    pub, secret = rng.randbytes(n), rng.randbytes(n)
    initial_leaf, initial_pk = rng.randbytes(32), rng.randbytes(32)
    signing = index if case % 3 else 0xffffffff
    steps = [(0, top, rng.randrange(top + 1))[case % 3] for top in limits]
    initial_sig = b"\xa5" * (n * chains)
    expected = leaf(pub, secret, index, signing, steps, initial_leaf, initial_pk,
                    initial_sig, limits, alpha)
    public, key = Buffer(n, pub, case), Buffer(n if alpha else 2 * n, secret if alpha else pub + secret, case)
    step_bytes = bytes((CT.c_uint32 * chains)(*steps))
    step = Buffer(4 * chains, step_bytes, case)
    signature = Buffer(len(initial_sig), initial_sig, case)
    result, endpoints = Buffer(n, offset=case), Buffer(len(initial_sig), offset=case)
    info = LeafInfo(CT.cast(signature.pointer, CT.c_void_p), signing,
        CT.cast(step.pointer, CT.c_void_p),
        (CT.c_uint32 * 8).from_buffer_copy(initial_leaf),
        (CT.c_uint32 * 8).from_buffer_copy(initial_pk))
    if alpha:
        fn(result.pointer, key.pointer, public.pointer, index, CT.byref(info), endpoints.pointer)
    else:
        fn(result.pointer, key.pointer, index, CT.byref(info), endpoints.pointer)
    observed = (result.bytes(), signature.bytes(), bytes(info.leaf_addr),
                bytes(info.pk_addr), endpoints.bytes())
    assert observed == expected, dict(index=index, different_fields=[
        field for field, actual, wanted in zip(
            ("root","signature","leaf_address","pk_address","endpoints"), observed, expected)
        if actual != wanted], leaf_address=observed[2].hex(),
        expected_leaf_address=expected[2].hex())
    assert public.bytes() == pub and key.bytes() == (secret if alpha else pub + secret)
    assert step.bytes() == step_bytes
    captures.append(dict(index=index, root=expected[0].hex(), endpoints=expected[4].hex()))
save(dest / "draft-model-verification.json", dict(status="PASS",
    full_api_acceptance_pending=True, parameter=parameter,
    scope="Independent integer counter XOF; counts 0..4 at inaccessible page, unaligned cross-lane aliases, complete leaf endpoints/signature/addresses.",
    guarded_batch_cases=len(records), captured_leaves=len(captures), records=records, captures=captures,
    effective_chain_lengths=[v + 1 for v in limits],
    source_sha256=sha(dest / (stem + ".c")), constants_sha256=sha(constants),
    model_sha256=model_sha256, model_link_tag=link_tag,
    parameter_header_sha256=sha(origin["parameter_header"]),
    library_sha256=sha(dest / "draft-model.dylib")))
print("N48 S DRAFT MODEL PASS", name, len(records), len(captures), flush=True)
