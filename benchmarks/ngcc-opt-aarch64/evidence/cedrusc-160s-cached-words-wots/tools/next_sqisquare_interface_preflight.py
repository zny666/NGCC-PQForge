"""Replay a completed original signature case with full states and fingerprints."""
import json
from pathlib import Path
import sys
from next_pair import H, budget, save, sha

sys.path.insert(0, str(H.parent / "breadth-r06"))
from parent_signature_api import API, checksum

assert len(sys.argv) == 2
parameter = sys.argv[1]
prior_path = H / "sqisquare-prior-evidence-audit.json"
prior = json.loads(prior_path.read_text())
assert prior["status"] == "PASS"
record = next(r for r in prior["records"] if r["parameter"] == parameter)
dest = H / (parameter.lower() + "-interface-preflight.json")
assert not dest.exists()
lib = Path(record["libraries"]["optimized"]["path"])
assert sha(lib) == record["libraries"]["optimized"]["sha256"]
with budget.slot():
    api = API(lib)
    seed, message = bytes(range(48)), bytes(range(56))
    results = []
    for replay in range(2):
        api.seed(seed)
        key = api.keygen(1)
        signed = api.sign(key[1], message, 7)
        assert signed[0] == 0 and signed[1] == api.sizes["sig"]
        verified = api.verify(key[0], signed[2], message, 15)
        assert verified[0] == 0
        changed = bytes([message[0] ^ 128]) + message[1:]
        rejected = api.verify(key[0], signed[2], changed, 1)
        assert rejected[0] != 0
        fingerprint = checksum((key[0], changed, signed[2], b""))
        assert all(cases[0] == fingerprint
                   for cases in record["public_case_fingerprints"].values())
        assert len(key[2]) == len(signed[3]) == len(verified[1]) == 165
        assert all(len(probe[0]) == 64 and len(probe[1]) == 165
                   for probe in (key[3], signed[4], verified[2]))
        results.append((key, signed, verified, rejected, fingerprint))
    assert results[0] == results[1]
save(dest, dict(status="PASS", parameter=parameter, sizes=api.sizes,
    library=str(lib), library_sha256=sha(lib),
    prior_evidence_audit_sha256=sha(prior_path),
    api_wrapper_sha256=sha(H.parent / "breadth-r06/parent_signature_api.py"),
    coordinator_sha256=sha(__file__), public_case_fnv1a64=fingerprint,
    exact_replays=2, uninterrupted_drng_bytes=165, cloned_probe_bytes=64,
    offsets=[1, 7, 15], altered_message_rejection=True,
    full_candidate_acceptance_pending=True))
print("SQISQUARE ORIGINAL INTERFACE PREFLIGHT PASS", parameter, flush=True)
