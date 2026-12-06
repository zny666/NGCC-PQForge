"""Prove N48 suffix caching, complete leaves and the shared-prefix invariant."""
import ctypes as CT
import json
import random
import sys
from next_pair import H, budget, save, sha
from next_cedrus_partial_model import EndPage
from next_cedrus384_model import xof
from parent_signature_api import Buffer

name = sys.argv[1]
assert len(sys.argv) == 2 and name in ("alpha384f", "alpha384s")
dest = H / (name + "-cached-words-draft")
if name == "alpha384f":
    script = H / "next_alpha384_draft_model.py"
    text = script.read_text()
    text = text.replace('dest=H/(sys.argv[1] if len(sys.argv)>1 else "alpha384f-draft")',
                        'dest=H/"alpha384f-cached-words-draft"')
    text = text.replace('assert dest.name in ("alpha384f-draft","alpha384f-prefix-draft")',
                        'assert dest.name == "alpha384f-cached-words-draft"')
    model = H / "next_alpha384_model.py"
else:
    script = H / "next_n48_s_draft_model.py"
    text = script.read_text()
    text = text.replace('suffix = sys.argv[2] if len(sys.argv) > 2 else "draft"',
                        'suffix = "cached-words-draft"')
    text = text.replace('assert suffix in ("draft", "prefix-draft", "partial-prefix-draft")',
                        'assert suffix == "cached-words-draft"')
    model = H / "next_n48_s_model.py"
begin = text.index("lib=CT.CDLL" if name == "alpha384f" else "lib = CT.CDLL")
text = text[:begin] + "with model_budget.slot():\n" + "".join(
    "    " + line for line in text[begin:].splitlines(keepends=True))
exec(compile(text, str(script), "exec"),
     {"__name__": "__main__", "model_budget": budget})
with budget.slot():
    lib = CT.CDLL(str(dest / "draft-model.dylib"))
    fn = getattr(lib, name + "_cached_thash_hook")
    fn.argtypes, fn.restype = [CT.c_void_p] * 4, None
    rng = random.Random(0xA384CA68 + (name == "alpha384s"))
    records = []
    def address():
        first = rng.randbytes(16)
        return b"".join(first + rng.randbytes(16) for _ in range(4))
    for case in range(32):
        pub, addr, value = rng.randbytes(48), address(), rng.randbytes(192)
        seed, addresses, source, output = [EndPage(x) for x in (pub, addr, value, b"\xa5"*192)]
        try:
            fn(output.pointer, source.pointer, seed.pointer, addresses.pointer)
            expected = b"".join(xof(pub + addr[j*32:(j+1)*32] + value[j*48:(j+1)*48])
                                for j in range(4))
            assert output.bytes() == expected
            assert seed.bytes() == pub and addresses.bytes() == addr and source.bytes() == value
            records.append(dict(case=case, guarded=True, shared_address_prefix=True, output=expected.hex()))
        finally:
            for buffer in (seed, addresses, source, output):
                buffer.close()
    for alias in ("in_place", "cross_lane"):
        for offset in (0, 1, 7, 15):
            pub, addr, value = rng.randbytes(48), address(), rng.randbytes(240)
            seed, addresses, source = Buffer(48,pub,offset), Buffer(128,addr,offset), Buffer(240,value,offset)
            start = 48 if alias == "cross_lane" else 0
            output = CT.c_void_p(CT.cast(source.pointer,CT.c_void_p).value + start)
            fn(output,source.pointer,seed.pointer,addresses.pointer)
            expected = b"".join(xof(pub + addr[j*32:(j+1)*32] + value[j*48:(j+1)*48])
                                for j in range(4))
            assert source.bytes() == value[:start] + expected + value[start+192:]
            assert seed.bytes() == pub and addresses.bytes() == addr
            records.append(dict(alias=alias, offset=offset, shared_address_prefix=True, output=expected.hex()))
    proof = json.loads((dest / "draft-model-verification.json").read_text())
    origin = json.loads((dest / "draft-origin.json").read_text())
    proof.update(cached_kernel_guard_alias_cases=len(records), cached_kernel_records=records,
                 cached_hook_scope="Leaf-internal shared address bytes 0..15; public batch guards retain distinct lane addresses.",
                 source_sha256=sha(dest / (name + "_batch.c")), model_sha256=sha(model),
                 parameter_header_sha256=sha(origin["parameter_header"]),
                 coordinator_sha256=sha(H / "next_alpha_n48_cached_words_model.py"))
    save(dest / "draft-model-verification.json", proof)
    print("ALPHA N48 CACHED WORDS MODEL PASS", name, len(records), flush=True)
