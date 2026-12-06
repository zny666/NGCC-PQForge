"""Read-only small-profile routing, exported methods and source parity audit."""
import ast
import json
from next_pair import H, R, C, paths, evidence_folder
from next_resolved_s_verify import API

for p in H.glob("next_*.py"):
    ast.parse(p.read_text(), filename=str(p))
descriptor = json.loads((R / "vendor/ngcc-opt-aarch64/sign-21/implementation.json").read_text())
for csp, round_id in ((160, 76), (256, 77)):
    name = f"resolved{csp}s"
    parameter = f"ReSolveD-alpha-{csp}s"
    assert paths(name) == ("sign-21", parameter, C / f"{name}-breadth-r{round_id}")
    assert evidence_folder(name) == parameter.lower() + "-field-aes"
    assert set(descriptor["overrides"][parameter]["replace"]) == {
        f"src/{parameter}/drng.c", f"src/{parameter}/auxfunc.c"}
    ref = R / "vendor/ngcc/sign-21/Implementations/Reference_Implementation"
    for filename in ("fields.c", "enc.c", "prg.c", "tccr.c", "fields.h", "enc.h",
                     "prg.h", "tccr.h", "instances.h", "parameters.h",
                     "endian_compat.h", "utils.h"):
        assert (ref / parameter / filename).read_bytes() == (
            ref / f"ReSolveD-alpha-{csp}f" / filename).read_bytes()
for method in ("seed", "state", "probe", "keygen", "sign", "verify"):
    assert callable(getattr(API, method))
print("RESOLVED SMALL ROUTING, SOURCE PARITY AND INTERFACES AUDIT PASS", flush=True)
