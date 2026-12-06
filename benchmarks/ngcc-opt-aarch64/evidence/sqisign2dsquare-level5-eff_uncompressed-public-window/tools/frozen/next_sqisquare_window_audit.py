"""Independent completed-draft scope, integer-record, and dependency audit."""
import json
from pathlib import Path
import random
import re
import shlex
import sys
from next_pair import H, R, budget, run, save, sha

assert len(sys.argv) == 2 and sys.argv[1] in ("1-eff", "1-sec", "2-eff", "2-sec",
                                           "3-eff", "3-sec", "5-eff", "5-sec")
profile = sys.argv[1]
dest = H / ("sqisquare-" + profile + "-window-draft")
proof_path = dest / "component-model-verification.json"
proof = json.loads(proof_path.read_text())
selection = json.loads((dest / "draft-selection.json").read_text())
assert proof["status"] == "PASS" and proof["profile"] == selection["profile"] == profile
assert proof["cases"] == 240 and proof["scalar_inputs"] == 24
assert proof["operations"] == ["exp", "inv", "square", "sqrt", "half"]
assert proof["exact_reference_and_integer_parity"] is True
assert proof["end_page_guarded"] is True
assert proof["full_api_acceptance_pending"] is True
assert proof["performance_acceptance_pending"] is True
assert proof["coordinator_sha256"] == sha(H / "next_sqisquare_window_model.py")
assert proof["guarded_allocator_sha256"] == sha(H / "next_guarded_region.py")
assert proof["candidate_sha256"] == selection["candidate_sha256"] == sha(dest / "fp_window.c")
for path, digest in proof["source_sha256"].items():
    assert sha(path) == digest
origin = R / "vendor/ngcc/sign-25/Implementations/Reference_Implementation" / (
    "SQISign2Dsquare-Level" + profile)
assert selection["original_fp_sha256"] == sha(origin / "fp.c")
original = (origin / "fp.c").read_text()
candidate = (dest / "fp_window.c").read_text()
prefix = "static void\nfp_exp3div4("
suffix = "\nvoid\nfp_inv("
assert original[:original.index(prefix)] == candidate[:candidate.index(prefix)]
assert original[original.index(suffix):] == candidate[candidate.index(suffix):]
bridge = """
void pqf_square_window_probe(fp_t *out, const fp_t *a) {
    fp_exp3div4(out, a);
}
"""
assert (dest / "reference_bridge.c").read_text() == original + bridge
assert (dest / "candidate_bridge.c").read_text() == candidate + bridge
header = origin / "ec_arithmetic/include/fp_constants.h"
n = int(re.search(r"#define NWORDS_FIELD (\d+)", header.read_text())[1])
fields = list((origin / "ec_arithmetic").glob("fp_p[0-9]*.c"))
assert len(fields) == 1
field_text = fields[0].read_text()
p = int(re.search(r"/\* m = (0x[0-9a-fA-F]+)", field_text)[1], 16)
e = (p - 3) // 4
assert p % 4 == 3 and proof["modulus"] == selection["modulus"] == hex(p)
assert proof["public_exponent"] == selection["public_exponent"] == hex(e)
radix = pow(2, n * 64, p)
assert selection["montgomery_radix"] == hex(radix)
assert proof["original_exponent_squarings"] == n * 64 - 2
assert proof["original_exponent_multiplications"] == e.bit_count()
assert proof["window_exponent_squarings"] == n * 64
assert proof["window_exponent_multiplications"] == 14 + sum(
    bool((e >> shift) & 15) for shift in range(0, n * 64, 4))
rng = random.Random(0x535149 + int(profile[0]) * 7 + (profile[2:] == "sec"))
values = [0, 1, 2, 3, p - 1, p - 2, (p - 1) // 2, (p + 1) // 2]
values += [rng.randrange(p) for _ in range(16)]
assert len(proof["records"]) == 240
seen = set()
with budget.slot():
    for record in proof["records"]:
        op, case, alias = record["op"], record["case"], record["alias"]
        key = (op, case, alias)
        assert key not in seen and 0 <= case < 24
        assert record["guarded"] is True and alias in ("separate", "in-place")
        seen.add(key)
        x = values[case]
        if op == "exp":
            value = pow(x, e, p)
        elif op == "inv":
            value = pow(x, p - 2, p)
        elif op == "square":
            value = 0xFFFFFFFF if pow(x, (p - 1) // 2, p) == 1 else 0
        elif op == "sqrt":
            value = pow(x, (p + 1) // 4, p)
            if value & 1:
                value = p - value
        else:
            assert op == "half"
            value = x * ((p + 1) // 2) % p
        expected = value if op == "square" else (
            value * radix % p).to_bytes(n * 8, "little").hex()
        assert record["output"] == expected
assert seen == {(op, case, alias) for op in ("exp", "inv", "square", "sqrt", "half")
                for case in range(24) for alias in ("separate", "in-place")}
dependencies = {}
for side in ("reference", "candidate"):
    assert json.loads((dest / (side + "-link.exit.json")).read_text())["exit"] == 0
    assert sha(dest / (side + ".dylib")) == proof["libraries"][side]
    command = json.loads((dest / (side + "-link.command.json")).read_text())["argv"]
    out = command.index("-o")
    del command[out:out + 2]
    command.remove("-dynamiclib")
    command.remove("-Wl,-undefined,error")
    tag = side + "-audit-dependencies"
    run(dest, tag, [*command, "-M", "-MT", "proof"])
    text = (dest / (tag + ".log")).read_text().replace("\\\n", "")
    for rule in re.split(r"(?:^|\n)[^\n:]+:\s*", text)[1:]:
        for item in shlex.split(rule):
            path = Path(item)
            path = (path if path.is_absolute() else dest / path).resolve()
            assert path.is_file()
            dependencies[str(path)] = sha(path)
assert str(fields[0]) in dependencies and str(header) in dependencies
assert str(origin / "mp.c") in dependencies
save(dest / "completed-component-audit.json", dict(status="PASS", profile=profile,
    component_proof_sha256=sha(proof_path), candidate_sha256=proof["candidate_sha256"],
    coordinator_sha256=proof["coordinator_sha256"], cases=240,
    compiler_dependencies=dependencies, original_source_unchanged=True,
    full_api_acceptance_pending=True, performance_acceptance_pending=True,
    changed_scope="Only private fixed public-exponent implementation in fp.c."))
print("SQISQUARE WINDOW COMPLETED AUDIT PASS", profile, len(dependencies), flush=True)
