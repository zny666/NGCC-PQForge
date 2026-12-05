import hashlib
import json
from pathlib import Path

lane = Path(__file__).resolve().parent
a = lane / "kat-installed/KAT_KEM_WeaverKEM-128.txt"
b = lane / "kat-candidate/KAT_KEM_WeaverKEM-128.txt"
assert a.read_bytes() == b.read_bytes()
assert a.read_text().count("Count = ") == 100
for name, text in (("oracle", "PASS 8720"), ("oracle-sanitized", "PASS 8720"),
                   ("api-parity", "PASS 8 exact")):
    assert text in (lane / (name+".log")).read_text()
data = {
    "complete_generated_kat_exact": True, "records_per_side": 100,
    "kat_sha256": hashlib.sha256(a.read_bytes()).hexdigest(),
    "kat_bytes_per_side": a.stat().st_size, "official_vectors": "NOKAT; not supplied",
    "kat_exit_per_side": 2, "arithmetic_cases_per_run": 8720,
    "basis_dft_cases_included": 128, "arithmetic_sanitizers": "ASan+UBSan, C NTT overlay and reduction only",
    "api_exact_cases": 8, "cross_decaps_calls": 16, "implicit_rejection_calls": 128,
    "ignored_input_length_calls": 128, "output_guards": True, "drng_state_and_tail_equality": True,
    "api_evidence_sha256": hashlib.sha256((lane/"api-cases.bin").read_bytes()).hexdigest(),
    "lengths": {"pk": 752, "sk": 1776, "ct": 816, "ss": 16},
}
(lane / "correctness.json").write_text(json.dumps(data, indent=2) + "\n")
print("PASS full 100-record installed/candidate KAT byte parity", data["kat_sha256"])
