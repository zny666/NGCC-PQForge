"""Prove N20/N32 Alpha word caches against integer hashes and full endpoints."""
import ctypes as CT
import json
import random
import sys
from next_pair import H, budget, save, sha
from next_cedrus_partial_model import EndPage
from next_cedrus_model import digest
from parent_signature_api import Buffer

name = sys.argv[1]
assert name in ("alpha160f", "alpha160s", "alpha256f", "alpha256s")
n = 20 if name.startswith("alpha160") else 32
prefix = "alpha160" if name == "alpha160f" else name
dest = H / (name + "-cached-words-draft")
script = H / "next_n48_s_draft_model.py"
text = script.read_text().replace('assert name in ("cedrus384s", "alpha384s")',
                                  'assert name in ("alpha160f","alpha160s","alpha256f","alpha256s")')
text = text.replace('("CEDRUSALPHA-" if alpha else "CEDRUSC-") + "384s"',
                    '"CEDRUSALPHA-" + name[5:]')
text = text.replace('suffix = sys.argv[2] if len(sys.argv) > 2 else "draft"',
                    'suffix = "cached-words-draft"')
text = text.replace('assert suffix in ("draft", "prefix-draft", "partial-prefix-draft")',
                    'assert suffix == "cached-words-draft"')
text = text.replace('"alpha384s_batch" if alpha else "cedrusc_batch"', repr(prefix + "_batch"))
text = text.replace('"alpha384s" if alpha else "cedrusc"', repr(prefix))
text = text.replace("from next_n48_s_model import xof, leaf",
                    "from next_cedrus_model import digest\nfrom next_alpha_model import leaf\n"
                    f"def xof(message):\n    return digest(message)[:{n}]")
text = text.replace("chains, n = len(limits), 48", f"chains, n = len(limits), {n}")
text = text.replace("ALPHA384_TEST_HOOKS", "ALPHA_N20_CACHE_TEST_HOOKS")
text = text.replace('sha(H / "next_n48_s_model.py")', 'sha(H / "next_alpha_model.py")')
text = text.replace('"alpha384s_leaf_capture" if alpha else "cedrusc_wots_leaf_capture"',
                    repr(prefix + "_leaf_capture"))
text = text.replace("initial_sig, limits, alpha)", "initial_sig)")
text = text.replace("N48 S DRAFT MODEL PASS", "ALPHA CACHED WORDS DRAFT MODEL PASS")
begin = text.index("lib = CT.CDLL")
text = text[:begin] + "with model_budget.slot():\n" + "".join(
    "    " + line for line in text[begin:].splitlines(keepends=True))
exec(compile(text, str(script), "exec"), {"__name__": "__main__", "model_budget": budget})

with budget.slot():
    lib = CT.CDLL(str(dest / "draft-model.dylib"))
    fn = getattr(lib, prefix + "_cached_thash_hook")
    fn.argtypes, fn.restype = [CT.c_void_p] * 4, None
    rng = random.Random(0xA160CA59 + (name == "alpha160s"))
    records = []
    for case in range(32):
        pub, addr, value = rng.randbytes(n), rng.randbytes(128), rng.randbytes(4*n)
        seed, addresses, source, output = [EndPage(x) for x in (pub, addr, value, b"\xa5"*(4*n))]
        try:
            fn(output.pointer, source.pointer, seed.pointer, addresses.pointer)
            expected = b"".join(digest(pub + addr[j*32:(j+1)*32] + value[j*n:(j+1)*n])[:n]
                                for j in range(4))
            assert output.bytes() == expected
            assert seed.bytes() == pub and addresses.bytes() == addr and source.bytes() == value
            records.append(dict(case=case, guarded=True, output=expected.hex()))
        finally:
            for buffer in (seed, addresses, source, output):
                buffer.close()
    for alias in ("in_place", "cross_lane"):
        for offset in (0, 1, 7, 15):
            pub, addr, value = rng.randbytes(n), rng.randbytes(128), rng.randbytes(5*n)
            seed, addresses, source = Buffer(n, pub, offset), Buffer(128, addr, offset), Buffer(5*n, value, offset)
            start = n if alias == "cross_lane" else 0
            output = CT.c_void_p(CT.cast(source.pointer, CT.c_void_p).value + start)
            fn(output, source.pointer, seed.pointer, addresses.pointer)
            expected = b"".join(digest(pub + addr[j*32:(j+1)*32] + value[j*n:(j+1)*n])[:n]
                                for j in range(4))
            assert source.bytes() == value[:start] + expected + value[start+4*n:]
            assert seed.bytes() == pub and addresses.bytes() == addr
            records.append(dict(alias=alias, offset=offset, output=expected.hex()))
    proof = json.loads((dest / "draft-model-verification.json").read_text())
    proof.update(cached_kernel_guard_alias_cases=len(records), cached_kernel_records=records,
                 source_sha256=sha(dest / (prefix + "_batch.c")))
    save(dest / "draft-model-verification.json", proof)
    print("ALPHA CACHED WORDS MODEL PASS", name, len(records), flush=True)
