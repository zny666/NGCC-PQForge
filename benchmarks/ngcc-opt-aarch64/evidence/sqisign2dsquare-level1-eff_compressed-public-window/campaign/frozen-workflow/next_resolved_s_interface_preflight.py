"""Replay new signature methods on an original, hash-qualified small module."""
import json
from pathlib import Path
import sys
from next_pair import H, budget, save, sha
from next_resolved_s_verify import API

assert len(sys.argv) == 2 and sys.argv[1] in ("160", "256")
csp = int(sys.argv[1])
parameter = f"ReSolveD-alpha-{csp}s"
prior_path = H / f"resolved{csp}s-prior-evidence-audit.json"
prior = json.loads(prior_path.read_text())
lib = Path(prior["original_kat_receipt"]["command"][-1])
assert prior["status"] == "PASS" and prior["parameter"] == parameter
assert sha(lib) == prior["original_optimized_library_sha256"]
dest = H / f"resolved{csp}s-interface-preflight.json"
assert not dest.exists()
with budget.slot():
    api = API(str(lib))
    seed = bytes(range(48))
    api.seed(seed)
    key = api.keygen(1)
    signed = api.sign(key[1], bytes(range(56)), 7)
    verified = api.verify(key[0], signed[2], bytes(range(56)), 15)
    assert signed[:2] == (0, api.sizes["sig"]) and verified[0] == 0
    assert len(key[2]) == len(signed[3]) == len(verified[1]) == 165
    assert all(len(value[0]) == 64 and len(value[1]) == 165
               for value in (key[3], signed[4], verified[2]))
    api.seed(seed)
    assert api.keygen(1) == key
    assert api.sign(key[1], bytes(range(56)), 7) == signed
    assert api.verify(key[0], signed[2], bytes(range(56)), 15) == verified
    for length in (0, 257):
        message = bytes(i & 255 for i in range(length))
        sig = api.sign(key[1], message, 15)
        assert sig[:2] == (0, api.sizes["sig"])
        assert api.verify(key[0], sig[2], message, 1)[0] == 0
save(dest, dict(status="PASS", parameter=parameter, sizes=api.sizes,
    library=str(lib), library_sha256=sha(lib), prior_audit_sha256=sha(prior_path),
    offsets=[1, 7, 15], message_lengths=[56, 0, 257],
    coordinator_sha256=sha(H / "next_resolved_s_verify.py"),
    helper_sha256={str(p): sha(p) for p in (
        H.parent / "breadth-r06/parent_signature_api.py",
        H.parent / "breadth-r03/parent_kem_api.py")},
    full_candidate_acceptance_pending=True))
print("RESOLVED SMALL ORIGINAL INTERFACE PREFLIGHT PASS", csp, flush=True)
