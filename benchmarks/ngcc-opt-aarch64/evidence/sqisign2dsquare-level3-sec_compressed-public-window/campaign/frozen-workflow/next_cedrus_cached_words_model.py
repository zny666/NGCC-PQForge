"""Prove cached word layout with guarded aliases and full integer leaves."""
import ctypes as CT
import json
import os
import random
import sys
from next_pair import H, save, sha, budget
from next_cedrus_partial_model import EndPage
from next_cedrus_model import digest
from parent_signature_api import Buffer

tag = os.environ.get("PQF_CEDRUS_CACHED_TAG", "cached")
assert tag in ("cached", "cached-resume")
name = sys.argv[1] if len(sys.argv) == 2 else "cedrus160f"
assert len(sys.argv) <= 2 and name in ("cedrus160f", "cedrus160s", "cedrus256f", "cedrus256s")
variant = name[6:]
n = 20 if variant.startswith("160") else 32
script = H / "next_cedrus_partial_model.py"
text = script.read_text()
begin = text.index("    lib=CT.CDLL", text.index("def verify("))
end = text.index('\nif __name__=="__main__":', begin)
text = text[:begin] + "    with cached_budget.slot():\n" + "".join(
    "    " + line for line in text[begin:end].splitlines(keepends=True)) + text[end:]
namespace = {"__name__": "cached_model_coordinator", "cached_budget": budget}
exec(compile(text, str(script), "exec"), namespace)
namespace["verify"](variant, name + "-cached-words-draft", tag)
dest = H / (name + "-cached-words-draft")
with budget.slot():
    lib = CT.CDLL(str(dest / (tag+"-model.dylib")))
    fn = lib.cedrusc_cached_thash_hook
    fn.argtypes, fn.restype = [CT.c_void_p] * 4, None
    rng = random.Random(0xCACE0058)
    records = []
    for case in range(32):
        pub, secret = rng.randbytes(n), rng.randbytes(n)
        addr, value = rng.randbytes(128), rng.randbytes(4*n)
        ctx, addresses, source, output = [EndPage(x) for x in (
            pub + secret, addr, value, b"\xa5" * (4*n))]
        try:
            fn(output.pointer, source.pointer, ctx.pointer, addresses.pointer)
            expected = b"".join(digest(pub + addr[j*32:(j+1)*32] + value[j*n:(j+1)*n])[:n]
                                for j in range(4))
            assert output.bytes() == expected
            assert ctx.bytes() == pub + secret and addresses.bytes() == addr and source.bytes() == value
            records.append(dict(case=case, guarded=True, output=expected.hex()))
        finally:
            for buffer in (ctx, addresses, source, output):
                buffer.close()
    for alias in ("in_place", "cross_lane"):
        for offset in (0, 1, 7, 15):
            pub, secret = rng.randbytes(n), rng.randbytes(n)
            addr, value = rng.randbytes(128), rng.randbytes(5*n)
            ctx, addresses, source = Buffer(2*n, pub+secret, offset), Buffer(128, addr, offset), Buffer(5*n, value, offset)
            start = n if alias == "cross_lane" else 0
            output = CT.c_void_p(CT.cast(source.pointer, CT.c_void_p).value + start)
            fn(output, source.pointer, ctx.pointer, addresses.pointer)
            expected = b"".join(digest(pub + addr[j*32:(j+1)*32] + value[j*n:(j+1)*n])[:n]
                                for j in range(4))
            assert source.bytes() == value[:start] + expected + value[start+4*n:]
            assert ctx.bytes() == pub+secret and addresses.bytes() == addr
            records.append(dict(alias=alias, offset=offset, output=expected.hex()))
    proof = json.loads((dest / (tag+"-model-verification.json")).read_text())
    proof.update(cached_kernel_guard_alias_cases=len(records), cached_kernel_records=records,
                 source_sha256=sha(dest / "cedrusc_batch.c"),
                 model_sha256=sha(H / "next_cedrus_model.py"), model_tag=tag)
    save(dest / (tag+"-model-verification.json"), proof)
    print("CEDRUS CACHED WORDS MODEL PASS", len(records), flush=True)
