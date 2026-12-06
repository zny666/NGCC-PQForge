"""Read-only parameter coverage and fixed-exponent scope preflight."""
import ast
import json
import re
from next_pair import H, R, save, sha

for name in ("next_sqisquare_window_model.py", "next_sqisquare_window_audit.py",
             "next_sqisquare_window_preflight.py"):
    ast.parse((H / name).read_text())
descriptor = json.loads((R / "vendor/ngcc-opt-aarch64/sign-25/implementation.json").read_text())
records = []
for profile in ("1-eff", "1-sec", "2-eff", "2-sec", "3-eff", "3-sec", "5-eff", "5-sec"):
    root = R / "vendor/ngcc/sign-25/Implementations/Reference_Implementation" / (
        "SQISign2Dsquare-Level" + profile)
    source = root / "fp.c"
    text = source.read_text()
    assert text.count("static void\nfp_exp3div4(") == 1
    assert text.count("\nvoid\nfp_inv(") == 1
    block = text[text.index("static void\nfp_exp3div4("):text.index("\nvoid\nfp_inv(")]
    assert block.count("mp_shiftr(p_t, 1, NWORDS_FIELD);") == 3
    assert "NWORDS_FIELD * RADIX - 2" in block
    assert "memcpy((digit_t *)p_t, (digit_t *)p, NWORDS_FIELD * RADIX / 8);" in block
    assert "#define RADIX 64" in (root / "tutil.h").read_text()
    header = root / "ec_arithmetic/include/fp_constants.h"
    n = int(re.search(r"#define NWORDS_FIELD (\d+)", header.read_text())[1])
    fields = list((root / "ec_arithmetic").glob("fp_p[0-9]*.c"))
    assert len(fields) == 1
    field = fields[0]
    field_text = field.read_text()
    limbs = [int(v, 16) for v in re.findall(r"0x[0-9a-fA-F]+", re.search(
        r"const uint64_t p\[NWORDS_FIELD\]\s*=\s*\{([^}]+)\}", field_text)[1])]
    assert len(limbs) == n
    p = sum(v << (i * 64) for i, v in enumerate(limbs))
    assert p == int(re.search(r"/\* m = (0x[0-9a-fA-F]+)", field_text)[1], 16)
    assert p % 4 == 3 and p.bit_length() <= n * 64
    covered = [parameter for parameter in descriptor["parameters"]
               if parameter.startswith("SQISign2Dsquare-Level" + profile + "_")]
    assert len(covered) == 2
    for parameter in covered:
        replaced = descriptor["overrides"][parameter]["replace"]
        assert len(replaced) == 2
        assert set(key.rsplit("/", 1)[-1] for key in replaced) == {"drng.c", "auxfunc.c"}
    deps = [source, root / "mp.c", field, header, root / "fp_portable.h",
            root / "fp.h", root / "mp.h", root / "tutil.h", header.parent / "encoded_sizes.h"]
    e = (p - 3) // 4
    old = n * 64 - 2 + e.bit_count()
    new = n * 64 + 14 + sum(bool((e >> shift) & 15) for shift in range(0, n * 64, 4))
    assert old > new
    records.append(dict(profile=profile, parameters=covered, modulus=hex(p),
                        words=n, old_field_operations=old, new_field_operations=new,
                        static_operation_reduction_percent=(old - new) * 100 / old,
                        source_sha256={str(path): sha(path) for path in deps}))
output = H / "sqisquare-window-static-preflight.json"
assert not output.exists()
save(output, dict(status="PASS", records=records, profiles=8, parameters=16,
                  native_correctness_pending=True, performance_pending=True))
print(json.dumps(dict(status="PASS", profiles=8, parameters=16,
    arithmetic_reduction_percent=[round(r["static_operation_reduction_percent"], 2)
                                  for r in records]), ensure_ascii=False), flush=True)
