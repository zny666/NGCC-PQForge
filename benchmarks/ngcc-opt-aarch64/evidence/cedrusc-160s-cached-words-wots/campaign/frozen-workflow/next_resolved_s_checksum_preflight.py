"""Bind corrected checksum semantics to the preserved original native samples."""
import json
from pathlib import Path
import sys
from next_pair import H, R, budget, sha, save
from next_resolved_s_bound_verify import API, checksum

assert sys.argv[1:] in (["160"], ["256"])
csp = sys.argv[1]
name = f"resolved{csp}s"
prior_path = H / f"{name}-prior-evidence-audit.json"
prior = json.loads(prior_path.read_text())
interface = json.loads((H / f"{name}-interface-preflight.json").read_text())
assert prior["status"] == interface["status"] == "PASS"
assert interface["library_sha256"] == prior["original_optimized_library_sha256"]
assert sha(interface["library"]) == interface["library_sha256"]
raw = [json.loads(Path(path).read_text()) for path, digest in prior["raw_sha256"].items()
       if sha(path) == digest]
assert len(raw) == len(prior["raw_sha256"]) == 2
assert all(row["samples"] == 5 for row in raw)
runner = R / "tools/ngcc_runner.c"
assert "message.data[0] ^= 0x80;" in runner.read_text()
assert "PQF_BUFFER *public_buffers[] = {&pk, &message, &sig, &ct};" in runner.read_text()
checksums, unmodified = [], []
with budget.slot():
    api = API(interface["library"])
    for case in range(5):
        seed = bytes((j + (case >> ((j % 8) * 8))) & 255 for j in range(48))
        message = bytes(range(56))
        api.seed(seed)
        key = api.keygen(case % 16)
        signed = api.sign(key[1], message, (case + 3) % 16)
        assert signed[:2] == (0, api.sizes["sig"])
        assert api.verify(key[0], signed[2], message, (case + 7) % 16)[0] == 0
        changed = bytes([message[0] ^ 128]) + message[1:]
        assert api.verify(key[0], signed[2], changed, (case + 7) % 16)[0] != 0
        checksums.append(checksum((key[0], changed, signed[2], b"")))
        unmodified.append(checksum((key[0], message, signed[2], b"")))
assert all(row["public_case_fnv1a64"] == checksums for row in raw)
assert all(row["public_case_fnv1a64"] != unmodified for row in raw)
dest = H / f"{name}-checksum-preflight.json"
assert not dest.exists()
save(dest, dict(status="PASS", parameter=prior["parameter"],
    samples_per_preserved_side=5, public_case_fnv1a64=checksums,
    old_unmodified_message_checksum_rejected=True,
    prior_audit_sha256=sha(prior_path), library_sha256=sha(interface["library"]),
    runner_sha256=sha(runner), verifier_sha256=sha(H / "next_resolved_s_bound_verify.py"),
    original_verifier_sha256=sha(H / "next_resolved_s_verify.py"),
    raw_sha256=prior["raw_sha256"], full_candidate_acceptance_pending=True))
print("RESOLVED CORRECTED CHECKSUM PREFLIGHT PASS", csp, flush=True)
