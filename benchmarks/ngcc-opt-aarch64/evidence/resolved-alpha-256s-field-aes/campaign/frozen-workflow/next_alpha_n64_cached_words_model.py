"""Prove N64 cached address words and complete leaves with integer counter XOF."""
import ctypes as CT
import json
import random
import sys
from next_pair import H, budget, save, sha
from next_cedrus_partial_model import EndPage
from next_cedrus384_model import xof

name = sys.argv[1]
assert len(sys.argv) == 2 and name in ("alpha512f", "alpha512s")
script = H / "next_alpha_n64_draft_model.py"
text = script.read_text()
needle = 'text = script.read_text()\n'
assert text.count(needle) == 1
text = text.replace(needle, needle + '''
text = text.replace('suffix = sys.argv[2] if len(sys.argv) > 2 else "draft"',
                    'suffix = "cached-words-draft"')
text = text.replace('assert suffix in ("draft", "prefix-draft", "partial-prefix-draft")',
                    'assert suffix == "cached-words-draft"')
''')
exec(compile(text, str(script), "exec"), {"__name__": "__main__"})
from parent_signature_api import Buffer

dest = H / (name + "-cached-words-draft")
with budget.slot():
    lib = CT.CDLL(str(dest / "draft-model.dylib"))
    fn = getattr(lib, name + "_cached_thash_hook")
    fn.argtypes, fn.restype = [CT.c_void_p] * 4, None
    rng = random.Random(0xA512CA64 + (name == "alpha512s"))
    records = []
    for case in range(32):
        pub, addr, value = rng.randbytes(64), rng.randbytes(128), rng.randbytes(256)
        buffers = [EndPage(x) for x in (pub, addr, value, b"\xa5" * 256)]
        seed, addresses, source, output = buffers
        try:
            fn(output.pointer, source.pointer, seed.pointer, addresses.pointer)
            expected = b"".join(xof(pub + addr[j*32:(j+1)*32] + value[j*64:(j+1)*64], 64)
                                for j in range(4))
            assert output.bytes() == expected
            assert seed.bytes() == pub and addresses.bytes() == addr and source.bytes() == value
            records.append(dict(case=case, guarded=True, output=expected.hex()))
        finally:
            for buffer in buffers:
                buffer.close()
    for alias in ("in_place", "cross_lane"):
        for offset in (0, 1, 7, 15):
            pub, addr, value = rng.randbytes(64), rng.randbytes(128), rng.randbytes(320)
            seed, addresses, source = Buffer(64, pub, offset), Buffer(128, addr, offset), Buffer(320, value, offset)
            start = 64 if alias == "cross_lane" else 0
            output = CT.c_void_p(CT.cast(source.pointer, CT.c_void_p).value + start)
            fn(output, source.pointer, seed.pointer, addresses.pointer)
            expected = b"".join(xof(pub + addr[j*32:(j+1)*32] + value[j*64:(j+1)*64], 64)
                                for j in range(4))
            assert source.bytes() == value[:start] + expected + value[start+256:]
            assert seed.bytes() == pub and addresses.bytes() == addr
            records.append(dict(alias=alias, offset=offset, output=expected.hex()))
    proof = json.loads((dest / "draft-model-verification.json").read_text())
    proof.update(cached_kernel_guard_alias_cases=len(records), cached_kernel_records=records,
                 source_sha256=sha(dest / (name + "_batch.c")))
    save(dest / "draft-model-verification.json", proof)
    print("ALPHA N64 CACHED WORDS MODEL PASS", name, len(records), flush=True)
