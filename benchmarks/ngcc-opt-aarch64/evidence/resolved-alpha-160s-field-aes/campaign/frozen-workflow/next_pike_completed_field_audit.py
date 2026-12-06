"""Audit a completed PIKE proof and freeze actual compiler dependencies."""
import json
from pathlib import Path
import re
import shlex
import sys
from next_pair import H, R, run, save, sha


def audit(level):
    assert level in (2, 3)
    dest = H / f"pike{level}-field-draft"
    proof_path = dest / "field-model-verification.json"
    proof = json.loads(proof_path.read_text())
    source = R / "vendor/ngcc-opt-aarch64/kem-31/field_fused.c"
    ref = R / "vendor/ngcc/kem-31/Implementations/Implementations/src"
    bits = 765 if level == 2 else 1534
    field = ref / f"gf/ref/NGCC_{level}/fp_p{bits}.c"
    modulus = field.with_name(f"modarith_p{bits}.c")
    header = ref / f"precomp/ref/NGCC_{level}/include/fp_constants.h"
    assert proof["status"] == "PASS" and proof["level"] == level
    assert proof["scalar_alias_cases"] == 600 and proof["guarded_batch_cases"] == 32
    assert proof["full_api_acceptance_pending"] is True
    for key, path in (
        ("source_sha256", source), ("reference_field_sha256", field),
        ("modulus_source_sha256", modulus), ("parameter_header_sha256", header),
        ("standalone_source_sha256", dest / "standalone_field.c"),
        ("coordinator_sha256", H / "next_pike_field_draft_model.py"),
    ):
        assert proof[key] == sha(path), key
    old = "../../ngcc/kem-31/Implementations/Implementations/src/"
    assert (dest / "standalone_field.c").read_text() == source.read_text().replace(
        old, str(ref) + "/")
    radix = int(re.search(r"#define Radix (\d+)", modulus.read_text())[1])
    p = int(re.search(r"python monty.py 64 (0x[0-9a-f]+)", modulus.read_text())[1], 16)
    limbs = [int(x, 16) for x in re.findall(
        r"0x[0-9a-f]+",
        re.search(r"const uint64_t p\[NWORDS_FIELD\] = \{([^}]+)\}", field.read_text())[1])]
    declared = sum(x << (radix * i) for i, x in enumerate(limbs))
    assert proof["arithmetic_modulus"] == hex(p)
    assert proof["declared_modulus"] == hex(declared)
    assert proof["declared_modulus_difference"] == hex(declared - p) == hex(1 << radix)
    assert proof["declared_reference_array_unchanged"] is True
    scalar = proof["scalar_records"]
    assert len({(r["op"], r["case"], r["alias"]) for r in scalar}) == 600
    assert {(r["op"], r["case"], r["alias"]) for r in scalar} == {
        (op, case, alias) for op in ("add", "sub", "mul", "sqr", "inv")
        for case in range(40) for alias in ("separate", "left", "right")}
    assert proof["batch_records"] == [
        dict(count=n, zero_index=z, guarded=True)
        for n in (1, 2, 3, 4, 8, 16, 32, 64) for z in (-1, 0, n // 2, n - 1)]
    dependencies = {}
    for side in ("reference", "fused"):
        assert proof["libraries"][side] == sha(dest / (side + ".dylib"))
        assert json.loads((dest / (side + "-link.exit.json")).read_text())["exit"] == 0
        argv = json.loads((dest / (side + "-link.command.json")).read_text())["argv"]
        out = argv.index("-o")
        del argv[out:out + 2]
        argv.remove("-dynamiclib")
        tag = side + "-audit-dependencies"
        run(dest, tag, [*argv, "-M", "-MT", "proof"])
        text = (dest / (tag + ".log")).read_text().replace("\\\n", "")
        for rule in re.split(r"(?:^|\n)[^\n:]+:\s*", text)[1:]:
            for item in shlex.split(rule):
                path = Path(item)
                path = (path if path.is_absolute() else dest / path).resolve()
                if path.is_file():
                    dependencies[str(path)] = sha(path)
    assert str(field) in dependencies and str(modulus) in dependencies
    assert str(ref / "gf/ref/gfx/fp2.c") in dependencies
    result = dict(status="PASS", level=level, field_proof_sha256=sha(proof_path),
        source_sha256=sha(source), scalar_alias_cases=600, guarded_batch_cases=32,
        compiler_dependencies=dependencies, full_api_acceptance_pending=True,
        audited_coordinator_sha256=proof["coordinator_sha256"])
    save(dest / "completed-field-audit.json", result)
    print(json.dumps(dict(level=level, status="PASS", dependencies=len(dependencies))), flush=True)


if __name__ == "__main__":
    assert len(sys.argv) == 2
    audit(int(sys.argv[1]))
