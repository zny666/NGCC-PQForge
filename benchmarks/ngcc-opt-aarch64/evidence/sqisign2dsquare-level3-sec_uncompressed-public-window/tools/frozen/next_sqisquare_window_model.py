"""Draft-only fixed public-exponent window; exact original and integer oracles."""
import ctypes as CT
import json
import random
import re
import sys
from next_pair import H, R, budget, run, save, sha
from next_guarded_region import EndRegion

assert len(sys.argv) == 2 and sys.argv[1] in ("1-eff", "1-sec", "2-eff", "2-sec",
                                           "3-eff", "3-sec", "5-eff", "5-sec")
profile = sys.argv[1]
origin = R / "vendor/ngcc/sign-25/Implementations/Reference_Implementation" / (
    "SQISign2Dsquare-Level" + profile)
dest = H / ("sqisquare-" + profile + "-window-draft")
original = (origin / "fp.c").read_text()
start = original.index("static void\nfp_exp3div4(")
end = original.index("\nvoid\nfp_inv(", start)
old = original[start:end]
assert "mp_shiftr(p_t, 1, NWORDS_FIELD);" in old
assert "NWORDS_FIELD * RADIX - 2" in old
new = """static void
fp_exp3div4(fp_t *out, const fp_t *a)
{
    /* Table selection and multiplication schedule depend only on public p.
     * Capture a before writing out, including the exact in-place case. */
    fp_t exponent, powers[16], result;
    memcpy(exponent, p, sizeof(exponent));
    mp_shiftr(exponent, 1, NWORDS_FIELD);
    mp_shiftr(exponent, 1, NWORDS_FIELD);
    fp_set_one(&powers[0]);
    fp_copy(&powers[1], a);
    for (unsigned int i = 2; i < 16; ++i)
        fp_mul(&powers[i], &powers[i - 1], &powers[1]);
    fp_set_one(&result);
    for (int nibble = NWORDS_FIELD * RADIX / 4 - 1; nibble >= 0; --nibble) {
        for (unsigned int bit = 0; bit < 4; ++bit)
            fp_sqr(&result, &result);
        unsigned int word = (unsigned int)nibble / (RADIX / 4);
        unsigned int shift = ((unsigned int)nibble % (RADIX / 4)) * 4;
        unsigned int digit = (unsigned int)((exponent[word] >> shift) & 15);
        if (digit) fp_mul(&result, &result, &powers[digit]);
    }
    fp_copy(out, &result);
}
"""
bridge = """
void pqf_square_window_probe(fp_t *out, const fp_t *a) {
    fp_exp3div4(out, a);
}
"""
candidate = original[:start] + new + original[end:]
assert candidate[:start] == original[:start]
assert candidate[candidate.index("\nvoid\nfp_inv("):] == original[end:]
fields = list((origin / "ec_arithmetic").glob("fp_p[0-9]*.c"))
assert len(fields) == 1
field = fields[0]
header = origin / "ec_arithmetic/include/fp_constants.h"
n = int(re.search(r"#define NWORDS_FIELD (\d+)", header.read_text())[1])
assert "#define RADIX 64" in (origin / "tutil.h").read_text()
text = field.read_text()
limbs = [int(v, 16) for v in re.findall(r"0x[0-9a-fA-F]+", re.search(
    r"const uint64_t p\[NWORDS_FIELD\]\s*=\s*\{([^}]+)\}", text)[1])]
assert len(limbs) == n
p = sum(v << (64 * i) for i, v in enumerate(limbs))
declared = re.search(r"/\* m = (0x[0-9a-fA-F]+)", text)
assert declared and int(declared[1], 16) == p and p % 4 == 3
radix = pow(2, 64 * n, p)
exponent = p >> 2
dest.mkdir()
(dest / "fp_window.c").write_text(candidate)
(dest / "reference_bridge.c").write_text(original + bridge)
(dest / "candidate_bridge.c").write_text(candidate + bridge)
save(dest / "draft-selection.json", dict(status="DRAFT", profile=profile,
    original_fp_sha256=sha(origin / "fp.c"), candidate_sha256=sha(dest / "fp_window.c"),
    source_scope="Only static fp_exp3div4; existing public functions unchanged.",
    modulus=hex(p), montgomery_radix=hex(radix), public_exponent=hex(exponent),
    reference_source_unchanged=True, full_candidate_acceptance_pending=True))
for side in ("reference", "candidate"):
    run(dest, side + "-link", ["clang", "-O2", "-std=gnu11", "-dynamiclib",
        "-Wl,-undefined,error", "-I" + str(origin),
        "-I" + str(header.parent), dest / (side + "_bridge.c"),
        origin / "mp.c", field, "-o", dest / (side + ".dylib")])

ops = ("exp", "inv", "square", "sqrt", "half")
records = []
with budget.slot():
    libs = [CT.CDLL(str(dest / (side + ".dylib")))
            for side in ("reference", "candidate")]
    for lib in libs:
        for symbol in ("pqf_square_window_probe", "fp_half"):
            f = getattr(lib, symbol)
            f.argtypes = [CT.c_void_p, CT.c_void_p]
            f.restype = None
        for symbol in ("fp_inv", "fp_sqrt"):
            f = getattr(lib, symbol)
            f.argtypes = [CT.c_void_p]
            f.restype = None
        lib.fp_is_square.argtypes = [CT.c_void_p]
        lib.fp_is_square.restype = CT.c_uint32
    rng = random.Random(0x535149 + int(profile[0]) * 7 + (profile[2:] == "sec"))
    values = [0, 1, 2, 3, p - 1, p - 2, (p - 1) // 2, (p + 1) // 2]
    values += [rng.randrange(p) for _ in range(16)]
    for case, value in enumerate(values):
        encoded = (value * radix % p).to_bytes(n * 8, "little")
        for op in ops:
            if op == "exp":
                expected = pow(value, exponent, p)
            elif op == "inv":
                expected = pow(value, p - 2, p)
            elif op == "square":
                expected = 0xFFFFFFFF if pow(value, (p - 1) // 2, p) == 1 else 0
            elif op == "sqrt":
                root = pow(value, (p + 1) // 4, p)
                expected = p - root if root & 1 else root
            else:
                expected = value * pow(2, -1, p) % p
            if op != "square":
                expected = (expected * radix % p).to_bytes(n * 8, "little")
            for alias in ("separate", "in-place"):
                observed = []
                for lib in libs:
                    source = EndRegion(encoded)
                    output = source if alias == "in-place" else EndRegion(b"\xA5" * (n * 8))
                    try:
                        if op in ("exp", "half"):
                            f = lib.pqf_square_window_probe if op == "exp" else lib.fp_half
                            f(output.pointer, source.pointer)
                            result = output.bytes()
                        elif op == "square":
                            result = lib.fp_is_square(source.pointer)
                            assert source.bytes() == encoded
                        else:
                            if alias == "separate":
                                CT.memmove(output.pointer, source.pointer, n * 8)
                            getattr(lib, "fp_" + op)(output.pointer)
                            result = output.bytes()
                        if alias == "separate":
                            assert source.bytes() == encoded
                        observed.append(result)
                    finally:
                        if output is not source:
                            output.close()
                        source.close()
                assert observed[0] == observed[1] == expected, (profile, op, case, alias)
                records.append(dict(op=op, case=case, alias=alias, guarded=True,
                                    output=expected.hex() if isinstance(expected, bytes) else expected))
deps = [origin / "fp.c", origin / "mp.c", field, header, origin / "tutil.h",
        origin / "fp.h", origin / "mp.h", origin / "fp_portable.h",
        header.parent / "encoded_sizes.h"]
save(dest / "component-model-verification.json", dict(status="PASS", profile=profile,
    cases=len(records), scalar_inputs=len(values), operations=ops,
    exact_reference_and_integer_parity=True, end_page_guarded=True,
    records=records, modulus=hex(p), public_exponent=hex(exponent),
    original_exponent_squarings=n * 64 - 2,
    original_exponent_multiplications=exponent.bit_count(),
    window_exponent_squarings=n * 64,
    window_exponent_multiplications=14 + sum(
        bool((exponent >> shift) & 15) for shift in range(0, n * 64, 4)),
    source_sha256={str(path): sha(path) for path in deps},
    coordinator_sha256=sha(__file__), guarded_allocator_sha256=sha(H / "next_guarded_region.py"),
    candidate_sha256=sha(dest / "fp_window.c"),
    libraries={side: sha(dest / (side + ".dylib")) for side in ("reference", "candidate")},
    full_api_acceptance_pending=True, performance_acceptance_pending=True))
print("SQISQUARE WINDOW MODEL PASS", profile, len(records), flush=True)
