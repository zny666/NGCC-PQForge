"""Prove Cedrus suffix caching with shared-prefix guards and complete leaves."""
import ctypes as CT
import json
import random
import sys
from next_pair import H, budget, save, sha
from next_cedrus_partial_model import EndPage
from next_cedrus384_model import xof
from parent_signature_api import Buffer

name = sys.argv[1]
assert len(sys.argv) == 2 and name in ("cedrus384f", "cedrus384s")
dest = H / (name + "-cached-words-draft")
if name == "cedrus384f":
    script = H / "next_cedrus384_draft_model.py"
    text = script.read_text()
    text = text.replace('dest=H/(sys.argv[1] if len(sys.argv)>1 else "cedrus384f-draft")',
                        'dest=H/"cedrus384f-cached-words-draft"')
    text = text.replace('assert dest.name in ("cedrus384f-draft","cedrus384f-prefix-draft")',
                        'assert dest.name == "cedrus384f-cached-words-draft"')
    model = H / "next_cedrus384_model.py"
else:
    script = H / "next_n48_s_draft_model.py"
    text = script.read_text()
    text = text.replace('suffix = sys.argv[2] if len(sys.argv) > 2 else "draft"',
                        'suffix = "cached-words-draft"')
    text = text.replace('assert suffix in ("draft", "prefix-draft", "partial-prefix-draft")',
                        'assert suffix == "cached-words-draft"')
    model = H / "next_n48_s_model.py"
begin = text.index("lib=CT.CDLL" if name == "cedrus384f" else "lib = CT.CDLL")
text = text[:begin] + "with model_budget.slot():\n" + "".join(
    "    " + line for line in text[begin:].splitlines(keepends=True))
exec(compile(text, str(script), "exec"),
     {"__name__": "__main__", "model_budget": budget})
with budget.slot():
    lib = CT.CDLL(str(dest / "draft-model.dylib"))
    fn = lib.cedrusc_cached_thash_hook
    fn.argtypes, fn.restype = [CT.c_void_p] * 4, None
    rng = random.Random(0xCE384C70 + (name == "cedrus384s"))
    records = []
    def address():
        first = rng.randbytes(16)
        return b"".join(first + rng.randbytes(16) for _ in range(4))
    for case in range(32):
        pub, secret, addr, value = rng.randbytes(48), rng.randbytes(48), address(), rng.randbytes(192)
        key, addresses, source, output = [EndPage(x) for x in (pub+secret, addr, value, b"\xa5"*192)]
        try:
            fn(output.pointer, source.pointer, key.pointer, addresses.pointer)
            expected = b"".join(xof(pub + addr[j*32:(j+1)*32] + value[j*48:(j+1)*48])
                                for j in range(4))
            assert output.bytes() == expected
            assert key.bytes() == pub+secret and addresses.bytes() == addr and source.bytes() == value
            records.append(dict(case=case, guarded=True, shared_address_prefix=True, output=expected.hex()))
        finally:
            for buffer in (key, addresses, source, output):
                buffer.close()
    for alias in ("in_place", "cross_lane"):
        for offset in (0, 1, 7, 15):
            pub, secret, addr, value = rng.randbytes(48), rng.randbytes(48), address(), rng.randbytes(240)
            key, addresses, source = Buffer(96,pub+secret,offset), Buffer(128,addr,offset), Buffer(240,value,offset)
            start = 48 if alias == "cross_lane" else 0
            output = CT.c_void_p(CT.cast(source.pointer,CT.c_void_p).value + start)
            fn(output,source.pointer,key.pointer,addresses.pointer)
            expected = b"".join(xof(pub + addr[j*32:(j+1)*32] + value[j*48:(j+1)*48])
                                for j in range(4))
            assert source.bytes() == value[:start] + expected + value[start+192:]
            assert key.bytes() == pub+secret and addresses.bytes() == addr
            records.append(dict(alias=alias, offset=offset, shared_address_prefix=True, output=expected.hex()))
    proof = json.loads((dest / "draft-model-verification.json").read_text())
    origin = json.loads((dest / "draft-origin.json").read_text())
    proof.update(cached_kernel_guard_alias_cases=len(records), cached_kernel_records=records,
                 cached_hook_scope="Leaf-internal shared address bytes 0..15; public batch guards retain distinct lane addresses.",
                 source_sha256=sha(dest / "cedrusc_batch.c"), model_sha256=sha(model),
                 parameter_header_sha256=sha(origin["parameter_header"]),
                 coordinator_sha256=sha(H / "next_cedrus_n48_cached_words_model.py"))
    save(dest / "draft-model-verification.json", proof)
    print("CEDRUS N48 CACHED WORDS MODEL PASS", name, len(records), flush=True)
